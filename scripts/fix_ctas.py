import re, pathlib

base = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta')
pages = {
  'hotel.html': 'assets/pc/hotel-sede-recreacional-ce17f270.webp',
  'planes.html': 'assets/pc/694aaf46-d328-4aaa-91ca-773c318da631-b3af2221.webp',
  'sede.html': 'assets/pc/40_--4cca746f.webp',
  'contacto.html': 'assets/pc/club-acuarela-8432ce06.webp',
}
for name, img in pages.items():
    p = base/name
    s = p.read_text(encoding='utf-8')
    pattern = r'<section class="reveal-up">\s*<div class="container cta-panel">(.*?)</div>\s*</section>'
    m = re.search(pattern, s, re.S)
    if not m:
        print(name, 'no match')
        continue
    inner = m.group(1).strip()
    mob = img.replace('/pc/','/mobile/')
    tab = img.replace('/pc/','/tablet/')
    # normalize inner: if it has two top-level divs (text + actions) keep them inside a centered wrapper
    new = (
      '<section class="cta-full reveal-up">'
      '<div class="cta-full-bg"><picture>'
      f'<source media="(max-width:720px)" srcset="{mob}">'
      f'<source media="(max-width:1100px)" srcset="{tab}">'
      f'<img src="{img}" alt="Acuarela Cajasan" loading="lazy">'
      '</picture></div>'
      '<div class="cta-full-overlay"></div>'
      f'<div class="container cta-full-inner reveal-scale"><div class="cta-full-content">{inner}</div></div>'
      '</section>'
    )
    s = s[:m.start()] + new + s[m.end():]
    p.write_text(s, encoding='utf-8')
    print(name, 'ok')
