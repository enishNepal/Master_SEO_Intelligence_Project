#!/usr/bin/env python3
"""Validate an evidence CSV structurally; not a factual truth check."""
import csv, sys
from datetime import date
required = {"claim_id","claim","status","source","date","scope","method","evidence","reviewer","notes"}
states = {"observed","client-provided","estimated","hypothesis","recommended","unknown"}
def validate(path):
    errors=[]; seen=set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        r=csv.DictReader(f)
        if not required.issubset(r.fieldnames or []): return ["Missing required columns"]
        for i,row in enumerate(r,2):
            key=row["claim_id"].strip(); status=row["status"].strip().lower()
            if not key or key in seen: errors.append(f"Row {i}: missing/duplicate claim ID")
            seen.add(key)
            if not row["claim"].strip() or not row["scope"].strip(): errors.append(f"Row {i}: missing claim/scope")
            if status not in states: errors.append(f"Row {i}: invalid status")
            if status in {"observed","client-provided","estimated"}:
                for field in ("source","date","method","evidence"):
                    if not row[field].strip(): errors.append(f"Row {i}: missing {field}")
                try: date.fromisoformat(row["date"])
                except ValueError: errors.append(f"Row {i}: date must be YYYY-MM-DD")
            elif not row["notes"].strip(): errors.append(f"Row {i}: explain unresolved/recommended claim")
    if not seen: errors.append("No evidence rows")
    return errors
if __name__=="__main__":
    failures=validate(sys.argv[1])
    print("\n".join(failures) if failures else "PASS: evidence CSV structure only")
    sys.exit(bool(failures))
