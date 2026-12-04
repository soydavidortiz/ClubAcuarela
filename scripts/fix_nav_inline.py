import pathlib, re
base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')
for name in ['planes.html','sede.html','contacto.html']:
    p=base/name
    s=p.read_text(encoding='utf-8')
    pat = r'(<a href="index.html"(?: class="active")?>Inicio</a>)\s*(<a href="hotel.html"(?: class="active")?>Hospedaje</a>)'
    m = re.search(pat,s)
    if not m:
        print(name,'no match')
        continue
    repl = (
        m.group(1) + '\n        '
        '<div class="nav-item has-sub">\n'
        '          <a href="hotel.html">Hospedaje</a>\n'
        '          <div class="sub-menu">\n'
        '            <a href="hotel.html">Hotel</a>\n'
        '            <a href="https://clubacuarela.com/hotel/habitaciones/">Habitaciones</a>\n'
        '            <a href="suites.html">Suites</a>\n'
        '            <a href="camping.html">Camping</a>\n'
        '          </div>\n'
        '        </div>'
    )
    s = s[:m.start()] + repl + s[m.end():]
    p.write_text(s,encoding='utf-8')
    print(name,'updated')
