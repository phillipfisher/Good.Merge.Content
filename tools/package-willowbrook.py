#!/usr/bin/env python3
"""Build the deterministic .goodmerge from the reviewed authored source.
This builds a candidate archive; runtime validator checks it before catalog listing.
"""
from pathlib import Path
import hashlib,json,zipfile,stat
R=Path(__file__).resolve().parents[1];Z=R/'zones/willowbrook-farm';P=R/'packages/willowbrook-farm-1.0.0.goodmerge'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=dict(type='zone',formatVersion=2,zoneId='39c1af87-c50a-43a2-a9b5-ba4bbbc071ba',slug='willowbrook-farm',contentVersion='1.0.0',minimumEngineVersion='1.0.0',publisher='Good Games',defaultLocale='en-US',supportedLocales=['en-US'],files={p.relative_to(Z).as_posix():h(p) for p in sorted(Z.rglob('*')) if p.is_file() and p.name!='manifest.json'})
(Z/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
P.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(P,'w',allowZip64=False) as z:
 for f in sorted(Z.rglob('*')):
    if not f.is_file():continue
    i=zipfile.ZipInfo(f.relative_to(Z).as_posix(),(2026,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=(stat.S_IFREG|0o644)<<16;z.writestr(i,f.read_bytes(),compresslevel=9)
with zipfile.ZipFile(P) as z:
 assert z.testzip() is None
 assert set(z.namelist())==set(manifest['files'])|{'manifest.json'}
 assert all(hashlib.sha256(z.read(f)).hexdigest()==d for f,d in manifest['files'].items())
 print(P.name,P.stat().st_size,h(P),'files',len(z.namelist()),'uncompressed',sum(info.file_size for info in z.infolist()))
