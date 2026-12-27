#!/usr/bin/env python3
"""Validate company/costs.jsonl: one JSON object per line, trailing newline,
and no company-touching commit dated after the latest ledger entry.
Seeded failing cases: the Dec 24 concatenated line 68 (split 2026-12-26);
the unlogged 2026-12-27 Agensi run (9a14b18, backfilled same day).
Run before every commit that appends to the ledger."""
import json, pathlib, subprocess, sys
p = pathlib.Path(__file__).resolve().parent.parent / "company" / "costs.jsonl"
raw = p.read_bytes()
if not raw.endswith(b"\n"):
    print("FAIL: costs.jsonl missing trailing newline (append would concatenate)"); sys.exit(1)
lines = raw.decode().splitlines()
for i, line in enumerate(lines, 1):
    try:
        obj = json.loads(line)
    except Exception as e:
        print(f"FAIL: line {i} unparseable: {e}"); sys.exit(1)
    if not isinstance(obj, dict):
        print(f"FAIL: line {i} is not a JSON object"); sys.exit(1)
dates=[json.loads(l).get("date","") for l in lines]
latest=max(dates) if dates else ""
root=p.parent.parent
try:
    out=subprocess.run(["git","-C",str(root),"log","-1","--format=%cs %h %s","--","company/"],
                       capture_output=True,text=True,timeout=10)
    last=out.stdout.strip() if out.returncode==0 else ""
except Exception:
    last=""
if last and latest and last[:10] > latest:
    print(f"FAIL: company commit {last} is dated after latest ledger entry {latest} (unlogged run?)")
    sys.exit(1)
print(f"PASS ledger: {len(lines)} entries, one JSON object per line, latest {latest}")
