import pathlib, re

base = pathlib.Path(r"c:\wamp64\www\acuarela")
pat = re.compile(r'href="((?!https?://|mailto:|tel:|javascript:|#)[^"]*?)\.html')
files = list(base.glob("*.html")) + list((base / "blog").glob("*.html"))
total = 0
changed_files = 0
for f in files:
    s = f.read_text(encoding="utf-8")
    n, c = pat.subn(r'href="\1', s)
    if c:
        f.write_text(n, encoding="utf-8")
        changed_files += 1
        total += c
print(f"{changed_files} archivos, {total} enlaces sin extension .html")
