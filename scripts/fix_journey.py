import pathlib
p=pathlib.Path(r'c:\wamp64\www\acuarela\propuesta\index.html')
s=p.read_text(encoding='utf-8')
old = '            <div class="journey-bg"><img src="assets/tablet/como-llegar-acaurela-cajasan-1-bb602ed5.webp" alt="Cómo llegar" loading="lazy" onerror="this.onerror=null;this.src=\'assets/original/como-llegar-acaurela-cajasan-1-bb602ed5.webp\'"></picture></div>'
if old not in s:
    print('NOT FOUND')
    raise SystemExit(1)
new = '            <div class="journey-bg"><img src="assets/tablet/como-llegar-acaurela-cajasan-1-bb602ed5.webp" alt="Cómo llegar" loading="lazy" onerror="this.onerror=null;this.src=\'assets/original/como-llegar-acaurela-cajasan-1-bb602ed5.webp\'"></div>'
s=s.replace(old,new)
p.write_text(s,encoding='utf-8')
print('fixed')
