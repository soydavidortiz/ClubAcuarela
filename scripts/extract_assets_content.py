import json, re, os, html
from pathlib import Path
from urllib.parse import urlparse, unquote

TOOL_OUT = Path(r"C:\Users\webmaster.comunicaci\.local\share\opencode\tool-output")
PAGES = {
    "inicio": "tool_1f90c35fe001s0dOJMomfPi416",
    "hotel": "tool_1f90c367b001Li32SAkDHb3ZuU",
    "sede-recreacional": "tool_1f90c36020016ezSdxZ1Nca40l",
    "lago": "tool_1f90c35f1001adFb3OZr6Un87J",
    "empresas": "tool_1f90c3620001eVUtzru4jGkz1J",
    "plan-dia": "tool_1f90c362b001FlZVxjvNZ6x3zG",
    "contacto": "tool_1f90c35ea001xcRDnYVJ1LwwfY",
}
BASE = Path(r"c:\wamp64\www\acuarela\propuesta")
CONTENT = BASE / "content"
ASSETS = BASE / "assets"

# extract media URLs
media_re = re.compile(r'https://clubacuarela\.com/wp-content/uploads/[^"\'\s)>\\]+')
# also capture video sources, mp4, webm
video_re = re.compile(r'https?://[^"\'\s)>\\]+\.(?:mp4|webm|ogg|mov)', re.I)

all_media = {}
page_texts = {}

def clean_text(t):
    t = re.sub(r'<script[^>]*>.*?</script>', ' ', t, flags=re.S|re.I)
    t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S|re.I)
    t = re.sub(r'<br\s*/?>', '\n', t, flags=re.I)
    t = re.sub(r'</(p|div|li|h1|h2|h3|h4|h5|h6|section|article|tr)>', '\n', t, flags=re.I)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
    t = t.replace('\xa0', ' ')
    lines = [re.sub(r'\s+', ' ', l).strip() for l in t.splitlines()]
    # dedupe consecutive
    out = []
    for l in lines:
        if not l: 
            if out and out[-1] != '':
                out.append('')
            continue
        if not out or out[-1] != l:
            out.append(l)
    return '\n'.join(out).strip()

for key, fname in PAGES.items():
    path = TOOL_OUT / fname
    if not path.exists():
        print('MISSING', path)
        continue
    raw = path.read_text(encoding='utf-8', errors='ignore')
    urls = set(media_re.findall(raw)) | set(video_re.findall(raw))
    # clean trailing punctuation artifacts
    cleaned = set()
    for u in urls:
        u = u.rstrip('\\"\'')
        u = u.replace('\\/', '/')
        cleaned.add(u)
    all_media[key] = sorted(cleaned)
    page_texts[key] = clean_text(raw)

# aggregate unique
unique = sorted(set(u for v in all_media.values() for u in v))

(ASSETS / 'media-by-page.json').write_text(json.dumps(all_media, indent=2, ensure_ascii=False), encoding='utf-8')
(ASSETS / 'media-unique.json').write_text(json.dumps(unique, indent=2, ensure_ascii=False), encoding='utf-8')

for key, text in page_texts.items():
    (CONTENT / f'{key}.txt').write_text(text, encoding='utf-8')

summary = {
    'pages': list(PAGES.keys()),
    'counts_by_page': {k: len(v) for k,v in all_media.items()},
    'unique_total': len(unique),
}
(CONTENT / 'extract-summary.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding='utf-8')
print(json.dumps(summary, indent=2, ensure_ascii=False))
