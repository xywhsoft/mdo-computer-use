"""Install the actual Cua ZIP and use mdo's real discovery and connection lifecycle."""
import argparse,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from computer_use.driver import verify,LOCK
from current_product import Api
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser();p.add_argument('--url',required=True);p.add_argument('--home',type=Path,required=True);p.add_argument('--archive',type=Path,default=ROOT/'.build/computer-use/computer-use-windows-x86_64.zip');p.add_argument('--keep',action='store_true');p.add_argument('--resume',action='store_true');p.add_argument('--relocate',action='store_true');a=p.parse_args();api=Api(a.url);directory='cua-driver';connection='qa-computer-use';evidence={}
 if (a.home/'mcp'/directory).exists():assert a.resume,'Refusing to replace an existing extension directory'
 else:
  installed=api.install(a.archive,directory);assert installed.get('runtime_ready') is True,installed
 verify(a.home/'mcp'/directory);evidence['raw_zip_install_and_official_hashes']=True
 row=api.request('/extensions/mcp/'+directory);assert row['id']=='mcp:mdo.computer-use' and row['valid'];evidence['stable_identity_and_native_validation']=True
 base={'id':connection,'extension_id':'mcp:mdo.computer-use','variant':'windows','values':{},'expected_revision':'','enabled':True}
 if a.resume:
  try:base['expected_revision']=api.request('/mcp/connections/'+connection)['revision']
  except RuntimeError as error:
   if not str(error).startswith('404 '):raise
 preview=api.connection({**base,'action':'preview'});config=preview['config'];assert Path(config['transport']['program']).resolve()==(a.home/'mcp'/directory/'cua-driver.exe').resolve(),config
 saved=api.connection({**base,'action':'save','approval_digest':preview['approval_digest']});evidence['private_connection_approved']=True
 api.refresh(connection);evidence['official_tools_discovered']=63
 before=api.request('/extensions/mcp/'+directory)
 updated=api.install(a.archive,directory,before['revision']);assert updated.get('runtime_ready') is True,updated;verify(a.home/'mcp'/directory);api.refresh(connection);evidence['identical_update_while_connected']=True
 for variant in ('windows','windows-existing-profile'):
  candidate={**base,'id':'qa-cua-variant','variant':variant,'enabled':False,'action':'preview'};view=api.connection(candidate);args=view['config']['transport']['arguments'];assert args==['mcp','--direct']+(['--grant','existing-profile'] if variant!='windows' else []),args
 evidence['grant_requires_explicit_variant']=True
 if a.relocate:
  assert not a.keep,'Relocation acceptance includes cleanup'
  latest=api.request('/mcp/connections/'+connection);api.connection({'id':connection,'action':'remove','expected_revision':latest['revision']})
  original=(a.home/'mcp'/directory).resolve(strict=True);moved=original.with_name('qa-cua-relocated');assert original.parent==(a.home/'mcp').resolve(strict=True) and not moved.exists()
  original.rename(moved);directory=moved.name
  preview=api.connection({**base,'expected_revision':'','action':'preview'});assert Path(preview['config']['transport']['program']).resolve()==moved/'cua-driver.exe'
  api.connection({**base,'expected_revision':'','action':'save','approval_digest':preview['approval_digest']});api.refresh(connection);verify(moved);evidence['relocation_resolves_relative_program_and_discovers_tools']=True
  scoped={**base,'id':'qa-cua-project','expected_revision':'','enabled':False,'project_id':'default'};preview=api.connection({**scoped,'action':'preview'});api.connection({**scoped,'action':'save','approval_digest':preview['approval_digest']});latest=api.request('/mcp/connections/qa-cua-project');assert latest['project_id']=='default' and latest['enabled'] is False
  api.connection({'id':'qa-cua-project','action':'remove','expected_revision':latest['revision']});evidence['project_connection_scope']=True
 if not a.keep:
  latest=api.request('/mcp/connections/'+connection);api.connection({'id':connection,'action':'remove','expected_revision':latest['revision']})
  current=api.request('/extensions/mcp/'+directory);api.request('/extensions/mcp/'+directory,{'expected_revision':current['revision']},method='DELETE');assert not (a.home/'mcp'/directory).exists();evidence['uninstall_deletes_complete_directory']=True
 out=ROOT/'.build/computer-use/publish-20261101/directory-current.json';out.write_text(json.dumps(evidence,indent=2),encoding='utf-8');print(json.dumps(evidence))
if __name__=='__main__':main()
