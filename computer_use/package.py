"""Publish a real MCP directory ZIP. JSON never carries program bytes."""
from __future__ import annotations
import hashlib,json,os,uuid,zipfile
from pathlib import Path
from .driver import LOCK,verify

PACKAGE=Path(__file__).resolve().parent
VERSION='0.3.0'
def manifest():
    return dict(kind='mcp',id='mcp:mdo.computer-use',alias='cua-driver',name='Computer Use（Cua Driver）',entry='mcp.json',platforms=['windows-x86_64'],version=VERSION,
        description='让 Agent 通过截图、鼠标键盘及控件操作 Windows 桌面和 Chromium 浏览器。',author='Cua AI, Inc.',copyright='Copyright (c) 2025 Cua AI, Inc.',license='MIT',homepage=LOCK['release'],readme='README.md')

def recipe():
    value=json.loads((PACKAGE/'template.json').read_text(encoding='utf-8'))
    assert value['format']=='mdo.mcp-template.v1' and value['inputs']==[]
    for variant in value['variants']:
        assert variant['config']['transport']['program']=='cua-driver.exe'
    return value

def bundle(directory:Path,output:Path)->Path:
    directory=directory.resolve(strict=True);verify(directory)
    license=(PACKAGE/'licenses/Cua-LICENSE.md').read_bytes()
    if not license.startswith(b'MIT License') or b'Copyright (c) 2025 Cua AI, Inc.' not in license:raise ValueError('Pinned upstream license is missing')
    docs={'extension.json':manifest(),'mcp.json':recipe(),'provenance.json':{**LOCK,'license_file_sha256':hashlib.sha256(license).hexdigest(),'license_source':'https://github.com/trycua/cua/blob/'+LOCK['source_commit']+'/LICENSE.md'}}
    output=output.resolve();output.parent.mkdir(parents=True,exist_ok=True);pending=output.with_name(output.name+'.'+uuid.uuid4().hex+'.pending')
    try:
        with zipfile.ZipFile(pending,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
            def put(name,data,executable=False):
                entry=zipfile.ZipInfo(name,(1980,1,1,0,0,0));entry.create_system=3;entry.external_attr=(0o100755 if executable else 0o100644)<<16;entry.compress_type=zipfile.ZIP_DEFLATED
                if isinstance(data,bytes):archive.writestr(entry,data);return
                sha=hashlib.sha256();size=0
                with data.open('rb') as source,archive.open(entry,'w') as dest:
                    for block in iter(lambda:source.read(1024*1024),b''):sha.update(block);size+=len(block);dest.write(block)
                expected=LOCK['files'][name]
                if size!=expected['bytes'] or sha.hexdigest()!=expected['sha256']:raise ValueError('Driver changed during packaging: '+name)
            for name,value in docs.items():put(name,(json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode())
            put('LICENSE.md',license);put('README.md',(PACKAGE/'package-readme.md').read_bytes())
            for name in sorted(LOCK['files']):put(name,directory/name,name.endswith('.exe'))
        with zipfile.ZipFile(pending) as archive:
            if archive.testzip() is not None:raise ValueError('ZIP CRC verification failed')
            assert set(archive.namelist())==set(LOCK['files'])|set(docs)|{'LICENSE.md','README.md'}
        if pending.stat().st_size>100*1024*1024:raise ValueError('Base package exceeds creator version quota')
        os.replace(pending,output)
    finally:pending.unlink(missing_ok=True)
    return output
