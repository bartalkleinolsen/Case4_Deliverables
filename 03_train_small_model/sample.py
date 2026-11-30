"""Generate 100 actual completions using the student's checkpoint."""
from pathlib import Path
import argparse,hashlib,json,re,os
import torch,tiktoken
from model import TinyLM
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['sky','corpus']);args=ap.parse_args()
    torch.set_num_threads(min(4,os.cpu_count() or 1))
    checkpoint=torch.load(HERE/'results/checkpoint.pt',map_location='cpu',weights_only=True)
    meta=checkpoint['metadata'];vocab=meta['vocabulary'];mapping={v:i for i,v in enumerate(vocab)}
    enc=tiktoken.get_encoding('o200k_base')
    corpus_path=HERE.parent/'01_training_data/fineweb_corpus.txt'
    if hashlib.sha256(corpus_path.read_bytes()).hexdigest()!=meta['corpus_sha256']:
        raise ValueError('Corpus differs from the corpus used for training')
    sentence=None
    prompt='The sky is' # Ellipsis in the assignment denotes continuation, not literal input.
    if args.mode=='corpus':
        corpus=corpus_path.read_text(encoding='utf-8')
        candidates=re.findall(r'[^.!?]+[.!?](?=\s|$)',corpus)
        candidates=sorted(candidates,key=lambda s:(not s.strip().startswith(('The ','A ','It ','This ')),len(s)))
        for candidate in candidates:
            candidate=candidate.strip(); words=candidate.split()
            if not 4<=len(words)<=30:continue
            beginning=' '.join(words[:3])
            ids=enc.encode(beginning,disallowed_special=())
            if ids and all(t in mapping for t in ids):
                sentence=candidate;prompt=beginning;break
        if sentence is None:raise ValueError('No suitable corpus sentence found')
        assert sentence in corpus
    ids=enc.encode(prompt,disallowed_special=());missing=[t for t in ids if t not in mapping]
    path=HERE/'results'/('sky_completions.txt' if args.mode=='sky' else 'corpus_completions.txt')
    if missing:
        path.write_text(f'NOT GENERATED: prompt {prompt!r} contains unseen token IDs: {missing}.\nRun: python 03_train_small_model/sample.py corpus\n',encoding='utf-8')
        print(path.read_text());return
    model=TinyLM(**meta['config']);model.load_state_dict(checkpoint['state']);model.eval()
    with path.open('w',encoding='utf-8') as f:
        f.write(f'Actual checkpoint completions\nPrompt: {prompt}\nSource sentence: {sentence}\nTemperature: 0.8; seeds: 1000-1099\n\n')
        for i in range(100):
            result=enc.decode([vocab[t] for t in model.generate([mapping[t] for t in ids],count=40,seed=1000+i)])
            f.write(f'{i+1:03d}: '+json.dumps(prompt+result,ensure_ascii=False)+'\n');f.flush()
            print(f'Completion {i+1}/100',flush=True)
    print(f'Saved {path}')
if __name__=='__main__':main()
