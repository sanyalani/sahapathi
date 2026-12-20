#!/usr/bin/env python3
"""Fail if repo contains secrets or founder personal information. Run before every push."""
import pathlib, re, sys
PATTERNS = [r'ghp_[A-Za-z0-9]{20,}', r'sk-[A-Za-z0-9]{20,}', r'BEGIN .*PRIVATE KEY',
 r'(?i)(api[_-]?key|password|secret)\s*[:=]\s*\S+', r'sanyal\.ani@gmail\.com',
 r'312-973-0827', r'30 Halletts', r'(?i)pallavi', r'(?i)mount sinai', r'(?i)aetna']
bad=[]
for p in pathlib.Path('.').rglob('*'):
    if p.name=='scan_public.py' or '.git' in p.parts or p.suffix in ('.pyc','.mp3','.png','.jpg') or not p.is_file(): continue
    try: t=p.read_text(errors='ignore')
    except Exception: continue
    for pat in PATTERNS:
        if re.search(pat,t): bad.append((str(p),pat))
if bad:
    print('FAIL public scan:'); [print(b) for b in bad]; sys.exit(1)
print('PASS public scan: no secrets or personal information')
