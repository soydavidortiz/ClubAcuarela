import pathlib
base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')
needle = '            <a href="https://clubacuarela.com/hotel/habitaciones/">Habitaciones</a>\n'
for name in ['index.html','hotel.html','planes.html','sede.html','contacto.html','suites.html','camping.html']:
    p=base/name
    s=p.read_text(encoding='utf-8')
    if needle in s:
        s=s.replace(needle,'')
        p.write_text(s,encoding='utf-8')
        print(name,'updated')
    else:
        print(name,'not found')
