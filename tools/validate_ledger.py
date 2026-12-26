#!/usr/bin/env python3
"""Validate company/costs.jsonl: one JSON object per line, trailing newline.
Seeded failing case: the Dec 24 concatenated line 68 (split 2026-12-26).
Run before every commit that appends to the ledger."""
import json, pathlib, sys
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
print(f"PASS ledger: {len(lines)} entries, one JSON object per line")
