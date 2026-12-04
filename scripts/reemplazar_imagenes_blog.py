import pathlib

base = pathlib.Path(r"c:\wamp64\www\acuarela")
mapping = {
    "DJI_0651-scaled-1f66d8c4": "eventos-deportivos-empresas-acuarela-cajasan-980x654-f64c5096",
    "DJI_0909-2-scaled-8e29c316": "40_--4cca746f",
    "DSC04552-scaled-8ad20149": "naturaleza-acuarela-cajasan-980x784-59bd6d54",
    "DSC04569-scaled-dce10b6f": "naturaleza-acuarela-cajasan-980x784-59bd6d54",
    "DSC05336-scaled-8da3b987": "eventos-deportivos-empresas-acuarela-cajasan-980x654-f64c5096",
    "DSC07347-scaled-d0b9f6db": "naturaleza-acuarela-cajasan-980x784-59bd6d54",
    "DSC07389-1-scaled-20086fcd": "paseo-kayak-acuarela-cajasan-980x653-e2e90473",
    "_dsc5538-2-b324cdd3": "hotel-sede-recreacional-ce17f270",
    "conservacion-del-ecosistema-acuarela-cajasan-scaled-19e68425": "naturaleza-acuarela-cajasan-980x784-59bd6d54",
    "crecimiento-empresarial-26c6da42": "empresarial-1-b545d78a",
    "piscina-sede-recreacional-2012438a": "piscina-sede-recreacional-980x653-b0296677",
    "sede-acuarela-eventos-empresariales-ab3156d2": "eventos-deportivos-empresas-acuarela-cajasan-980x654-f64c5096",
    "vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c": "40_--4cca746f",
}
files = [base / "blog.html", base / "blog" / "index.html"] + list((base / "blog").glob("*.html"))
n = 0
for f in files:
    s = f.read_text(encoding="utf-8")
    o = s
    for old, new in mapping.items():
        s = s.replace(old, new)
    if s != o:
        f.write_text(s, encoding="utf-8")
        n += 1
print(f"{n} archivos actualizados")
