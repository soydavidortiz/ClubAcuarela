import hashlib, os, re, json
from urllib.parse import urlparse, unquote
from pathlib import Path
base=Path(r'c:\wamp64\www\acuarela\propuesta')
def safe_name(url):
    path = urlparse(url).path
    name = os.path.basename(unquote(path)) or "file"
    name = re.sub(r'[^A-Za-z0-9._-]+', '_', name)
    if not name:
        name = hashlib.md5(url.encode()).hexdigest()
    return name
pick=[
 'https://clubacuarela.com/wp-content/uploads/2024/11/LOGO-ACUARELA-300x132-1.webp',
 'https://clubacuarela.com/wp-content/uploads/2024/11/club-acuarela.jpg',
 'https://clubacuarela.com/wp-content/uploads/2024/11/40_-.jpg',
 'https://clubacuarela.com/wp-content/uploads/2024/12/hotel-sede-recreacional.jpg',
 'https://clubacuarela.com/wp-content/uploads/2024/11/1G2A6885.jpg',
 'https://clubacuarela.com/wp-content/uploads/2024/12/habitaciones-hotel-acuarela-cajasan.jpg',
 'https://clubacuarela.com/wp-content/uploads/2024/11/1G2A6966.jpg',
 'https://clubacuarela.com/wp-content/uploads/2024/11/1G2A6739-1.jpg',
 'https://clubacuarela.com/wp-content/uploads/2025/02/como-llegar-acaurela-cajasan-1.webp',
 'https://clubacuarela.com/wp-content/uploads/2025/03/yoga.jpg',
 'https://clubacuarela.com/wp-content/uploads/2026/06/694aaf46-d328-4aaa-91ca-773c318da631.jpg',
 'https://clubacuarela.com/wp-content/uploads/2024/11/1G2A6931-1.jpg',
]
for u in pick:
    name=safe_name(u); ext=os.path.splitext(name)[1].lower(); stem=os.path.splitext(name)[0]; key=hashlib.md5(u.encode()).hexdigest()[:8]; base_name=f"{stem}-{key}{ext}"; out_stem=os.path.splitext(base_name)[0]
    print(u)
    print('  ORIG=assets/original/'+base_name)
    print('  PC=assets/pc/'+out_stem+'.webp')
    print('  TAB=assets/tablet/'+out_stem+'.webp')
    print('  MOB=assets/mobile/'+out_stem+'.webp')
    print()
