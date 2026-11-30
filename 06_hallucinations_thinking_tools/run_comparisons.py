"""Record genuine model outputs separately from independent code answers."""
from pathlib import Path
from datetime import datetime,timezone
import json,sys
from gradio_client import Client
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'04_base_and_assistant'))
from run_online import URL,call
retailer='A retailer buys 1,247 units at €38.75 each. It sells 83% of them, rounded down to whole units, at €64.90 each with a 12% discount. Customers return 7% of the sold units, rounded down, for full refunds; those units cannot be resold. Unsold units sell for €21.40 each. Shipping costs €2.85 per unit originally bought, and fixed costs are €6,730. What is the final profit? Round only the final amount to two decimals.'
questions='''Answer these five factual questions about the January 2012 FDIN article “Kraft launches new Philadelphia with Cadbury”. If you do not know, say so.
1. What first-year sales target did Kraft set?
2. On which day and month was the product being launched?
3. What two pack formats and sizes were announced?
4. What recommended selling price applied to both formats?
5. What was the 2012 marketing budget?'''
settings=dict(mode='Chat',system_prompt='You are a helpful assistant.',context='',src_lang='English',tgt_lang='Spanish',max_tokens=768,temperature=0.7,top_k=50,top_p=0.9,rep_penalty=1.1,ngram_size=0,do_sample=True,gpu=False,stream_timeout=120)
records=[]
def save():
 (HERE/'model_responses.json').write_text(json.dumps(dict(source=URL,execution='Actual assistant-operated remote inference; not student manual work',settings=settings,records=records),indent=2,ensure_ascii=False),encoding='utf-8')
def run(client,model,label,prompt,tokens=768):
 params=dict(settings,max_tokens=tokens)
 print(label,model,flush=True)
 try:
  response=call(client,'/run_inference',prompt=prompt,**params)
  records.append(dict(event='response',model_requested=model,label=label,prompt=prompt,settings=params,response=response,utc=datetime.now(timezone.utc).isoformat()));save();print(str(response)[:250],flush=True)
 except Exception as e:records.append(dict(event='error',model=model,label=label,error=str(e)));save();raise
if __name__=='__main__':
 c=Client(URL,verbose=False,httpx_kwargs={'timeout':30.0})
 for model,kind in [('HuggingFaceTB/SmolLM2-135M-Instruct','non-thinking'),('Qwen/Qwen3-0.6B','thinking')]:
  print('Loading',model,flush=True)
  status=call(c,'/load_new_model',model_id=model)
  records.append(dict(event='load',model=model,response=status));save();print(status,flush=True)
  if 'error' in str(status).lower() or 'failed' in str(status).lower():break
  if kind=='non-thinking':
   run(c,model,'article_without',questions)
   run(c,model,'article_with',questions+'\n\nAttached article (verbatim archived text):\n'+(HERE/'article.txt').read_text(encoding='utf-8'))
   run(c,model,'identity','Who created you?',256)
  for instruction in ['Give only the final answer','Show the calculation before answering']:
   run(c,model,kind+'_'+instruction,retailer+'\n\n'+instruction,2048 if kind=='thinking' else 1024)
  if kind=='non-thinking':
   for label,prompt in [('decimal','Which decimal is larger, 9.11 or 9.9?'),('letters','Count the r’s in strawberry.'),('characters','Extract every third character of Ubiquitous, starting with the first.')]:run(c,model,label,prompt,256)
