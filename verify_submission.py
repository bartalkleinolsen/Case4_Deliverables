"""Check available evidence without creating model outputs or rerunning training."""
from pathlib import Path
import csv,hashlib,json,re,io,zipfile
import tiktoken
from PIL import Image
ROOT=Path(__file__).resolve().parent
rows=json.loads((ROOT/'01_training_data/fineweb_sample.json').read_text(encoding='utf-8'))['rows']
assert len(rows)==10 and [x['row_idx'] for x in rows]==list(range(10))
corpus=' '.join(re.sub(r'\r\n|\r|\n',' ',x['row']['text']) for x in rows)
assert (ROOT/'01_training_data/fineweb_corpus.txt').read_text(encoding='utf-8')==corpus
enc=tiktoken.get_encoding('o200k_base');ids=enc.encode(corpus,disallowed_special=())
assert json.loads((ROOT/'02_text_representation/fineweb_tokens.txt').read_text())==ids
b=ROOT/'02_text_representation';first=(b/'first_sentence.txt').read_text(encoding='utf-8')
assert corpus.startswith(first)
assert bytes(int(x,2) for x in (b/'fineweb_bits.txt').read_text().split())==first.encode('utf-8')
assert bytes(map(int,(b/'fineweb_bytes.txt').read_text().split()))==first.encode('utf-8')
res=ROOT/'03_train_small_model/results';meta=json.loads((res/'run_metadata.json').read_text())
assert meta['corpus_sha256']==hashlib.sha256((ROOT/'01_training_data/fineweb_corpus.txt').read_bytes()).hexdigest()
assert meta['vocabulary']==sorted(set(ids))
with (res/'training_log.csv').open(encoding='utf-8',newline='') as f:logs=list(csv.DictReader(f))
assert len(logs)==meta['steps']
samples=json.loads((res/'generated_samples.json').read_text())
assert [x['step'] for x in samples if x['label']=='during']==list(range(20,meta['steps']+1,20))
assert len({(x['prompt'],x['seed']) for x in samples})==1
assert all(enc.decode(x['token_ids'])==x['completion'] for x in samples)
completions=re.findall(r'^(\d{3}): (.*)$',(res/'corpus_completions.txt').read_text(encoding='utf-8'),re.M)
assert [int(x[0]) for x in completions]==list(range(1,101))
with Image.open(res/'loss_plot.png') as im:im.verify()
with zipfile.ZipFile(res/'checkpoint.pt') as ck:assert ck.testzip() is None
runs=json.loads((ROOT/'04_base_and_assistant/online_runs.json').read_text())['records']
assert sum(x['event']=='inference' for x in runs)==16
s=ROOT/'05_supervised_fine_tuning';source={m['message_id']:m for m in json.loads((s/'source_messages.json').read_text())}
pairs=json.loads((s/'conversations.json').read_text())['conversations'];assert len(pairs)==3
for pair in pairs:
 q=source[pair['question_id']];a=source[pair['answer_id']]
 assert a['parent_id']==q['message_id'] and pair['question']==q['text'] and pair['answer']==a['text']
responses=json.loads((ROOT/'06_hallucinations_thinking_tools/model_responses.json').read_text())['records']
assert sum(x['event']=='response' for x in responses)==10
print('PASS: available Sections 1–6 evidence checks. See notes for model failures and incomplete answers.')
local=ROOT/'07_local_model/local_model.png'
if local.exists():
 with Image.open(local) as im:im.verify()
 print('Local screenshot opens. Its visible model name and response still require visual review.')
else: print('PENDING: Section 7 actual local_model.png. Assignment is not yet complete.')
print('GitHub link and exam preparation are not established by these file checks.')
