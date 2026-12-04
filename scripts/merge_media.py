import json, re, os
from pathlib import Path
base=Path(r'c:\wamp64\www\acuarela\propuesta')
urls=set(json.loads((base/'assets/media-unique.json').read_text(encoding='utf-8')))
for p in base.glob('content/*.md'):
    txt=p.read_text(encoding='utf-8')
    urls.update(re.findall(r'https://clubacuarela\.com/wp-content/uploads/[^\s)\"\']+', txt))
    urls.update(re.findall(r'https?://[^\s)\"\']+\.(?:mp4|webm|mov|ogg)', txt, re.I))
clean=set()
for u in urls:
    u=u.rstrip('"\'\\,)')
    u=u.replace('\\)','')
    clean.add(u)
out=sorted(clean)
(base/'assets/media-unique-all.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
exts={}
for u in out:
    e=os.path.splitext(u.split('?')[0])[1].lower() or '(none)'
    exts[e]=exts.get(e,0)+1
print(len(out))
print(json.dumps(exts,indent=2,ensure_ascii=False))
