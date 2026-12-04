import pathlib

base = pathlib.Path(r"c:\wamp64\www\acuarela")
src = base / "blog.html"
dst = base / "blog" / "index.html"

s = src.read_text(encoding="utf-8")

# Artículos: blog/slug -> slug (misma carpeta)
s = s.replace('href="blog/', 'href="')

# Recursos y scripts
s = s.replace('href="styles.css"', 'href="../styles.css"')
s = s.replace('href="styles-v2.css', 'href="../styles-v2.css')
s = s.replace('src="assets/', 'src="../assets/')
s = s.replace('srcset="assets/', 'srcset="../assets/')
s = s.replace("this.src='assets/", "this.src='../assets/")
s = s.replace('<script src="app.js"', '<script src="../app.js"')

# Enlaces a páginas del sitio
for page in ("index", "hotel", "suites", "camping", "planes", "sede", "empresas", "contacto"):
    s = s.replace(f'href="{page}"', f'href="../{page}"')

# Enlace activo del menú Blog
s = s.replace('<a class="active" href="blog">Blog</a>', '<a class="active" href="./">Blog</a>')

dst.write_text(s, encoding="utf-8")
print(f"Creado {dst} ({len(s)} bytes)")
