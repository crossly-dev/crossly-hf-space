"""Validate index.html: well-formed, required landmarks, and every https link answers 200."""
import sys, urllib.request, urllib.error
from html.parser import HTMLParser

VOID = {"meta","link","br","hr","img","input","source","area","base","col","embed","track","wbr"}

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.links=set(); s.tags=set(); s.errors=[]; s.ids=set()
    def handle_starttag(s,t,a):
        s.tags.add(t); d=dict(a)
        if d.get("href","").startswith("https://"): s.links.add(d["href"])
        if "id" in d:
            if d["id"] in s.ids: s.errors.append("duplicate id "+d["id"])
            s.ids.add(d["id"])
        if t not in VOID: s.stack.append(t)
    def handle_endtag(s,t):
        if t in VOID: return
        if not s.stack or s.stack[-1]!=t: s.errors.append(f"mismatched </{t}> (open: {s.stack[-1:]})")
        else: s.stack.pop()

src=open("index.html",encoding="utf8").read()
assert src.lower().startswith("<!doctype html>"), "missing doctype"
p=P(); p.feed(src)
p.errors += [f"unclosed <{t}>" for t in p.stack]
for need in ("html","title","main","header","footer","h1"):
    if need not in p.tags: p.errors.append("missing <%s>"%need)
if 'lang="' not in src: p.errors.append("missing lang")
if p.errors: sys.exit("HTML problems: "+"; ".join(p.errors))
print("html ok;", len(p.links), "https links")

SKIP_STATUS = {"https://www.npmjs.com/package/@crossly/mcp": "https://registry.npmjs.org/@crossly%2fmcp"}
bad=[]
for u in sorted(p.links):
    t=SKIP_STATUS.get(u,u)
    try:
        r=urllib.request.urlopen(urllib.request.Request(t,headers={"User-Agent":"crossly-hf-space-check"}),timeout=30)
        code=r.status
    except urllib.error.HTTPError as e: code=e.code
    except Exception as e: code=str(e)
    print(code,u)
    if code!=200: bad.append(u)
sys.exit("non-200: %s"%bad if bad else 0)
