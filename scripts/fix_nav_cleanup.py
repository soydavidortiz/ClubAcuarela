import pathlib, re
base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')

# remove subnav-wrap
for name in ['hotel.html','suites.html','camping.html']:
    p = base/name
    s = p.read_text(encoding='utf-8')
    s2 = re.sub(r'\n\s*<section class="subnav-wrap">.*?</section>\n', '\n', s, flags=re.S)
    if s2 == s:
        print(name, 'no subnav removed')
    else:
        p.write_text(s2, encoding='utf-8')
        print(name, 'subnav removed')

# inspect and fix dropdown for planes/sede/contacto
for name in ['planes.html','sede.html','contacto.html']:
    p=base/name
    s=p.read_text(encoding='utf-8')
    i=s.find('<nav class="navlinks"')
    if i!=-1:
        print('---',name)
        print(s[i:i+320])
    # build replacement regardless of which one is active, as long as Inicio and Hospedaje appear consecutively
    pat = r'        <a href="index.html"(?: class="active")?>Inicio</a>\n        <a href="hotel.html"(?: class="active")?>Hospedaje</a>'
    repl = (
        '        <a href="index.html">Inicio</a>\n'
        '        <div class="nav-item has-sub">\n'
        '          <a href="hotel.html">Hospedaje</a>\n'
        '          <div class="sub-menu">\n'
        '            <a href="hotel.html">Hotel</a>\n'
        '            <a href="https://clubacuarela.com/hotel/habitaciones/">Habitaciones</a>\n'
        '            <a href="suites.html">Suites</a>\n'
        '            <a href="camping.html">Camping</a>\n'
        '          </div>\n'
        '        </div>'
    )
    if re.search(pat,s):
        s=re.sub(pat,repl,s,count=1)
        p.write_text(s,encoding='utf-8')
        print(name,'nav updated')
    else:
        print(name,'nav NOT updated')
