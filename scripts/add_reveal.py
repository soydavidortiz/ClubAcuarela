import re, pathlib
base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')
for name in ['hotel.html','planes.html','sede.html','contacto.html']:
    p = base/name
    s = p.read_text(encoding='utf-8')
    # add reveal-up to section tags without class
    s = re.sub(r'<section(?![^>]*class=)', '<section class="reveal-up"', s)
    # add reveal-up to section tags with class but no reveal
    def add_reveal(m):
        tag = m.group(0)
        if 'reveal' in tag: return tag
        return tag.replace('class="', 'class="reveal-up ', 1)
    s = re.sub(r'<section[^>]*class="[^"]*"[^>]*>', add_reveal, s)
    p.write_text(s, encoding='utf-8')
print('ok')
