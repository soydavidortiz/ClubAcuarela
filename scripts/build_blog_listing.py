import pathlib, html
BASE = pathlib.Path(r"c:\wamp64\www\acuarela\propuesta")
posts = [
("nuevas-atracciones-en-acuarela-cajasan","Nuevas atracciones en Acuarela Cajasan","Ene 19, 2026","Noticias","Bienestar integral y nuevas experiencias orientadas a brindar más opciones de disfrute para afiliados y visitantes.","assets/tablet/club-acuarela-8432ce06.webp","assets/original/club-acuarela-8432ce06.jpg"),
("paseo-en-kayak-en-el-parque-acuatico-de-acuarela","Paseo en Kayak en el parque acuático de Acuarela","Ene 19, 2026","Noticias","Un plan familiar y recreativo cerca de Bucaramanga para disfrutar el lago y la naturaleza.","assets/tablet/paseo-kayak-cerca-bucaramanga-acuarela-cajasan-2-b00e4455.webp","assets/original/paseo-kayak-cerca-bucaramanga-acuarela-cajasan-2-b00e4455.jpg"),
("cajasanta-2025","Cajasanta 2025","Dic 9, 2025","Eventos","Una experiencia navideña con estaciones temáticas, actividades culturales y vivencias inmersivas.","assets/tablet/40_--4cca746f.webp","assets/original/40_--4cca746f.jpg"),
("parque-acuatico-mesa-de-los-santos","Parque acuático en la Mesa de los Santos","Nov 27, 2025","Noticias","El Acuaparque se consolida como una de las experiencias más atractivas del lago de Acuarela Cajasan.","assets/tablet/parque-acuatico-mesa-de-los-santos-b41c2109.webp","assets/original/parque-acuatico-mesa-de-los-santos-b41c2109.avif"),
("cable-wake-bucaramanga-mesa-de-los-santos","Cable Wake en Bucaramanga – Actividad en Acuarela","Nov 12, 2025","Noticias","Deslízate sobre el agua con una actividad emocionante en el lago de Acuarela Cajasan.","assets/tablet/cable-wake-bucaramanga-acuarela-1536x1152-1-1280x960-2bbd54c4.webp","assets/original/cable-wake-bucaramanga-acuarela-1536x1152-1-1280x960-2bbd54c4.jpg"),
("sitios-celebrar-fiesta-cumpleanos-bucaramanga","Cumpleaños con piscina en Bucaramanga | Parque Acuarela Cajasan","Nov 8, 2025","Noticias","Un lugar natural con piscina y zonas comunes para celebrar cumpleaños y eventos especiales.","assets/tablet/1G2A6866-scaled-1f30e27e.webp","assets/original/1G2A6866-scaled-1f30e27e.jpg"),
("vacaciones-temporada-alta-relajado-economico","Vacacionar en temporada baja: más relajado y económico","Oct 23, 2025","Noticias","Ventajas de viajar en temporada baja para disfrutar más, con tranquilidad y mejores condiciones.","assets/tablet/vacaciones-temporada-baja-1f0bc7c2.webp","assets/original/vacaciones-temporada-baja-1f0bc7c2.jpg"),
("plan-romantico-acuarela-2025","Plan romántico 2025","Sep 8, 2025","Eventos","Sorprende a tu pareja con un plan romántico en la Mesa de los Santos.","assets/tablet/hotel-sede-recreacional-ce17f270.webp","assets/original/hotel-sede-recreacional-ce17f270.jpg"),
("turismo-comunitario-otra-forma-de-viajar","Otra forma de viajar: turismo comunitario","Sep 1, 2025","Noticias","Conoce tradiciones, cultura y la vida cotidiana de las comunidades que habitan el destino.","assets/tablet/turismo-comunitario-otra-forma-de-viajar-8b527535.webp","assets/original/turismo-comunitario-otra-forma-de-viajar-8b527535.jpg"),
("pasadia-hotel-bucaramanga","Pasadía hotel en Bucaramanga","Ago 31, 2025","Noticias","Una alternativa natural cerca de Bucaramanga para disfrutar piscina, lago y descanso en un día.","assets/tablet/vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c.webp","assets/original/vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c.jpg"),
("cada-vez-mas-mujeres-viajan-solas","Cada vez más mujeres se animan a viajar solas","Ago 25, 2025","Noticias","Libertad, crecimiento personal y nuevas experiencias a través del turismo en solitario.","assets/tablet/DSC07389-1-scaled-20086fcd.webp","assets/original/DSC07389-1-scaled-20086fcd.jpg"),
("festival-de-cometas-2025","Festival de Cometas 2025","Ago 7, 2025","Eventos","Un encuentro familiar para crear y elevar cometas en medio del paisaje de la Mesa de los Santos.","assets/tablet/694aaf46-d328-4aaa-91ca-773c318da631-b3af2221.webp","assets/original/694aaf46-d328-4aaa-91ca-773c318da631-b3af2221.jpg"),
("pasadia-piscina-cerca-bucaramanga","¿Pasadía con piscina y cerca de Bucaramanga? Claro que sí","Jul 31, 2025","Noticias","A menos de una hora de Bucaramanga, disfruta piscina, lago y naturaleza en un solo día.","assets/tablet/piscina-sede-recreacional-2012438a.webp","assets/original/piscina-sede-recreacional-2012438a.jpg"),
("ia-companera-viaje-cabe-bolsillo","La IA, tu compañera de viaje que cabe en el bolsillo","Jul 30, 2025","Noticias","Herramientas de inteligencia artificial para planear, traducir y disfrutar mejor tus viajes.","assets/tablet/crecimiento-empresarial-26c6da42.webp","assets/original/crecimiento-empresarial-26c6da42.jpg"),
("festipatitas-2025","Festipatitas 2025","Jul 22, 2025","Eventos","Un festival pensado para disfrutar con las mascotas y compartir momentos especiales.","assets/tablet/conservacion-del-ecosistema-acuarela-cajasan-scaled-19e68425.webp","assets/original/conservacion-del-ecosistema-acuarela-cajasan-scaled-19e68425.jpg"),
("dia-lleno-de-diversion-junio-29-de-2025","Día lleno de diversión junio 29 de 2025","Jun 27, 2025","Eventos","Música en vivo, talleres y actividades recreativas para grandes y chicos.","assets/tablet/DJI_0651-scaled-1f66d8c4.webp","assets/original/DJI_0651-scaled-1f66d8c4.jpg"),
("vacaciones-recreativas-fantasia-junio-2025","Vacaciones recreativas: Fantasía","Jun 11, 2025","Eventos","Talleres, juegos, arte y actividades mágicas para una experiencia inolvidable.","assets/tablet/DSC04569-scaled-dce10b6f.webp","assets/original/DSC04569-scaled-dce10b6f.jpg"),
("vacaciones-recreativas-junio-2025","Vacaciones recreativas: Niños exploradores","Jun 11, 2025","Eventos","Aventura y diversión para los niños en planes vacacionales llenos de descubrimiento.","assets/tablet/DSC04552-scaled-8ad20149.webp","assets/original/DSC04552-scaled-8ad20149.jpg"),
("dia-del-padre-2025","Día del Padre","Jun 11, 2025","Eventos","Una celebración especial para honrar a papá con unión y alegría en Acuarela Cajasan.","assets/tablet/DSC05336-scaled-8da3b987.webp","assets/original/DSC05336-scaled-8da3b987.jpg"),
("festival-de-musica-urbana","Día del trabajo","May 1, 2025","Eventos","Jornada recreativa con deporte y actividades para celebrar el Día del Trabajo.","assets/tablet/sede-acuarela-eventos-empresariales-ab3156d2.webp","assets/original/sede-acuarela-eventos-empresariales-ab3156d2.jpg"),
("hospedaje-en-la-mesa-de-los-santos","Hospedaje en la Mesa de los Santos","Mar 21, 2025","Noticias","Clima fresco, naturaleza y opciones de alojamiento para fines de semana o vacaciones.","assets/tablet/hotel-sede-recreacional-ce17f270.webp","assets/original/hotel-sede-recreacional-ce17f270.jpg"),
("pasadias-en-santander-planes-en-pareja-amigos-y-familia","Pasadías en Santander – Planes en pareja, amigos y familia","Feb 7, 2025","Noticias","Escapadas de un día en Santander con naturaleza, aventura y descanso.","assets/tablet/vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c.webp","assets/original/vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c.jpg"),
("acuarela-cajasan-un-lugar-para-fortalecer-vinculos-y-vivir-emociones-positivas","Acuarela Cajasan, un lugar para fortalecer vínculos y vivir emociones positivas","Dic 20, 2024","Noticias","Experiencias en la naturaleza para compartir en familia y fortalecer el bienestar.","assets/tablet/DSC07347-scaled-d0b9f6db.webp","assets/original/DSC07347-scaled-d0b9f6db.jpg"),
("cajasan-inaugura-nueva-sede-recreacional-en-la-mesa-de-los-santos","Cajasan inaugura nueva sede recreacional en la Mesa de Los Santos","Dic 18, 2024","Noticias","Un nuevo espacio para el bienestar, la felicidad y el turismo en Santander.","assets/tablet/_dsc5538-2-b324cdd3.webp","assets/original/_dsc5538-2-b324cdd3.jpg"),
("aventuras-descanso-club-acuarela-cajasan","Aventuras y descanso: Tu escapada perfecta en Acuarela Cajasan","Dic 8, 2024","Noticias","Diversión, relajación y naturaleza en un solo lugar para todos.","assets/tablet/DJI_0909-2-scaled-8e29c316.webp","assets/original/DJI_0909-2-scaled-8e29c316.jpg"),
("acuarela-se-pinta-de-azul","¡Acuarela se pinta de azul para todos!","Nov 25, 2024","Noticias","Acuarela se integra a Cajasan como centro turístico y de bienestar en la Mesa de los Santos.","assets/tablet/club-acuarela-8432ce06.webp","assets/original/club-acuarela-8432ce06.jpg"),
]
def e(s): return html.escape(s, quote=True)

