import pathlib, re

base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')
files = ['index.html','hotel.html','planes.html','sede.html','contacto.html','suites.html','camping.html']
for name in files:
    p = base/name
    s = p.read_text(encoding='utf-8')
    if 'href="empresas.html"' in s:
        print(name, 'skip')
        continue
    # try common patterns: insert before Contacto link
    patterns = [
        (r'(\s*<a href="sede.html"[^>]*>Experiencias</a>)(\s*<a href="contacto.html")', r'\1\n        <a href="empresas.html">Empresas</a>\2'),
        (r'(<a[^>]*href="sede.html"[^>]*>Experiencias</a>)(<a[^>]*href="contacto.html")', r'\1<a href="empresas.html">Empresas</a>\2'),
        (r'(\s*<a class="active" href="sede.html">Experiencias</a>)(\s*<a href="contacto.html")', r'\1\n        <a href="empresas.html">Empresas</a>\2'),
    ]
    replaced = False
    for pat, repl in patterns:
        if re.search(pat, s):
            s = re.sub(pat, repl, s, count=1)
            replaced = True
            break
    if not replaced:
        print(name, 'NOT replaced')
    else:
        p.write_text(s, encoding='utf-8')
        print(name, 'updated')
