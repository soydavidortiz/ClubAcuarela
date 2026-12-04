import pathlib, re
base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')
files = ['index.html','hotel.html','planes.html','sede.html','contacto.html','suites.html','camping.html']
for name in files:
    p=base/name
    s=p.read_text(encoding='utf-8')
    is_home = name=='index.html'
    is_hotel_area = name in ['hotel.html','suites.html','camping.html']
    inicio = '        <a class="active" href="index.html">Inicio</a>' if is_home else '        <a href="index.html">Inicio</a>'
    navitem_cls = 'nav-item has-sub active' if is_hotel_area else 'nav-item has-sub'
    hotel_link_active = ' class="active"' if name=='hotel.html' else ''
    suites_active = ' class="active"' if name=='suites.html' else ''
    camping_active = ' class="active"' if name=='camping.html' else ''
    repl = (
        f'{inicio}\n'
        f'        <div class="{navitem_cls}">\n'
        f'          <a href="hotel.html"{hotel_link_active}>Hospedaje</a>\n'
        f'          <div class="sub-menu">\n'
        f'            <a href="hotel.html"{hotel_link_active}>Hotel</a>\n'
        f'            <a href="https://clubacuarela.com/hotel/habitaciones/">Habitaciones</a>\n'
        f'            <a href="suites.html"{suites_active}>Suites</a>\n'
        f'            <a href="camping.html"{camping_active}>Camping</a>\n'
        f'          </div>\n'
        f'        </div>'
    )
    patterns = [
        r'        <a class="active" href="index.html">Inicio</a>\n        <a href="hotel.html">Hospedaje</a>',
        r'        <a href="index.html">Inicio</a>\n        <a class="active" href="hotel.html">Hospedaje</a>',
        r'        <a href="index.html">Inicio</a>\n        <a href="hotel.html">Hospedaje</a>',
    ]
    replaced=False
    for pat in patterns:
        if re.search(pat,s):
            s=re.sub(pat,repl,s,count=1)
            replaced=True
            break
    if replaced:
        p.write_text(s,encoding='utf-8')
        print(name,'nav updated')
    else:
        print(name,'nav NOT updated')