def mini(p):
    slug,title,date,cat,excerpt,img,fb = p
    return f'''          <a class="post-mini" href="blog/{slug}.html">
            <div class="thumb"><img src="{img}" alt="{e(title)}" loading="lazy" onerror="this.onerror=null;this.src='{fb}'"></div>
            <div>
              <div class="post-meta-row"><span class="chip">{e(cat)}</span></div>
              <h3>{e(title)}</h3>
              <p>{e(date)} · {e(excerpt)}</p>
            </div>
          </a>'''

def card(p):
    slug,title,date,cat,excerpt,img,fb = p
    return f'''          <a class="post-card" href="blog/{slug}.html">
            <div class="img"><span class="chip alt">{e(cat)}</span><img src="{img}" alt="{e(title)}" loading="lazy" onerror="this.onerror=null;this.src='{fb}'"></div>
            <div class="body"><div class="post-date">{e(date)}</div><h3>{e(title)}</h3><p>{e(excerpt)}</p><div class="read-more">Leer artículo <span>→</span></div></div>
          </a>'''

f = posts[0]
side = ''.join(mini(p) for p in posts[1:4])
grid = ''.join(card(p) for p in posts[4:])

html_out = f'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Blog y noticias | Acuarela Cajasan</title>
  <meta name="description" content="Noticias, eventos y artículos de Acuarela Cajasan: novedades, actividades, planes y experiencias en la Mesa de los Santos.">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="site-header inner">
    <div class="container nav">
      <a class="brand" href="index.html"><img class="brand-logo" src="assets/original/LOGO-ACUARELA-300x132-1-a55d3cf2.webp" alt="Acuarela Cajasan"></a>
      <nav class="navlinks" aria-label="Principal">
        <a href="index.html">Inicio</a>
        <div class="nav-item has-sub">
          <a href="hotel.html">Hospedaje</a>
          <div class="sub-menu">
            <a href="hotel.html">Hotel</a>
            <a href="suites.html">Suites</a>
            <a href="camping.html">Camping</a>
          </div>
        </div>
        <a href="planes.html">Planes</a>
        <a href="sede.html">Experiencias</a>
        <a href="empresas.html">Empresas</a>
        <a class="active" href="blog.html">Blog</a>
        <a href="contacto.html">Contacto</a>
        <a class="btn btn-primary nav-cta" href="https://reservasenlinea.cajasan.com/reservas/home">Reservar ahora</a>
      </nav>
    </div>
  </header>
  <main>
    <section class="page-hero">
      <div class="hero-bg"><picture><source media="(max-width:720px)" srcset="assets/mobile/club-acuarela-8432ce06.webp"><source media="(max-width:1100px)" srcset="assets/tablet/club-acuarela-8432ce06.webp"><img src="assets/pc/club-acuarela-8432ce06.webp" alt="Blog y noticias de Acuarela Cajasan" onerror="this.onerror=null;this.src='assets/original/club-acuarela-8432ce06.jpg'"></picture></div>
      <div class="container"><div class="breadcrumbs"><a href="index.html">Inicio</a> / Blog</div><span class="eyebrow">Noticias · Eventos · Experiencias</span><h1 style="margin-top:.7rem">Historias y <span>novedades</span> de Acuarela</h1><p class="lead">Explora artículos, eventos y recomendaciones para descubrir todo lo que puedes vivir en la Mesa de los Santos.</p></div>
    </section>

    <section class="reveal-up" style="padding-top:3.5rem">
      <div class="container">
        <div class="blog-hero-grid">
          <a class="post-feature" href="blog/{f[0]}.html">
            <div class="bg"><img src="{f[5].replace('assets/tablet','assets/pc')}" alt="{e(f[1])}" onerror="this.onerror=null;this.src='{f[6]}'"></div>
            <div class="content">
              <div class="post-meta-row"><span class="chip alt">Destacado</span><span class="chip">{e(f[3])}</span><span class="chip">{e(f[2])}</span></div>
              <h3>{e(f[1])}</h3>
              <p>{e(f[4])}</p>
              <div class="read-more" style="color:#fff">Leer artículo <span>→</span></div>
            </div>
          </a>
          <div class="post-side-stack">
{side}
          </div>
        </div>
      </div>
    </section>

    <section class="reveal-up band">
      <div class="container">
        <div class="section-head"><div><div class="kicker">Todas las publicaciones</div><h2>Más noticias y experiencias</h2></div><p>Contenido migrado y organizado para que leas cada artículo completo sin salir de la propuesta.</p></div>
        <div class="blog-grid">
{grid}
        </div>
      </div>
    </section>

    <section class="cta-full reveal-up">
      <div class="cta-full-bg"><picture><source media="(max-width:720px)" srcset="assets/mobile/club-acuarela-8432ce06.webp"><source media="(max-width:1100px)" srcset="assets/tablet/club-acuarela-8432ce06.webp"><img src="assets/pc/club-acuarela-8432ce06.webp" alt="Acuarela Cajasan" loading="lazy"></picture></div>
      <div class="cta-full-overlay"></div>
      <div class="container cta-full-inner reveal-scale"><div class="cta-full-content"><div class="kicker">Vive Acuarela</div><h2>De la lectura a la experiencia</h2><p>Explora planes, hospedaje y actividades para planear tu próxima visita a la Mesa de los Santos.</p><div class="hero-actions" style="justify-content:center"><a class="btn btn-primary" href="https://reservasenlinea.cajasan.com/reservas/home">Reservar ahora</a><a class="btn btn-secondary" href="planes.html">Ver planes</a></div></div></div>
    </section>
  </main>
  <footer><div class="container footer-grid"><div><div class="brand" style="margin-bottom:.8rem"><img class="brand-logo footer-logo" src="assets/original/LOGO-ACUARELA-300x132-1-a55d3cf2.webp" alt="Acuarela Cajasan"></div><p class="small">Noticias y experiencias en la Mesa de los Santos, Santander.</p></div><div><h4>Explora</h4><ul><li><a href="index.html">Inicio</a></li><li><a href="hotel.html">Hospedaje</a></li><li><a href="planes.html">Planes</a></li><li><a href="sede.html">Experiencias</a></li><li><a href="empresas.html">Empresas</a></li><li><a href="blog.html">Blog</a></li></ul></div><div><h4>Contacto</h4><ul><li><a href="contacto.html">Contacto y reservas</a></li><li><a href="tel:+573160237777">316 023 77 77</a></li></ul></div><div><h4>Síguenos</h4><ul><li><a href="https://www.instagram.com/acuarelacajasan/" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/AcuarelaCajasan/" target="_blank" rel="noopener">Facebook</a></li></ul></div></div></footer>
  <a class="wa-float" href="https://wa.me/573160237777?text=Hola%2C%20quiero%20informaci%C3%B3n%20sobre%20Acuarela%20Cajasan" aria-label="WhatsApp" title="Escríbenos por WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path fill="currentColor" d="M19.11 17.24c-.27-.14-1.6-.79-1.84-.88-.25-.09-.43-.14-.61.14-.18.27-.7.88-.86 1.06-.16.18-.32.2-.59.07-.27-.14-1.15-.42-2.19-1.35-.81-.72-1.36-1.61-1.52-1.88-.16-.27-.02-.42.12-.55.12-.12.27-.32.41-.48.14-.16.18-.27.27-.45.09-.18.05-.34-.02-.48-.07-.14-.61-1.48-.84-2.03-.22-.53-.45-.46-.61-.47l-.52-.01c-.18 0-.48.07-.73.34-.25.27-.95.93-.95 2.27s.98 2.63 1.11 2.81c.14.18 1.93 2.95 4.68 4.13.65.28 1.16.45 1.56.58.66.21 1.26.18 1.74.11.53-.08 1.6-.66 1.83-1.29.23-.63.23-1.18.16-1.29-.07-.11-.25-.18-.52-.32zM16.03 5.33c-5.88 0-10.66 4.77-10.66 10.64 0 1.88.49 3.71 1.43 5.33l-1.52 5.56 5.69-1.49a10.6 10.6 0 0 0 5.06 1.29h.01c5.88 0 10.66-4.78 10.66-10.65 0-2.84-1.11-5.52-3.12-7.53a10.58 10.58 0 0 0-7.55-3.15zm0 19.54h-.01a8.83 8.83 0 0 1-4.5-1.23l-.32-.19-3.38.89.9-3.29-.21-.34a8.84 8.84 0 0 1-1.36-4.74c0-4.88 3.98-8.86 8.89-8.86 2.37 0 4.6.93 6.28 2.61a8.81 8.81 0 0 1 2.6 6.27c0 4.89-3.99 8.88-8.89 8.88z"/></svg></a>
  <script src="app.js"></script>
</body></html>
'''
(BASE/'blog.html').write_text(html_out, encoding='utf-8')
print('blog.html written')
