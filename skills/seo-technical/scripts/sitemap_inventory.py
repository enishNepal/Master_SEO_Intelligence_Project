#!/usr/bin/env python3
"""Inspect a locally saved XML sitemap; no crawling, fetching, or index verification."""
import xml.etree.ElementTree as ET, json, sys
from urllib.parse import urlsplit
from pathlib import Path
def inspect(path):
    raw=Path(path).read_bytes()
    if len(raw)>55*1024*1024 or b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper(): raise ValueError("Unsupported/unsafe XML")
    root=ET.fromstring(raw); ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
    kind=root.tag.split("}")[-1]
    if kind not in {"urlset","sitemapindex"}: raise ValueError("Not sitemap XML")
    nodes=root.findall("s:url/s:loc" if kind=="urlset" else "s:sitemap/s:loc",ns)
    urls=[(n.text or "").strip() for n in nodes]; invalid=[]
    for u in urls:
        p=urlsplit(u)
        if p.scheme not in {"http","https"} or not p.hostname or p.fragment or p.username or p.password: invalid.append(u)
    return {"kind":kind,"entries":len(urls),"unique_entries":len(set(urls)),"duplicates":len(urls)-len(set(urls)),"invalid":invalid,"urls":list(dict.fromkeys(urls)),"coverage":"local XML only; child indexes not fetched"}
if __name__=="__main__": print(json.dumps(inspect(sys.argv[1]),indent=2))
