"""Use the API of the exact SLM Testing app specified by the instructor."""
from pathlib import Path
from datetime import datetime,timezone
import json
from gradio_client import Client
HERE=Path(__file__).resolve().parent
URL='https://stanley-00-slm-testing.hf.space/'
conversation='Human: What is the capital of France?\nAssistant: Paris.\nHuman: What is 3+4?\nAssistant: 7.\nHuman: Why is the sky blue?\nAssistant:'
settings=dict(system_prompt='You are a helpful assistant.',context='',src_lang='English',tgt_lang='Spanish',max_tokens=256,temperature=0.7,top_k=50,top_p=0.9,rep_penalty=1.1,ngram_size=0,do_sample=True,gpu=False,stream_timeout=120)
records=[]
def save():
 (HERE/'online_runs.json').write_text(json.dumps(dict(source=URL,execution='Assistant-operated API of prescribed online app; no student clicks claimed',settings=settings,records=records),indent=2,ensure_ascii=False),encoding='utf-8')
def call(client,api_name,**kwargs):return client.submit(api_name=api_name,**kwargs).result(timeout=180)
if __name__=='__main__':
 client=Client(URL,verbose=False,httpx_kwargs={'timeout': 30.0})
 for model,mode in [('HuggingFaceTB/SmolLM2-135M','Completion'),('HuggingFaceTB/SmolLM2-135M-Instruct','Chat')]:
  print('Loading',model,flush=True)
  try:
   status=call(client,'/load_new_model',model_id=model)
   records.append(dict(event='load',model=model,response=status,utc=datetime.now(timezone.utc).isoformat()));save();print(status,flush=True)
   if 'error' in str(status).lower() or 'failed' in str(status).lower():break
  except Exception as e:
   records.append(dict(event='load_error',model=model,error=str(e)));save();raise
  tasks=[(p,i) for p in ['What is 2+2?','Here is my top 10 list of landmarks to see in Paris:'] for i in range(1,4)]
  if mode=='Completion':tasks += [(p,1) for p in ['Why is the sky blue?',conversation,'The 2020 Nobel Prize in Economic Sciences was awarded to','The 2026 Nobel Prize in Economic Sciences was awarded to']]
  for prompt,rep in tasks:
   print(mode,rep,repr(prompt[:65]),flush=True)
   response=call(client,'/run_inference',mode=mode,prompt=prompt,**settings)
   records.append(dict(event='inference',model_requested=model,mode=mode,prompt=prompt,repetition=rep,response=response,utc=datetime.now(timezone.utc).isoformat()));save()
   print(str(response)[:200],flush=True)
