#!/usr/bin/env python3
"""Validate company/costs.jsonl: one JSON object per line, trailing newline,
and no company-touching commit dated after the latest ledger entry.
Seeded failing cases: the Dec 24 concatenated line 68 (split 2026-12-26);
the unlogged 2026-12-27 Agensi run (9a14b18, backfilled same day).
Run before every commit that appends to the ledger."""
import json, pathlib, subprocess, sys
from datetime import datetime
from zoneinfo import ZoneInfo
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
    out=subprocess.run(["git","-C",str(root),"log","-1","--format=%cI %h %s","--","company/"],
                       capture_output=True,text=True,timeout=10)
    raw_last=out.stdout.strip() if out.returncode==0 else ""
    # Ledger dates are America/New_York; commit dates may be UTC.
    # Convert before comparing (seeded case: 236866c 2026-12-28T02:25Z
    # is a 2026-12-27 ET run and must not false-fail).
    if raw_last:
        iso, rest = raw_last.split(" ",1)
        et = datetime.fromisoformat(iso).astimezone(ZoneInfo("America/New_York"))
        last = f"{et.date().isoformat()} {rest}"
    else:
        last = ""
except Exception:
    last=""
if last and latest and last[:10] > latest:
    print(f"FAIL: company commit {last} is dated after latest ledger entry {latest} (unlogged run?)")
    sys.exit(1)
print(f"PASS ledger: {len(lines)} entries, one JSON object per line, latest {latest}")
