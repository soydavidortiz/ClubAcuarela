# Control de cambios — Propuesta web Acuarela Cajasan

Ruta del proyecto: `C:\wamp64\www\acuarela`
Orden: **el cambio más reciente va primero**, el más antiguo al final.
Las capturas generadas durante la revisión están en `capturas/<fecha>/`.

---

## 2026-12-04

- **Sidebar de artículos modernizada** (`styles-v2.css`, CSS `?v=11`): se quitaron las cajas beige de los enlaces. Ahora “Más artículos” y “Explora Acuarela” usan etiquetas en mayúsculas con línea dorada, listas limpias separadas por líneas finas y flechas doradas con hover. Verificado: enlaces con fondo transparente y separadores `var(--sand-300)`.
- **Rediseño visual de las páginas de artículo** (`styles-v2.css`, CSS `?v=10`): hero sin caja glass (título blanco sobre foto con degradado fuerte), breadcrumb y chips legibles, tarjeta de artículo blanca con tipografía editorial, títulos con separador, caja destacada con acento dorado, cita grande serif, figuras con sombra y sidebar renovada (tarjeta de CTA en azul con botón dorado). Añadida una figura con vista aérea en el artículo “Acuarela se pinta de azul”. Verificado: hero alineado al contenedor (19 px) y figura cargando.
- **Tarjetas del blog con cuerpo blanco** (`styles-v2.css`, CSS `?v=9`): debajo de cada foto el fondo ahora es blanco, con título y texto en negro, fecha oscura y “Leer artículo” en amarillo. Verificado: cuerpo `rgb(255,255,255)`, texto `rgb(38,38,38)` y enlace `rgb(244,176,42)`.
- **Imágenes faltantes del blog corregidas** (`scripts/reemplazar_imagenes_blog.py`, 16 HTML): 13 fotos referenciadas no existían en `assets/`; se reemplazaron por imágenes disponibles del proyecto (eventos, naturaleza, piscina, hospedaje, empresarial). Verificado: imágenes de la portada cargando.
- **Portada del blog en `/blog/`** (`blog/index.html`, `scripts/crear_portada_blog.py`): se creó la portada que faltaba dentro de la carpeta `blog/`, generada desde `blog.html` con rutas ajustadas (`../assets`, artículos relativos). Ahora `http://localhost/acuarela/blog/` (y `/blog`) muestra el listado con los 26 artículos en lugar del índice de directorio de Apache. Verificado: 22 tarjetas en el listado, imágenes cargadas y enlaces a artículos funcionando.
- **Sin frase amarilla en el CTA final** (`scripts/quitar_kicker_cta.py`, 34 HTML): se eliminó el kicker dorado que aparecía antes del título en las secciones CTA de todas las páginas. Verificado: `hasKicker: false` en Inicio, Empresas y artículos del blog.
- **CTA final completamente centrado** (`styles-v2.css`, CSS `?v=6`): kicker, título, frase y botones quedaron alineados al centro en todas las páginas (antes algunas secciones los tenían a la izquierda). Verificado en Inicio, Planes, Sede, Contacto y Empresas: los centros del bloque, título y párrafo coinciden.
- **CTA final unificado en todo el sitio** (`scripts/cta_dos_lineas.py`, 34 HTML, CSS `?v=5`): en todas las páginas el título grande quedó en **2 líneas exactas** (se simplificaron textos donde hacía falta) y la frase inferior en **1 línea centrada**. En móvil (`≤900 px`) ambos permiten envolver. Verificado en Empresas, Inicio, Planes y un artículo del blog: 2 líneas de título y 1 de párrafo.
- **Iconos de “Explora las estancias” sin cuadro y más grandes** (`empresas.html`, CSS `?v=4`): se cambió `.about-num` por `.about-icon`, eliminando el recuadro azul y dejando solo el SVG en azul de marca, ampliado a 38 px. Verificado: 0 `.about-num`, fondo transparente e icono de 38 px.
- **Listas de Empresas con el mismo ancho que el texto superior** (`styles-v2.css`, CSS `?v=3`): se añadió padding lateral de 24 px a `.feature-image-card .list-check`, de modo que las viñetas no llegan al borde y su ancho coincide con el párrafo. Verificado: párrafo y lista comparten los mismos márgenes (20→419 px).
- **Cuerpo de tarjetas de Empresas en blanco** (`styles-v2.css`, 35 HTML): se aseguró la variante clara de las tarjetas (fondo blanco, título oscuro, etiqueta azul y descripción `#151515`) y se subió el versionado a `styles-v2.css?v=2` para forzar la recarga del CSS en caché. Verificado: las 3 tarjetas con fondo `rgb(255,255,255)` y texto `rgb(21,21,21)`.
- **Tarjetas de Empresas con imagen y texto corregido** (`empresas.html`, `styles-v2.css`): se reemplazaron los 3 iconos SVG por fotos del proyecto a todo el ancho (eventos, crecimiento corporativo y alojamiento). Las tarjetas quedan blancas y coherentes, con etiqueta en azul (`strong`) y descripción en negro (`#151515`). Verificado: 3 tarjetas, 0 iconos, imagen = ancho de tarjeta.
- **URLs limpias en la navegación** (`.htaccess`, 35 archivos HTML): se quitó la extensión `.html` de los 893 enlaces internos (`sede.html` → `sede`, `blog/articulo.html` → `blog/articulo`). El `.htaccess` reescribe esas rutas a sus archivos `.html`. Verificado: `/sede` y `/blog/nuevas-atracciones-en-acuarela-cajasan` cargan con su título correcto.
- **Tarjetas de “En la sede” oscuras** (`styles-v2.css`): se cambiaron las tarjetas blancas por paneles translúcidos sobre el fondo oscuro, con título blanco y texto claro, igual que las tarjetas de “Cómo llegar”.
- **Chips de ruta sin cortes** (`styles-v2.css`): se eliminó `white-space: nowrap` del título y del chip; el contenedor permite envolver y el chip tiene `max-width:100%` + `overflow-wrap:anywhere`, de modo que el texto completo (“30–40 min desde Bucaramanga”, “Opciones según horario”) se vea aunque la tarjeta sea estrecha. Verificado: sin desbordamiento en tarjetas ni en chips.
- **“Cómo llegar” ajustada para móvil** (`styles-v2.css`): se permite que el título y el chip de cada tarjeta se envuelvan (`flex-wrap: wrap`, sin `white-space: nowrap`), se reduce el tamaño del título de la sección y de la tipografía de listas, y el reel se limita al 100 % del ancho. Verificado: sin desbordamiento horizontal en las tarjetas.
- **Tarjetas de ruta en 2 columnas en PC** (`sede.html`, `styles-v2.css`): se agruparon en `.route-cards-grid` con `grid-template-columns: repeat(2, minmax(0,1fr))` y se apilan en una sola columna en pantallas ≤1100 px (móvil/tablet). Verificado: en escritorio ambas comparten fila; en estrecho se apilan.
- **“Cómo llegar” refinada y sin botón azul** (`sede.html`, `styles-v2.css`): se eliminó el botón “Abrir en Google Maps”/“Pedir orientación”; las dos tarjetas de ruta pasaron de blancas a paneles translúcidos sobre el fondo oscuro, con títulos y texto en blanco, chips claros y viñetas doradas. El reel se amplió a 420 px de ancho. Verificado: 0 botones en la sección.
- **Reel en la sección “Cómo llegar” de `sede.html`** (`sede.html`, `styles-v2.css`, `assets/video/`): se quitó la imagen aérea con logo y se colocó el video `Que-te-hace-feliz-en-acuarela-cajasan.MOV`. Analizado (HEVC 1080×1920, 30 fps, 27,5 s, 23,5 MB) y optimizado a `que-te-hace-feliz-reel-720.mp4` (H.264, 720×1280, 5,87 MB, sin audio, `faststart`) con poster WebP. Se reproduce en autoplay silenciado, en bucle y vertical tipo reel. Verificado: video cargado y reproduciéndose, sin imagen anterior.
- **Título y etiqueta en una sola línea** (`styles-v2.css`): en las tarjetas de “Cómo llegar”, el título y su chip (“30–40 min…”, “Opciones según horario”) ahora comparten la misma línea (`display:flex`, `white-space:nowrap`). Verificado: ambas cabeceras de 27 px de alto, sin salto.
- **Sección “Cómo llegar” de `sede.html` unificada** (`sede.html`, `styles-v2.css`): el texto de ubicación ahora es blanco con “Ubicación:” en dorado (antes casi invisible sobre el fondo oscuro); se quitó la franja azul superior y los iconos de las dos tarjetas, y ambas listas usan el mismo estilo de puntos (se sustituyó el `<ol>` numerado por `<ul class="route-points">`). Verificado: 0 iconos, 0 franjas, 2 listas iguales.
- **Notas sin cuadro amarillo en todo el sitio** (`styles-v2.css`): se eliminó el fondo/beige y borde amarillo de `.note`. Ahora son texto con una línea editorial superior, en `sede.html`, `camping.html` y `suites.html` (las 3 instancias existentes). Verificado: fondo transparente y borde superior `var(--sand-300)`.
- **Tarjetas de “En la sede” con imagen** (`sede.html`, `styles-v2.css`): se eliminaron los iconos SVG y cada tarjeta muestra una foto del proyecto a todo el ancho (piscina, kayak/lago, tenis y bienestar), servida en WebP responsive (móvil/tablet/PC) con `<picture>`. Verificado: 4 tarjetas, 0 iconos, imagen = ancho de tarjeta.
- **Repositorio público creado en GitHub**: `https://github.com/soydavidortiz/ClubAcuarela` (rama `main`, commit inicial `71da57e`, 1.194 archivos) con README nuevo (badges, imagen hero, páginas, sistema visual, estructura y créditos).
- **CTA final de `hotel.html`: se quitó “Reserva” y se centró la frase** (`hotel.html`, `styles-v2.css`): eliminado el kicker “Reserva” y aplicado `text-align:center` al párrafo, alineado con el título y los botones.
- **CTA final de `hotel.html` ajustado** (`hotel.html`, `styles-v2.css`): el título ahora va en 2 líneas exactas —“Vive la estadía de tus sueños” / “en Acuarela Cajasan”— y la frase baja queda en una sola línea (“Elige tu alojamiento, revisa temporada y asegura tu cupo en línea o por WhatsApp.”). Verificado: 2 líneas de título, 1 de párrafo.
- **Galería de `hotel.html` reordenada** (`hotel.html`): se movió la foto aérea al hueco superior derecho y la última imagen subió a la segunda fila. La cuadrícula de 4 columnas pasó de 3 filas (con un hueco arriba a la derecha y una sola foto al final) a **2 filas completas**, sin espacios vacíos. Verificado por medición del grid.
- **Botón secundario del hero de `hotel.html` en blanco** (`styles-v2.css`): “Reservar ahora” era transparente con texto oscuro y no se veía sobre la foto oscura. Ahora es blanco con texto azul oscuro (`#0a2036`), junto al primario azul `#004aad`. Regla aplicada a `.page-hero .btn-secondary` (beneficia a todas las cabeceras internas). Verificado en navegador.
- **Título de “Habitación triple” en blanco** (`styles-v2.css`): se cambió su acento de dorado `#f4b02a` a `#ffffff` para que no se confunda con las categorías en dorado. Verificado: título blanco vs. categorías `rgb(244,176,42)`.
- **Sin verde en las tablas** (`styles-v2.css`): se eliminaron los acentos turquesa (`#4fd1c5`) y verde (`#8bd49c`). Paleta final de las 6 tablas: azul claro `#8fd3ff`, azul `#7db1ff`, blanco `#ffffff`, coral `#ff9470`, lila `#b9a6f5`, rosa `#f6a6c2`. Verificado en navegador.
- **Iconos “Acerca del hotel” centrados y más grandes** (`hotel.html`, `styles-v2.css`): los iconos SVG se centran verticalmente respecto a todo el bloque de texto de cada tarjeta (`align-items: center`) y se amplían a 48 px de contenedor / 38 px de SVG. Verificado: desplazamiento de centro = 0 px.
- **Diferenciación visual de las tablas de tarifas** (`styles-v2.css`, `hotel.html`): cada tabla tiene panel tenue translúcido, borde superior de acento y título del mismo color. Paleta: sencilla azul claro, doble turquesa, triple dorado, cuádruple coral, cupo adicional lila, camping y mascotas verde.
- **Espaciado de botones al final de las tarjetas** (`styles-v2.css`): `.card.card-body > .btn { margin-top: var(--s5) }` (24 px), para que no queden pegados al texto o listado anterior.
- **Etiquetas “Categoría A/B/C/D” en todas las tablas** (`planes.html`, `hotel.html`, `camping.html`): se eliminaron las abreviaturas `Cat A`, `A`, `B`, `C`, `D`.
- **Mismo estilo de tabla en todo el sitio raíz** (`styles-v2.css`): estilo de tabla oscura aplicado a `planes.html`, `hotel.html` y `camping.html`; se retiraron los parches blancos que envolvían las tablas de hotel y camping y se ajustó el ancho para evitar scroll horizontal en rejillas de 2 columnas.
- **Rediseño de la sección de tarifas de `planes.html`** (`planes.html`, `styles-v2.css`): se eliminó el “parche blanco” y los cuadros beige inferiores; la tabla ahora se asienta sobre el fondo azul oscuro con cabecera translúcida, líneas finas, categorías doradas y una franja de información con etiquetas (“Horario y operación”, “Temporadas”) sin cajas.
- **Ruta de trabajo actualizada** a `C:\wamp64\www\acuarela` (sesión movida a esa carpeta).
- **Logo del encabezado corregido en 35 páginas raíz**: la ruta `assets/original/LOGO-ACUARELA...webp` no existía; se cambió a `assets/pc/LOGO-ACUARELA...webp`.

