"""Thin HTTP/SDK access to a running mdo. Write tokens stay in memory."""
import json,time,urllib.request,urllib.error,hashlib
from pathlib import Path
class Api:
 def __init__(self,url):self.url=url;self.token=''
 def request(self,path,body=None,method=None,raw=None):
  method=method or ('POST' if body is not None else 'GET');headers={}
  if method not in ('GET','HEAD'):
   with urllib.request.urlopen(self.url+'/api/v1/bootstrap',timeout=10) as r:self.token=r.headers['X-Mdo-Write-Token']
   headers['X-Mdo-Write-Token']=self.token
  data=None
  if raw is not None:data=raw;headers['Content-Type']='application/octet-stream'
  elif body is not None:data=json.dumps(body,ensure_ascii=False).encode();headers['Content-Type']='application/json'
  try:
   with urllib.request.urlopen(urllib.request.Request(self.url+'/api/v1'+path,data=data,headers=headers,method=method),timeout=180) as r:result=json.load(r)
  except urllib.error.HTTPError as e:raise RuntimeError(str(e.code)+' '+path+' '+e.read().decode()[:1500]) from None
  if result.get('ok') is False:raise RuntimeError(path+' '+str(result.get('error')))
  return result.get('data',result)
 def sdk(self,method,params):return self.request('/application/call',{'method':method,'params':params,'context':{'project':'default','extension':'mdo.extension-store'}})
 def connection(self,body):return self.request('/mcp/connections',body)
 def refresh(self,server):
  op=self.request('/mcp/'+server+'/refresh',{'operation_id':'op-c-'+__import__('uuid').uuid4().hex});end=time.monotonic()+45
  while not op.get('terminal') and time.monotonic()<end:time.sleep(.1);op=self.request('/operations/'+op['id'])
  if op.get('state')!='succeeded':raise AssertionError(op)
  assert op['result']['connected'] and op['result']['discovered_tools']==63,op
  return op
 def install(self,archive,directory,revision=''):
  archive=Path(archive)
  with archive.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
  task=self.request('/extension-tasks',{'kind':'mcp','purpose':'install','sha256':sha,'bytes':archive.stat().st_size});path='/extension-tasks/'+task['id']
  with archive.open('rb') as f:
   at=0
   while block:=f.read(1024*1024):self.request(path+'/chunks/'+str(at),method='PUT',raw=block);at+=len(block)
  self.request(path+'/seal',{})
  return self.request(path+'/install',{'id':directory,'expected_revision':revision,'trust_code':True,'enabled':True})
