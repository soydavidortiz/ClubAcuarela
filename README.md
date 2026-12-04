<div align="center">

# ClubAcuarela

### La experiencia digital de **Acuarela Cajasan** en la Mesa de los Santos

![Acuarela Cajasan](assets/pc/club-acuarela-8432ce06.webp)

[![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)](https://developer.mozilla.org/es/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)](https://developer.mozilla.org/es/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)](https://developer.mozilla.org/es/docs/Web/JavaScript)
[![Responsive](https://img.shields.io/badge/responsive-m%C3%B3vil%20%7C%20tablet%20%7C%20PC-0f2f4f)](#-medios-y-rendimiento)

</div>

---

## 🌊 Qué es esto

Propuesta web para **Club Acuarela Cajasan**, construida a partir de un diagnóstico UX/UI y de un benchmark del sitio actual. El objetivo: una experiencia **clara, luminosa y convertible**, con contenido propio, navegación 100 % interna y enlaces externos limitados a **reservas** y **redes sociales**.

> Todo se sirve de forma local: no depende del sitio actual para funcionar.

## ✨ Highlights

- **Diseño editorial luminoso** en blanco y azules de marca (`#004aad` / `#009eff`), con acentos dorados.
- **Slider principal** con video de YouTube, texto centrado a dos líneas y barra blanca de navegación.
- **Navegación con submenú** de hospedaje (Hotel · Suites · Camping).
- **Blog migrado**: 26 artículos publicados como páginas internas, con listado estilo revista.
- **Tarifas legibles**: tablas con estilo diferenciado, categorías explicitadas y estados por temporada.
- **Componentes**: iconos SVG, tarjetas, CTA full-width, footer corporativo, WhatsApp flotante.
- **Animaciones suaves** al hacer scroll e interacciones sin frameworks.

## 📄 Páginas

| Página | Descripción |
| --- | --- |
| `index.html` | Inicio: slider, cifras, experiencias, momentos, empresas, noticias y CTA. |
| `hotel.html` | Hospedaje, tarifas por acomodación, galería y cómo llegar. |
| `suites.html` | Suites y disponibilidad. |
| `camping.html` | Camping, tarifas y servicios. |
| `planes.html` | Pasadía, plan todo incluido y tabla de tarifas. |
| `sede.html` | Experiencias, lago, talleres y ubicación. |
| `empresas.html` | Recreación y bienestar corporativo. |
| `blog.html` | Listado de noticias y artículos migrados. |
| `blog/*.html` | 26 artículos completos, servidos dentro del proyecto. |
| `contacto.html` | Contacto, reservas y canales de atención. |

## 🎨 Sistema visual

| Token | Valor | Uso |
| --- | --- | --- |
| Azul de marca | `#004aad` | Botones primarios, enlaces, acentos |
| Azul claro | `#009eff` | Secundarios y gradientes |
| Dorado | `#f4b02a` | Énfasis, categorías y etiquetas |
| Azul profundo | `#0a2036` | Secciones oscuras y tarifas |

**Tipografías:** `Fraunces` / `Playfair Display` para titulares, `Poppins` para cuerpo e interfaz.

## 🧱 Estructura

```text
.
├── index.html, hotel.html, planes.html, sede.html, …  # Páginas
├── blog/                    # Artículos migrados (HTML)
├── styles.css               # Sistema visual base
├── styles-v2.css            # Capa visual "Orilla" (tokens, tipografía, componentes)
├── app.js                   # Slider, reveals, contadores, carrusel y tabs
├── assets/
│   ├── original/            # Imágenes originales
│   ├── pc/ · tablet/ · mobile/   # Variantes WebP responsive
│   └── manifest.json        # Trazabilidad de recursos optimizados
├── content/                 # Texto extraído y consolidado por página
├── scripts/                 # Extracción, optimización y utilidades
└── CONTRO_CAMBIOS/
    ├── cambios.md           # Registro cronológico de cambios (reciente primero)
    └── capturas/<fecha>/    # Capturas de revisión por fecha
```

## ▶️ Ver en local

Se recomienda servir con Apache (WAMP) para mantener las rutas relativas:

1. Copiar/cargar el repositorio en `C:\wamp64\www\acuarela`.
2. Iniciar WAMP.
3. Abrir <http://localhost/acuarela/> (URLs limpias: `/sede`, `/hotel`, `/blog/...` mediante `.htaccess`).
4. Recargar con **Ctrl+F5** si ves estilos en caché.

## 📦 Medios y rendimiento

- Imágenes optimizadas a **WebP** en tres cortes: PC (1600 px), tablet (1024 px) y móvil (640 px).
- Servidas con `<picture>` + `srcset` y *fallback* al original.
- Inventario y estado por recurso en `assets/manifest.json`.

## 📝 Control de cambios

El histórico de ajustes visuales y funcionales está en [`CONTRO_CAMBIOS/cambios.md`](CONTRO_CAMBIOS/cambios.md), ordenado del más reciente al más antiguo, con capturas agrupadas por fecha en `CONTRO_CAMBIOS/capturas/`.

## 🙌 Créditos

**Diseño Javier David Valbuena Ortiz — Para Cajasan:  [www.cajasan.com](https://www.cajasan.com/)**

Contenido y recursos de referencia: [clubacuarela.com](https://clubacuarela.com/) · [Cajasan](https://cajasan.com/).