## 2026-11-24

- **Crédito del footer actualizado** en `propuesta/` y `propuesta2/` (86 archivos entre HTML, TXT y scripts): de “Diseñado por IngeWeb – www.ingeweb.co” a **“Diseño por Dpto Comunicaciones Cajasan - www.cajasan.com”**, con enlace a `https://www.cajasan.com/`. Verificado en navegador en ambos proyectos.

## 2026-11-23

- **Logos de universidades normalizados** en `edufest/frontend` (proyecto donde está el bloque “Stands de universidades” de la captura): 12 logos convertidos a **PNG transparente** de 320×140 px y variantes **WebP por pantalla** (móvil 180×79, tablet 240×105, PC 320×140), servidas con `<picture>` y fallback a PNG/sigla. Actualizados `data.js`, `home-2026.js`, `universidades-2026.js`, `homologacion-2026.js` y CSS. Script generador: `scripts/generar-logos-responsivos.ps1`.

## 2026-11-20

- **Slider de video en `propuesta/index.html`**: primera diapositiva con YouTube `cO-kauPU5OY`, intento de autoplay, volumen 30% y controles. Se corrigió que no tomaba clic (capas/overlay encima del iframe) y se ajustó el apilamiento; el slider **no avanza automáticamente mientras el video está activo**, se pausa al salir y avanza al terminar. Se agregó versionado de caché (`styles.css?v=video2`, `app.js?v=video2`).
- **Texto del slider**: centrado, en negrita (Poppins 700) y forzado a 2 líneas con campo horizontal ampliado.
- **Menú con barra blanca en el home** (como páginas internas) para que se lea sobre el slider.
- **Footer replicado del sitio actual** en todas las páginas de la propuesta (redes, políticas, contacto, enlaces de interés y crédito).
- **Blog migrado**: 26 artículos publicados como páginas internas en `propuesta/blog/`, listado `blog.html` rediseñado estilo revista y sección de noticias del home con enlaces internos. Sin enlaces de lectura al sitio actual.
- **Página “Acuarela para Empresas”** (`empresas.html`) creada y enlazada desde el menú y el home.
- **Navegación “Blog”** agregada en todas las páginas de la propuesta.
- **Panel “Acuarela en cifras”** rediseñado como panel claro superpuesto al slider.

## Anteriores (iteraciones iniciales de la propuesta)

- Diseño luminoso blanco/azul de marca (`#004aad`, `#009eff`), tipografías Poppins/Questrial y logo actual.
- Páginas internas: `index.html`, `hotel.html`, `suites.html`, `camping.html`, `planes.html`, `sede.html`, `empresas.html`, `contacto.html`, `blog.html`.
- Submenú de hospedaje (Hotel / Suites / Camping, sin “Habitaciones”).
- Optimización de medios: originales + variantes WebP para PC, tablet y móvil usadas con `<picture>`.
- Diagnóstico UX/UI y documento `dashboard-diagnostico-acuarela.html`.
- Solicitudes visuales pendientes de confirmación del usuario en su momento: botón puntual del slider/sección, transición entre slider y sección siguiente, y formato de publicaciones de Instagram.
