"""Explicit real-model acceptance in the existing current mdo; no runtime copy."""
import argparse,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from current_product import Api
from computer_use import acceptance,browser_check
import computer_use.__main__ as entry

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--url',required=True);p.add_argument('--scope',choices=('desktop','browser'),required=True);p.add_argument('--model',default='ornith-1.5-35b');p.add_argument('--timeout',type=float,default=900);p.add_argument('--output',type=Path,required=True);a=p.parse_args();api=Api(a.url)
 class Running:
  def __enter__(self):return self
  def __exit__(self,*args):pass
  def ready(self):return api.request('/bootstrap')
  def request(self,path,method='GET',body=None,headers=None):
   path=path.removeprefix('/api/v1').replace('/mcp/cua-driver/','/mcp/qa-computer-use/')
   return {'data':api.request(path,body,method)}
 # The account, model request, agent prompt, tools and permissions are native.
 # Only the application owner and private connection name vary in this fixture.
 acceptance.Application=entry.Application=Running
 api.refresh('qa-computer-use')
 report=acceptance.run(model=a.model,timeout=a.timeout) if a.scope=='desktop' else browser_check.model_acceptance(model=a.model,timeout=a.timeout)
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({k:report.get(k) for k in ('model','passed','checks','elapsed_seconds','error')},ensure_ascii=True))
 if not report.get('passed'):raise SystemExit(1)
if __name__=='__main__':main()
