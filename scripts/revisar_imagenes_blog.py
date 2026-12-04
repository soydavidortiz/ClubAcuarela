import pathlib, re

base = pathlib.Path(r"c:\wamp64\www\acuarela")
f = base / "blog" / "index.html"
s = f.read_text(encoding="utf-8")
srcs = sorted(set(re.findall(r'src="(\.\./assets/[^"]+)"', s)))
missing = []
for rel in srcs:
    p = base / rel.replace("../", "")
    if not p.exists():
        # buscar el mismo nombre en otras carpetas
        name = p.name
        alt = list((base / "assets").rglob(name))
        missing.append((rel, [str(x.relative_to(base)).replace("\\", "/") for x in alt[:3]]))
print(f"{len(srcs)} imagenes referenciadas, {len(missing)} faltantes")
for m in missing:
    print(m[0], "->", m[1])
