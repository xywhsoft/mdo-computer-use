"""Reuse the mainline mdo source and its verified SDK; never export another SDK."""
from __future__ import annotations
import json,subprocess,sys
from pathlib import Path
from .__main__ import ROOT,STATE,HOST_SOURCE,write_json,sha256

def build(repository:Path)->Path:
    sdk=repository.resolve(strict=True)
    lock=json.loads((HOST_SOURCE/'deps.lock').read_text(encoding='utf-8'))
    if not (sdk/'.mdo-sdk-overlay.json').exists() or json.loads((sdk/'.mdo-sdk-overlay.json').read_text(encoding='utf-8'))!=lock['sdk_overlay']:
        raise RuntimeError('Choose an existing verified mainline SDK export; this project does not create SDK copies')
    sys.path.insert(0,str(HOST_SOURCE/'tools'));import build_mdo
    build_mdo.verify_dependencies(sdk,lock)
    with (STATE/'build.log').open('wb') as log:
        subprocess.run([sys.executable,str(HOST_SOURCE/'tools/build_mdo.py'),'--xserver-root',str(sdk),'--host-dir',str(HOST_SOURCE/'.build/host'),'--output',str(ROOT/'mdo.exe')],cwd=HOST_SOURCE,check=True,stdout=log,stderr=subprocess.STDOUT)
    binary=ROOT/'mdo.exe'
    write_json(STATE/'deployment.json',{'schema_version':1,'source':str(HOST_SOURCE),'path':str(binary),'sha256':sha256(binary),'bytes':binary.stat().st_size,'version':json.loads((HOST_SOURCE/'app/release.json').read_text())['version_name'],'source_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=HOST_SOURCE,text=True).strip(),'deps_lock_sha256':sha256(HOST_SOURCE/'deps.lock'),'sdk_overlay_sha256':lock['sdk_overlay']['sha256']})
    return binary
