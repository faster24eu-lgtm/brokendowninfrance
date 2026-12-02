import os,re,json,glob,collections
R="/home/claude/site"; files=sorted(glob.glob(R+"/**/index.html",recursive=True))
inbound=collections.Counter(); rows=[]
def path(f): p=f[len(R):-len("index.html")]; return p or "/"
paths={path(f) for f in files}
for f in files:
    h=open(f).read(); p=path(f)
    t=re.search(r"<title>(.*?)</title>",h).group(1); d=re.search(r'name="description" content="(.*?)"',h).group(1)
    h1=len(re.findall(r"<h1",h)); can='rel="canonical"' in h
    lds=re.findall(r'<script type="application/ld\+json">(.*?)</script>',h); types=[json.loads(x)["@type"] for x in lds]
    text=re.sub(r"<[^>]+>"," ",re.search(r"<main[^>]*>(.*?)</main>",h,re.S).group(1)); words=len(text.split())
    links=set(re.findall(r'href="(/[^"]*)"',h)) - {"/styles.css","/favicon.svg","/apple-touch-icon.png","/locate.js"}
    for l in links:
        if l not in paths: print("BROKEN",p,"->",l)
        if l!=p: inbound[l]+=1
    body_links=set(re.findall(r'href="(/[^"]*)"',re.search(r"<main[^>]*>(.*?)</main>",h,re.S).group(1)))-{p}
    rows.append((p,len(t),len(d),h1,can,",".join(types),words,len(body_links)))
print(f"{'page':40}{'title':>6}{'desc':>6}{'h1':>4}{'canon':>7}  {'words':>6}{'in-body links':>15}  schema")
for p,t,d,h1,c,ty,w,bl in rows: print(f"{p:40}{t:>6}{d:>6}{h1:>4}{str(c):>7}  {w:>6}{bl:>15}  {ty}")
print("inbound links per page:",dict(inbound))
