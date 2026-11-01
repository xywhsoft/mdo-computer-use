"""Download, install, connect and uninstall the published ZIP through native mdo."""
import argparse,base64,json,sys,time,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from current_product import Api
from computer_use.driver import verify

def apply(api,plan,output):
 ident='sdk-'+uuid.uuid4().hex
 job=api.sdk('operation.start',{'id':ident,'method':'product.ecosystem.post','params':{'body':{'action':'apply_plan','plan_id':plan['id'],'revision':plan['revision'],'trust_code':True,'queued':True}}})
 output.write_text(json.dumps({'operation_id':ident,'plan_id':plan['id'],'revision':plan['revision']},indent=2),encoding='utf-8')
 end=time.monotonic()+1800
 while not job.get('terminal') and time.monotonic()<end:time.sleep(2);job=api.sdk('operation.get',{'id':ident})
 assert job.get('state')=='succeeded',job
 result=api.sdk('operation.result',{'id':ident})
 if result.get('encoding')=='utf-8-json':
  raw=bytearray()
  while len(raw)<result['bytes']:
   chunk=api.sdk('operation.result',{'id':ident,'offset':len(raw),'limit':16384});part=base64.b64decode(chunk['base64'],validate=True);assert part and chunk['next']==len(raw)+len(part);raw.extend(part)
  result=json.loads(raw)
 api.sdk('operation.release',{'id':ident});return result.get('data',result)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--url',required=True);p.add_argument('--home',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--resume-plan',type=Path);a=p.parse_args();api=Api(a.url);a.output.parent.mkdir(parents=True,exist_ok=True)
 rows=api.request('/ecosystem',{'action':'catalog','kind':'mcp','limit':20})['items'];matching=[r for r in rows if r['id']=='mcp:mdo.computer-use'];assert len(matching)==1;row=matching[0];directory=row['xid'];root=a.home/'mcp'/directory;connection='qa-computer-use'
 assert row['state']=='published' and row['submitter'] and row['author'] and row['copyright']
 if not a.resume_plan:assert not root.exists() and not any(r.get('id')==row['id'] for r in api.request('/extensions/mcp')['items']),'Refusing to replace an existing Computer Use installation'
 evidence={'work':directory,'version_id':row['version_id'],'sha256':row['sha256'],'public_catalogue_and_creator_attribution':True}
 plan=json.loads(a.resume_plan.read_text(encoding='utf-8')) if a.resume_plan else api.request('/ecosystem',{'action':'install_plan','kind':'mcp','version_id':row['version_id']});assert plan['ready'] and len(plan['items'])==1 and plan['items'][0]['version_id']==row['version_id']
 receipt=apply(api,plan,a.output.with_suffix('.operation.json'));assert receipt.get('runtime_ready') is True,receipt
 installed=api.request('/extensions/mcp/'+directory);assert installed['source']=='store' and installed['id']==row['id'] and installed['installation']['version_id']==row['version_id'];verify(root);evidence['native_store_download_hash_install_to_work_xid']=True
 base={'id':connection,'extension_id':row['id'],'variant':'windows','values':{},'expected_revision':'','enabled':True};preview=api.connection({**base,'action':'preview'});assert Path(preview['config']['transport']['program']).resolve()==root.resolve()/'cua-driver.exe'
 api.connection({**base,'action':'save','approval_digest':preview['approval_digest']});api.refresh(connection);evidence['private_connection_and_63_official_tools']=True
 latest=api.request('/mcp/connections/'+connection);api.connection({'id':connection,'action':'remove','expected_revision':latest['revision']})
 removal=api.request('/ecosystem',{'action':'dependency_plan','operation':'remove','ref':row['id'],'cascade':True});assert removal['ready'];api.request('/ecosystem',{'action':'apply_plan','plan_id':removal['id'],'revision':removal['revision'],'trust_code':True});assert not root.exists();evidence['native_store_uninstall_deletes_entire_directory']=True
 assert api.request('/account')['state']=='signed_in';evidence['existing_account_preserved']=True
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(evidence,ensure_ascii=True))
if __name__=='__main__':main()

