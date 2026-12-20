#!/usr/bin/env python3
"""Aggregate nonoverlapping GSC export rows (clicks/impressions); no position averaging."""
import csv, json, sys
def aggregate(path):
    clicks=impressions=0; count=0
    with open(path,newline="",encoding="utf-8-sig") as f:
        r=csv.DictReader(f)
        if not {"clicks","impressions"}.issubset(r.fieldnames or []): raise ValueError("Require clicks, impressions columns")
        for row in r:
            c,i=int(row["clicks"]),int(row["impressions"])
            if c<0 or i<0 or c>i: raise ValueError("Invalid counts")
            clicks+=c; impressions+=i; count+=1
    return {"rows":count,"clicks":clicks,"impressions":impressions,"ctr_percent":100*clicks/impressions if impressions else None}
if __name__=="__main__":
    print(json.dumps(aggregate(sys.argv[1]),indent=2))
