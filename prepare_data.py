"""Reproduce Sections 1-2 without rewriting any source text."""
from pathlib import Path
import json,re,urllib.request
import tiktoken
ROOT=Path(__file__).resolve().parent
URL='https://datasets-server.huggingface.co/rows?dataset=HuggingFaceFW%2Ffineweb&config=sample-10BT&split=train&offset=0&length=10'
a=ROOT/'01_training_data';b=ROOT/'02_text_representation'
a.mkdir(exist_ok=True);b.mkdir(exist_ok=True)
sample=a/'fineweb_sample.json'
# Reuse the archived source to make reproduction stable if upstream data changes.
if not sample.exists():
    with urllib.request.urlopen(URL,timeout=60) as response: sample.write_bytes(response.read())
rows=json.loads(sample.read_text(encoding='utf-8'))['rows']
assert len(rows)==10 and [r['row_idx'] for r in rows]==list(range(10))
corpus=' '.join(re.sub(r'\r\n|\r|\n',' ',r['row']['text']) for r in rows)
(a/'fineweb_corpus.txt').write_text(corpus,encoding='utf-8')
first=re.match(r'.*?[.!?](?=\s|$)',corpus,re.S).group()
(b/'first_sentence.txt').write_text(first,encoding='utf-8')
raw=first.encode('utf-8')
(b/'fineweb_bits.txt').write_text(' '.join(f'{x:08b}' for x in raw),encoding='utf-8')
(b/'fineweb_bytes.txt').write_text(' '.join(map(str,raw)),encoding='utf-8')
enc=tiktoken.get_encoding('o200k_base');ids=enc.encode(corpus,disallowed_special=())
(b/'fineweb_tokens.txt').write_text(json.dumps(ids),encoding='utf-8')
assert enc.decode(ids)==corpus
assert bytes(int(x,2) for x in (b/'fineweb_bits.txt').read_text().split())==raw
assert bytes(map(int,(b/'fineweb_bytes.txt').read_text().split()))==raw
print(f'PASS: 10 documents; {len(corpus)} characters; {len(ids)} tokens; UTF-8 byte round trips.')
