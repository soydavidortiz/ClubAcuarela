import pathlib, re
base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')
# use optimized logo if available, fallback to original
logo_src = 'assets/original/LOGO-ACUARELA-300x132-1-a55d3cf2.webp'
old = '<a class="brand" href="index.html"><span class="brand-mark">A</span><span>Acuarela Cajasan</span></a>'
new = f'<a class="brand" href="index.html"><img class="brand-logo" src="{logo_src}" alt="Acuarela Cajasan"></a>'
old_footer = '<div class="brand" style="margin-bottom:.8rem"><span class="brand-mark">A</span><span>Acuarela Cajasan</span></div>'
new_footer = f'<div class="brand" style="margin-bottom:.8rem"><img class="brand-logo footer-logo" src="{logo_src}" alt="Acuarela Cajasan"></div>'
for name in ['index.html','hotel.html','planes.html','sede.html','contacto.html','suites.html','camping.html']:
    p=base/name
    s=p.read_text(encoding='utf-8')
    changed=False
    if old in s:
        s=s.replace(old,new); changed=True
    if old_footer in s:
        s=s.replace(old_footer,new_footer); changed=True
    if changed:
        p.write_text(s,encoding='utf-8')
        print(name,'updated')
    else:
        print(name,'no change')
