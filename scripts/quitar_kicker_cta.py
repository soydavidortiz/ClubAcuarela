import pathlib, re

base = pathlib.Path(r"c:\wamp64\www\acuarela")
pat = re.compile(r'(<div class="container cta-full-inner[^>]*>[\s\S]*?)<div class="kicker">[^<]*</div>\s*')

files = list(base.glob("*.html")) + list((base / "blog").glob("*.html"))
changed = 0
total = 0
for f in files:
    s = f.read_text(encoding="utf-8")
    n, c = pat.subn(r"\1", s, count=1)
    if c:
        f.write_text(n, encoding="utf-8")
        changed += 1
        total += c
print(f"{changed} archivos, {total} kickers eliminados del CTA")
