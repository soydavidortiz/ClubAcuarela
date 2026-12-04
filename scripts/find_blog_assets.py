import json, pathlib
m=json.loads(pathlib.Path(r'c:\wamp64\www\acuarela\propuesta\assets\manifest.json').read_text(encoding='utf-8'))
want={
 'nuevas': ['nuevas-atracciones','atracciones-acuarela'],
 'kayak': ['paseo-kayak-cerca-bucaramanga-acuarela-cajasan','paseo-en-kayak'],
 'cajasanta': ['cajasanta'],
 'parque': ['parque-acuatico-mesa-de-los-santos','parque-acuatico'],
 'cable': ['cable-wake-en-bucaramanga','cable-wake-bucaramanga'],
 'cumple': ['sitios-celebrar-fiesta-cumpleanos','cumpleanos-con-piscina','cumpleanos'],
 'vacaciones': ['vacaciones-temporada-baja','vacaciones-temporada-alta-relajado'],
 'romantico': ['plan-romantico-acuarela-2025','plan-romantico'],
 'turismo': ['turismo-comunitario-otra-forma-de-viajar','turismo-comunitario'],
 'pasadia': ['pasadia-hotel-bucaramanga','pasadia-hotel'],
}
for label, pats in want.items():
    found=None
    for pat in pats:
        for e in m:
            u=e.get('url') or ''
            if pat in u and e.get('status')=='ok':
                # prefer larger jpg
                if not found: found=e
                if u.endswith('.jpg') and '-480x' not in u and '-980x' not in u:
                    found=e
                    break
        if found and (found.get('url','').endswith('.jpg') and '-480x' not in found.get('url','')):
            break
    if found:
        print(label,'URL',found['url'])
        print(' PC',found.get('variants',{}).get('pc',{}).get('path'))
        print(' TAB',found.get('variants',{}).get('tablet',{}).get('path'))
        print(' ORIG',found.get('original'))
    else:
        print(label,'NONE')
    print('---')
