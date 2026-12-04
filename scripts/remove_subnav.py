import pathlib, re
base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')
for name in ['hotel.html','suites.html','camping.html']:
    p = base/name
    s = p.read_text(encoding='utf-8')
    s2 = re.sub(r'\n\s*<section class="subnav-wrap">.*?</section>\n', '\n', s, flags=re.S)
    if s2 == s:
        print(name, 'no subnav removed')
    else:
        p.write_text(s2, encoding='utf-8')
        print(name, 'subnav removed')
