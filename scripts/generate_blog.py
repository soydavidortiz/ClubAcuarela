import os, html, pathlib

BASE = pathlib.Path(r"c:\wamp64\www\acuarela\propuesta")
BLOG_DIR = BASE / "blog"
BLOG_DIR.mkdir(parents=True, exist_ok=True)

def esc(s):
    return html.escape(s, quote=True)

def nav(active="blog", root=False):
    p = "" if root else "../"
    def a(href, label, key):
        cls = ' class="active"' if key==active else ''
        return f'<a{cls} href="{p}{href}">{label}</a>'
    return f'''  <header class="site-header inner">
    <div class="container nav">
      <a class="brand" href="{p}index.html"><img class="brand-logo" src="{p}assets/original/LOGO-ACUARELA-300x132-1-a55d3cf2.webp" alt="Acuarela Cajasan"></a>
      <nav class="navlinks" aria-label="Principal">
        {a('index.html','Inicio','home')}
        <div class="nav-item has-sub">
          <a href="{p}hotel.html">Hospedaje</a>
          <div class="sub-menu">
            <a href="{p}hotel.html">Hotel</a>
            <a href="{p}suites.html">Suites</a>
            <a href="{p}camping.html">Camping</a>
          </div>
        </div>
        {a('planes.html','Planes','planes')}
        {a('sede.html','Experiencias','sede')}
        {a('empresas.html','Empresas','empresas')}
        {a('blog.html','Blog','blog')}
        {a('contacto.html','Contacto','contacto')}
        <a class="btn btn-primary nav-cta" href="https://reservasenlinea.cajasan.com/reservas/home">Reservar ahora</a>
      </nav>
    </div>
  </header>'''

def footer(root=False):
    p = "" if root else "../"
    return f'''  <footer><div class="container footer-grid"><div><div class="brand" style="margin-bottom:.8rem"><img class="brand-logo footer-logo" src="{p}assets/original/LOGO-ACUARELA-300x132-1-a55d3cf2.webp" alt="Acuarela Cajasan"></div><p class="small">Noticias, experiencias y naturaleza en la Mesa de los Santos, Santander.</p></div><div><h4>Explora</h4><ul><li><a href="{p}index.html">Inicio</a></li><li><a href="{p}hotel.html">Hospedaje</a></li><li><a href="{p}planes.html">Planes</a></li><li><a href="{p}sede.html">Experiencias</a></li><li><a href="{p}empresas.html">Empresas</a></li><li><a href="{p}blog.html">Blog</a></li></ul></div><div><h4>Contacto</h4><ul><li><a href="{p}contacto.html">Contacto y reservas</a></li><li><a href="tel:+573160237777">316 023 77 77</a></li></ul></div><div><h4>Síguenos</h4><ul><li><a href="https://www.instagram.com/acuarelacajasan/" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/AcuarelaCajasan/" target="_blank" rel="noopener">Facebook</a></li></ul></div></div></footer>
  <a class="wa-float" href="https://wa.me/573160237777?text=Hola%2C%20quiero%20informaci%C3%B3n%20sobre%20Acuarela%20Cajasan" aria-label="WhatsApp" title="Escríbenos por WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path fill="currentColor" d="M19.11 17.24c-.27-.14-1.6-.79-1.84-.88-.25-.09-.43-.14-.61.14-.18.27-.7.88-.86 1.06-.16.18-.32.2-.59.07-.27-.14-1.15-.42-2.19-1.35-.81-.72-1.36-1.61-1.52-1.88-.16-.27-.02-.42.12-.55.12-.12.27-.32.41-.48.14-.16.18-.27.27-.45.09-.18.05-.34-.02-.48-.07-.14-.61-1.48-.84-2.03-.22-.53-.45-.46-.61-.47l-.52-.01c-.18 0-.48.07-.73.34-.25.27-.95.93-.95 2.27s.98 2.63 1.11 2.81c.14.18 1.93 2.95 4.68 4.13.65.28 1.16.45 1.56.58.66.21 1.26.18 1.74.11.53-.08 1.6-.66 1.83-1.29.23-.63.23-1.18.16-1.29-.07-.11-.25-.18-.52-.32zM16.03 5.33c-5.88 0-10.66 4.77-10.66 10.64 0 1.88.49 3.71 1.43 5.33l-1.52 5.56 5.69-1.49a10.6 10.6 0 0 0 5.06 1.29h.01c5.88 0 10.66-4.78 10.66-10.65 0-2.84-1.11-5.52-3.12-7.53a10.58 10.58 0 0 0-7.55-3.15zm0 19.54h-.01a8.83 8.83 0 0 1-4.5-1.23l-.32-.19-3.38.89.9-3.29-.21-.34a8.84 8.84 0 0 1-1.36-4.74c0-4.88 3.98-8.86 8.89-8.86 2.37 0 4.6.93 6.28 2.61a8.81 8.81 0 0 1 2.6 6.27c0 4.89-3.99 8.88-8.89 8.88z"/></svg></a>
  <script src="{p}app.js"></script>'''

posts = [
{
"slug":"nuevas-atracciones-en-acuarela-cajasan",
"title":"Nuevas atracciones en Acuarela Cajasan",
"date":"Ene 19, 2026",
"cat":"Noticias",
"excerpt":"Bienestar integral y nuevas experiencias orientadas a brindar más opciones de disfrute para afiliados y visitantes.",
"hero":"../assets/pc/club-acuarela-8432ce06.webp",
"hero_fallback":"../assets/original/club-acuarela-8432ce06.jpg",
"body":"""
<p class="article-lead-dropcap">Acuarela Cajasan se transforma para entregar diversas experiencias orientadas a brindar bienestar integral a cada santandereano. Nuestro propósito siempre ha sido poner a disposición de los afiliados, sus trabajadores y sus familias espacios que, además de proporcionar recreación, fortalezcan los lazos afectivos y promuevan la salud a través de la inmersión con la naturaleza.</p>
<p>Con esta visión en mente, hemos renovado nuestra oferta turística integrando actividades que satisfacen el deseo de aventura, diversión y la necesidad de tener un descanso de la vida diaria.</p>
<h2>Experiencias acuáticas para la tranquilidad y la aventura</h2>
<p>Para quienes buscan un momento de tranquilidad, el paseo en canoa ofrece una experiencia contemplativa que permite recorrer nuestro lago en absoluta armonía con el entorno.</p>
<div class="article-highlight"><h3>Para cada ritmo, una experiencia</h3><ul><li><strong>Wakeboard:</strong> una propuesta emocionante sobre la tabla para quienes desean desafiar sus límites y sentir la adrenalina.</li><li><strong>Aquapark infantil:</strong> un espacio seguro y lleno de emoción donde el agua y el juego se fusionan para los más pequeños.</li><li><strong>Inflables acuáticos:</strong> diversión en el lago para retar y disfrutar del paisaje.</li><li><strong>Spa:</strong> un instante para renovar las energías.</li></ul></div>
<h2>Deporte, naturaleza y salud en un entorno natural</h2>
<p>Nuestra apuesta por el entorno natural se fortalece también con la pesca deportiva, respetando nuestros recursos hídricos, y con la práctica de natación en aguas abiertas, una disciplina que eleva el entrenamiento a un nivel superior y fomenta la salud en un escenario incomparable.</p>
<h2>Pasaporte Acuarela: comodidad y diversión en un solo plan</h2>
<p>Entendiendo que la comodidad es primordial para el disfrute, hemos creado el <strong>Pasaporte Acuarela</strong>, una solución integral que facilita el acceso a múltiples actividades como el aquapark, la canoa y el wakeboard, permitiendo que las familias vivan un día completo de diversión.</p>
<div class="article-quote">En Cajasan, nuestra meta sigue siendo clara: transformar cada visita en una experiencia de vida que inspire y llene de orgullo a todo Santander. Bienvenidos a la nueva cara de la recreación en Acuarela Cajasan.</div>
""",
},
{
"slug":"paseo-en-kayak-en-el-parque-acuatico-de-acuarela",
"title":"Paseo en Kayak en el parque acuático de Acuarela",
"date":"Ene 19, 2026",
"cat":"Noticias",
"excerpt":"Un plan familiar y recreativo cerca de Bucaramanga para disfrutar el lago y la naturaleza en pareja, solo o en familia.",
"hero":"../assets/pc/paseo-kayak-cerca-bucaramanga-acuarela-cajasan-2-b00e4455.webp",
"hero_fallback":"../assets/original/paseo-kayak-cerca-bucaramanga-acuarela-cajasan-2-b00e4455.jpg",
"body":"""
<p class="article-lead-dropcap">A solo 1 hora de Bucaramanga, encuentras el espectacular lago de Acuarela Cajasan, un espacio natural donde puedes disfrutar de un excelente plan de pasadía practicando kayak en pareja, solo o en familia.</p>
<h2>Paseo en kayak en Acuarela Cajasan</h2>
<p>Practicar kayak <strong>no requiere experiencia previa ni una preparación especial</strong>. Es una actividad accesible que permite disfrutar del agua, encontrar calma, contemplar el paisaje con tranquilidad y respirar aire puro en un entorno natural.</p>
<p>El lago del parque Acuarela brinda el escenario ideal para vivir esta experiencia de forma tranquila y segura, gracias a sus aguas calmadas y a la organización del espacio. Consulta las <a href="../sede.html">actividades y experiencias de la sede</a> disponibles para los visitantes.</p>
<h2>Un entorno natural para desconectarse</h2>
<p>Dentro del parque, basta con pararse frente al lago para hacer una pausa al ritmo acelerado de la vida cotidiana. <strong>El lago es amplio, limpio y rodeado de vegetación</strong>, lo que facilita desconectarse desde el primer momento en que se llega a sus orillas.</p>
<p>Gracias a su ubicación estratégica dentro del parque, es fácil combinar el <a href="../sede.html">descanso y la recreación</a> en un mismo recorrido. Senderos, piscina, restaurante, zonas de juegos y <a href="../hotel.html">hotel</a> se integran de forma armónica en el entorno.</p>
<h2>Modalidades y recomendaciones para el kayak</h2>
<p>Puedes practicar kayak tanto en <strong>modalidad individual como en pareja</strong>. Para acceder a la actividad, debes realizar el pago del seguro y del derecho al servicio al momento de ingresar al parque.</p>
<div class="article-highlight"><h3>Antes de entrar al lago</h3><p>El personal encargado explica de forma clara el uso correcto del kayak y comparte las recomendaciones básicas para garantizar una experiencia segura. El sol puede ser intenso, por lo que <strong>se recomienda llevar protección adecuada</strong> para evitar la exposición directa a los rayos solares.</p></div>
<h2>Más planes para disfrutar en el lago</h2>
<p>En la orilla del lago también puedes disfrutar del <strong>aquapark infantil</strong>, un espacio formado por inflables distribuidos en estaciones que combinan recorridos, escaladas y deslizamientos, ideal para los más pequeños.</p>
<div class="article-quote">El kayak permite recorrer el lago con calma y apreciar su tamaño, su entorno natural y la tranquilidad que lo rodea: un plan ideal para parejas y familias.</div>
""",
},
{
"slug":"cajasanta-2025",
"title":"Cajasanta 2025",
"date":"Dic 9, 2025",
"cat":"Eventos",
"excerpt":"Una experiencia navideña con estaciones temáticas, actividades culturales y vivencias inmersivas para compartir en familia.",
"hero":"../assets/pc/40_--4cca746f.webp",
"hero_fallback":"../assets/original/40_--4cca746f.jpg",
"body":"""
<p class="article-lead-dropcap">En la época más linda del año, Acuarela Cajasan preparó para sus visitantes una experiencia navideña especial con estaciones temáticas, actividades culturales y vivencias inmersivas que evocan el espíritu de la Navidad.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>21 de diciembre de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>10:00 a.m. a 12:00 p.m.</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Una celebración para vivir en familia</h2>
<p>Cajasanta reunió a familias y visitantes en un recorrido lleno de magia, ambientación y momentos para compartir. Las estaciones temáticas y las actividades culturales crearon un espacio para disfrutar juntos, conectar con la tradición navideña y vivir recuerdos especiales en la Mesa de los Santos.</p>
<div class="article-highlight"><h3>Más experiencias en Acuarela</h3><p>Aunque este evento ya finalizó, en Acuarela Cajasan siempre encontrarás planes, actividades y espacios para disfrutar en familia. Conoce las <a href="../sede.html">experiencias de la sede</a> o explora los <a href="../planes.html">planes disponibles</a>.</p></div>
""",
},
{
"slug":"parque-acuatico-mesa-de-los-santos",
"title":"Parque acuático en la Mesa de los Santos",
"date":"Nov 27, 2025",
"cat":"Noticias",
"excerpt":"El Acuaparque se consolida como una de las experiencias más atractivas del lago de Acuarela Cajasan para disfrutar en familia.",
"hero":"../assets/pc/parque-acuatico-mesa-de-los-santos-b41c2109.webp",
"hero_fallback":"../assets/original/parque-acuatico-mesa-de-los-santos-b41c2109.avif",
"body":"""
<p class="article-lead-dropcap">El <strong>parque acuático en la Mesa de los Santos</strong> sigue consolidándose como una de las experiencias más atractivas del lago de Acuarela Cajasan. En este espacio natural se continúan sumando planes pensados para el disfrute en familia, y el Acuaparque se convierte en una opción ideal para compartir, divertirse y vivir el agua de una forma diferente.</p>
<h2>¿Cómo es el parque acuático en la Mesa de los Santos?</h2>
<p>El parque acuático está compuesto por inflables dispuestos como estaciones acuáticas. En cada una de ellas, los visitantes pueden deslizarse, escalar, avanzar y mantenerse en equilibrio, convirtiendo el recorrido en una experiencia dinámica, segura y entretenida.</p>
<p>Estas estaciones están diseñadas para integrarse de manera armónica con el entorno natural del lago, permitiendo disfrutar del agua mientras se contempla el paisaje característico de Acuarela Cajasan.</p>
<h2>Una experiencia acuática para disfrutar en grupo</h2>
<p>Esta atracción está pensada para disfrutarse en grupo. Familias, amigos y acompañantes pueden compartir el espacio, fortalecer la convivencia y disfrutar de una actividad acuática diferente dentro del lago de Acuarela Cajasan.</p>
<div class="article-highlight"><h3>Más planes acuáticos en el lago</h3><p>Además del parque acuático, en el lago de Acuarela Cajasan también se pueden disfrutar otras actividades como los paseos en kayak, ideales para quienes buscan una experiencia más tranquila y contemplativa sobre el agua.</p></div>
<p>Planea tu visita y conoce <a href="../sede.html#como-llegar">cómo llegar a Acuarela Cajasan</a> para aprovechar todas las actividades disponibles.</p>
""",
},
{
"slug":"cable-wake-bucaramanga-mesa-de-los-santos",
"title":"Cable Wake en Bucaramanga – Actividad en Acuarela",
"date":"Nov 12, 2025",
"cat":"Noticias",
"excerpt":"Deslízate sobre el agua con una actividad emocionante en el lago de Acuarela Cajasan, ideal para probar el wakeboard.",
"hero":"../assets/pc/cable-wake-bucaramanga-acuarela-1536x1152-1-1280x960-2bbd54c4.webp",
"hero_fallback":"../assets/original/cable-wake-bucaramanga-acuarela-1536x1152-1-1280x960-2bbd54c4.jpg",
"body":"""
<p class="article-lead-dropcap">El cable wake es una de las actividades acuáticas que se pueden realizar en el lago de Acuarela Cajasan. Consiste en deslizarse sobre el agua mediante un sistema de cable, una experiencia que combina equilibrio, diversión y adrenalina en medio del paisaje de la Mesa de los Santos.</p>
<h2>Wakeboard de forma sencilla y segura</h2>
<p>Es una actividad pensada para quienes quieren probar el wakeboard de forma sencilla y se centra únicamente en el equilibrio y el deslizamiento sobre el agua. Consulta los horarios y detalles de actividades del lago en la sección de <a href="../sede.html">experiencias de la sede</a>.</p>
<h2>¿Se necesita experiencia previa?</h2>
<div class="article-highlight"><p>Antes de iniciar la actividad, el personal explica las instrucciones básicas, la postura y las recomendaciones de seguridad. Esto facilita que personas sin experiencia puedan intentarlo con mayor confianza.</p></div>
<p>Invitamos al público en general a compartir en familia y a disfrutar de nuevas experiencias en Acuarela Cajasan, en la Mesa de los Santos. Conoce <a href="../sede.html#como-llegar">cómo llegar</a> y planea tu visita.</p>
""",
},
{
"slug":"sitios-celebrar-fiesta-cumpleanos-bucaramanga",
"title":"Cumpleaños con piscina en Bucaramanga | Parque Acuarela Cajasan",
"date":"Nov 8, 2025",
"cat":"Noticias",
"excerpt":"Un lugar natural con piscina y zonas comunes para celebrar cumpleaños y eventos especiales cerca de Bucaramanga.",
"hero":"../assets/pc/1G2A6866-scaled-1f30e27e.webp",
"hero_fallback":"../assets/original/1G2A6866-scaled-1f30e27e.jpg",
"body":"""
<p class="article-lead-dropcap">¿Buscas un lugar para celebrar un <strong>cumpleaños con piscina</strong> en un ambiente natural? En el parque recreativo de Acuarela Cajasan contamos con piscina y zonas comunes rodeadas de naturaleza para celebrar eventos como cumpleaños o fiestas temáticas.</p>
<p>Además de ser un plan diferente, la piscina permite refrescarse, moverse libremente y mantener a los niños y adultos entretenidos durante más tiempo, algo que suele facilitar mucho la organización del día.</p>
<div class="article-highlight"><h3>Un plan también para los adultos</h3><ul><li><strong>Zonas verdes:</strong> amplias áreas para disfrutar al aire libre.</li><li><strong>Juegos y diversión:</strong> camas elásticas y espacios recreativos para todas las edades.</li><li><strong>Acuaparque:</strong> atracciones e inflables en el lago.</li><li><strong>Paseo en canoa/kayak:</strong> una experiencia diferente sobre el agua.</li></ul></div>
<h2>Ubicación ideal para celebrar</h2>
<p>El parque Acuarela se encuentra en la Mesa de los Santos. Su ubicación a pocos minutos de rutas principales hace que sea un lugar accesible para quienes vienen desde Bucaramanga y municipios cercanos. Comunícate con nuestros asesores desde la sección de <a href="../contacto.html">contacto</a> para planear tu celebración.</p>
""",
},
{
"slug":"vacaciones-temporada-alta-relajado-economico",
"title":"Vacacionar en temporada baja: más relajado y económico",
"date":"Oct 23, 2025",
"cat":"Noticias",
"excerpt":"Conoce las ventajas de viajar en temporada baja para disfrutar más, con tranquilidad y mejores condiciones.",
"hero":"../assets/pc/vacaciones-temporada-baja-1f0bc7c2.webp",
"hero_fallback":"../assets/original/vacaciones-temporada-baja-1f0bc7c2.jpg",
"body":"""
<p class="article-lead-dropcap">¿Estás planeando tus próximas vacaciones? <strong>Viajar en temporada baja</strong> puede ser la mejor decisión para disfrutar más y gastar menos. Elegir bien la fecha de tus vacaciones puede marcar una gran diferencia en la experiencia.</p>
<p>Elegir viajar durante la temporada media o baja es una excelente alternativa si deseas tener un descanso real, estar rodeado de menos gente y gastar menos dinero. Descubre las <a href="../sede.html">experiencias</a> y <a href="../planes.html">planes</a> para tu próxima visita.</p>
<h2>¿Cuándo suelen ser las temporadas medias o bajas?</h2>
<div class="event-box">
  <div class="event-item"><span>Temporadas altas</span><strong>Semana Santa, junio-julio, diciembre-enero y puentes festivos</strong></div>
  <div class="event-item"><span>Temporada media-baja</span><strong>Febrero, marzo, agosto, septiembre y octubre</strong></div>
  <div class="event-item"><span>Tip</span><strong>Días entre semana fuera de festivos</strong></div>
</div>
<h2>Ventajas de viajar en temporada baja</h2>
<ul>
  <li><strong>Mejor aprovechamiento del lugar:</strong> menos filas y menos saturación en zonas comunes.</li>
  <li><strong>Precios más económicos:</strong> mejores tarifas en entradas, alojamiento y servicios.</li>
  <li><strong>Mayor disponibilidad de alojamiento:</strong> más opciones para elegir con calma.</li>
</ul>
<div class="article-highlight"><h3>Recomendaciones</h3><p>Revisa calendarios, evita fechas festivas, reserva con anticipación y confirma horarios y disponibilidad de actividades. Elegir fechas con menos afluencia te permite vivir el destino sin la presión de las temporadas más concurridas.</p></div>
<p>Conoce <a href="../sede.html#como-llegar">cómo llegar a Acuarela Cajasan</a> y planea tu visita en la Mesa de los Santos.</p>
""",
},
{
"slug":"plan-romantico-acuarela-2025",
"title":"Plan romántico 2025",
"date":"Sep 8, 2025",
"cat":"Eventos",
"excerpt":"Sorprende a tu pareja con un plan romántico en la Mesa de los Santos y vive una experiencia especial en Acuarela.",
"hero":"../assets/pc/hotel-sede-recreacional-ce17f270.webp",
"hero_fallback":"../assets/original/hotel-sede-recreacional-ce17f270.jpg",
"body":"""
<p class="article-lead-dropcap">Sorprende a tu pareja con un plan romántico en la Mesa de los Santos y vive una experiencia especial rodeada de naturaleza, paisajes únicos y momentos para compartir en Acuarela Cajasan.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>30 de septiembre de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>Desde las 9:00 a.m.</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Una experiencia para recordar</h2>
<p>Este plan romántico fue pensado para parejas que buscan desconectarse de la rutina y celebrar en un entorno natural. La Mesa de los Santos ofrece el escenario perfecto para combinar descanso, paisajes y experiencias memorables.</p>
<div class="article-highlight"><h3>Planea tu próxima escapada</h3><p>Si buscas una experiencia en pareja, descubre nuestras opciones de <a href="../hotel.html">hospedaje</a>, <a href="../planes.html">planes</a> y <a href="../sede.html">actividades</a> en Acuarela Cajasan.</p></div>
""",
},
{
"slug":"turismo-comunitario-otra-forma-de-viajar",
"title":"Otra forma de viajar: turismo comunitario",
"date":"Sep 1, 2025",
"cat":"Noticias",
"excerpt":"Una alternativa para conocer tradiciones, cultura y la vida cotidiana de las comunidades que habitan el destino.",
"hero":"../assets/pc/turismo-comunitario-otra-forma-de-viajar-8b527535.webp",
"hero_fallback":"../assets/original/turismo-comunitario-otra-forma-de-viajar-8b527535.jpg",
"body":"""
<p class="article-lead-dropcap">Viajar también puede ser una oportunidad para conocer la vida cotidiana de las comunidades que habitan un destino. El <em>turismo comunitario</em> es una alternativa en donde los visitantes se involucran en <strong>actividades locales, aprenden de las tradiciones y la cultura de manera directa</strong>. No es solo recorrer lugares, sino compartir con quienes los hacen especiales.</p>
<h2>¿Cómo funciona el turismo comunitario y qué lo hace especial?</h2>
<p>En el turismo comunitario los habitantes de un lugar abren las puertas de su vida diaria para recibir a los visitantes. Son ellos mismos quienes <strong>organizan las actividades, comparten la historia del lugar, muestran sus oficios</strong> y enseñan cómo cuidan sus tradiciones. De esta manera, el viajero tiene un contacto más directo y se aleja de los planes impersonales.</p>
<h2>Un viaje para aprender y no solo para mirar</h2>
<p>Para las comunidades, los ingresos generados se quedan en el territorio y apoyan a las familias que participan. Además, contribuye a preservar las tradiciones y a valorar el entorno natural, pues son los propios habitantes quienes cuidan que la experiencia no pierda su esencia.</p>
<div class="article-highlight"><h3>Turismo comunitario en Santander</h3><p>En Bucaramanga y la Mesa de los Santos existen experiencias donde los visitantes pueden conocer recorridos guiados por la comunidad, procesos cafeteros, mercados campesinos y expresiones culturales que conectan con la identidad del territorio.</p></div>
<div class="article-quote">Los viajes no se miden solo en kilómetros recorridos, sino en los momentos que se comparten. Quienes viajan se llevan aprendizajes y recuerdos vivos; quienes reciben encuentran un motivo para valorar lo propio y seguir transmitiéndolo.</div>
""",
},
{
"slug":"pasadia-hotel-bucaramanga",
"title":"Pasadía hotel en Bucaramanga",
"date":"Ago 31, 2025",
"cat":"Noticias",
"excerpt":"Una alternativa natural cerca de Bucaramanga para disfrutar piscina, lago, gastronomía y descanso en un solo día.",
"hero":"../assets/pc/vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c.webp",
"hero_fallback":"../assets/original/vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c.jpg",
"body":"""
<p class="article-lead-dropcap">Al buscar un pasadía hotel en Bucaramanga, lo que en realidad se quiere es un <strong>plan sencillo para relajarse sin complicarse demasiado</strong>. Estos planes permiten disfrutar de piscinas, zonas de descanso, comida y espacios agradables durante el día, sin necesidad de pasar la noche.</p>
<p>En Bucaramanga existen varias opciones urbanas, pero muchos prefieren salir un poco de la ciudad y aprovechar <strong>lugares cercanos que ofrecen más variedad y contacto con la naturaleza</strong>. Uno de los preferidos es el Parque Acuarela, en la Mesa de los Santos, a menos de una hora de la ciudad.</p>
<h2>Más que un pasadía tradicional</h2>
<ul>
  <li><strong>Piscinas</strong> para adultos y niños.</li>
  <li><strong>Lago y actividades acuáticas</strong> como paseos en canoa, kayak y más experiencias.</li>
  <li><strong>Zonas verdes</strong> y espacios tranquilos para descansar en familia.</li>
  <li><strong>Restaurante</strong> con gastronomía para completar tu día.</li>
  <li><strong>Hotel dentro del parque</strong>, para quienes desean extender el pasadía.</li>
</ul>
<div class="article-highlight"><h3>Planea tu visita</h3><p>Consulta <a href="../sede.html#como-llegar">cómo llegar a Acuarela Cajasan</a>, revisa las <a href="../planes.html">tarifas y planes</a> y descubre todo lo que puedes disfrutar en la sede recreacional.</p></div>
<p>Con su variedad de espacios y actividades, Acuarela Cajasan se convierte en una alternativa completa frente a un pasadía de hotel más tradicional.</p>
""",
},
{
"slug":"cada-vez-mas-mujeres-viajan-solas",
"title":"Cada vez más mujeres se animan a viajar solas",
"date":"Ago 25, 2025",
"cat":"Noticias",
"excerpt":"El turismo en solitario crece como una forma de libertad, crecimiento personal y conexión con nuevas experiencias.",
"hero":"../assets/pc/DSC07389-1-scaled-20086fcd.webp",
"hero_fallback":"../assets/original/DSC07389-1-scaled-20086fcd.jpg",
"body":"""
<p class="article-lead-dropcap">El <em>turismo en solitario</em> ya no es una rareza. Cada vez más mujeres deciden recorrer el mundo por cuenta propia; no porque falten alternativas, sino por el deseo de vivir experiencias auténticas y sin condicionamientos.</p>
<h2>¿Por qué hay más mujeres viajando solas?</h2>
<p>La principal motivación es la búsqueda de libertad. <strong>Viajar sola significa diseñar cada momento a tu manera</strong>, sin tener que negociar horarios, gustos o destinos con otros. También abre la puerta al crecimiento personal: enfrentar lo desconocido, tomar decisiones propias y superar pequeños retos fortalece la confianza.</p>
<p>Además, ofrece espacios de introspección y conexión con lugares distintos, lejos de las distracciones cotidianas. La tecnología y las herramientas actuales han dado más confianza para recorrer ciudades, pueblos o rutas internacionales.</p>
<h2>La importancia de la seguridad y la planificación</h2>
<div class="article-highlight"><ul><li>Define rutas, reserva alojamientos confiables y comparte tu plan con alguien cercano.</li><li>Mantente atenta, confía en tu intuición y evita exponerte innecesariamente.</li><li>Usa aplicaciones de localización, reseñas en línea y lleva tu celular con buena batería.</li></ul></div>
<h2>Comunidades y acompañamiento</h2>
<p>Las comunidades digitales enfocadas en mujeres viajeras permiten compartir consejos de seguridad, experiencias reales y recomendaciones de destinos. Esa red de apoyo mutuo se ha convertido en un recurso clave para animarse a recorrer el mundo a su manera.</p>
<div class="article-quote">Viajar sola es una elección que inspira: libertad para decidir y confianza para enfrentar lo desconocido.</div>
""",
},
{
"slug":"festival-de-cometas-2025",
"title":"Festival de Cometas 2025",
"date":"Ago 7, 2025",
"cat":"Eventos",
"excerpt":"Un encuentro familiar para crear y elevar cometas en un ambiente de alegría y participación en Acuarela.",
"hero":"../assets/pc/694aaf46-d328-4aaa-91ca-773c318da631-b3af2221.webp",
"hero_fallback":"../assets/original/694aaf46-d328-4aaa-91ca-773c318da631-b3af2221.jpg",
"body":"""
<p class="article-lead-dropcap">El Festival de Cometas 2025 invitó a las familias a compartir una jornada especial en Acuarela Cajasan, con espacios para aprender, crear y elevar cometas en medio del paisaje de la Mesa de los Santos.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>24 de agosto de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>9:00 a.m. a 5:00 p.m.</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Diversión para todos</h2>
<p>Fue una experiencia abierta para afiliados y público en general, pensada para disfrutar en familia, fomentar la creatividad y pasar un día diferente al aire libre. En Acuarela, los eventos se viven como oportunidades para encontrarnos y celebrar juntos.</p>
<div class="article-highlight"><p>Descubre más <a href="../sede.html">experiencias</a> y <a href="../planes.html">planes</a> disponibles para tu próxima visita.</p></div>
""",
},
{
"slug":"pasadia-piscina-cerca-bucaramanga",
"title":"¿Pasadía con piscina y cerca de Bucaramanga? Claro que sí",
"date":"Jul 31, 2025",
"cat":"Noticias",
"excerpt":"A menos de una hora de Bucaramanga, disfruta piscina, lago y naturaleza en un plan de pasadía en Acuarela Cajasan.",
"hero":"../assets/pc/piscina-sede-recreacional-2012438a.webp",
"hero_fallback":"../assets/original/piscina-sede-recreacional-2012438a.jpg",
"body":"""
<p class="article-lead-dropcap">En menos de 1 hora desde Bucaramanga puedes <strong>pasar de la rutina a un lugar con lago y piscina</strong>. Acuarela Cajasan tiene las puertas abiertas para quienes quieran disfrutar un día de piscina con los niños, en familia o con amigos.</p>
<p>Aquí puedes alternar entre la piscina, el lago para paseos en canoa, caminatas por zonas verdes y senderos, canchas deportivas, juegos tradicionales o simplemente conversar mientras compartes una comida en el restaurante.</p>
<div class="article-highlight"><h3>Un plan para todos</h3><p>Las tarifas de ingreso varían según temporada y tipo de visitante. Con tu ingreso puedes disfrutar de espacios como piscina, caminatas por senderos y zonas de juego. Consulta los detalles actualizados en <a href="../planes.html">planes y tarifas</a>.</p></div>
<h2>Tips para aprovechar tu pasadía</h2>
<ul>
  <li>Lleva bloqueador solar, gafas y sombrero.</li>
  <li>Usa ropa ligera y calzado cómodo para caminar.</li>
  <li>Si vas en temporada alta, reserva o consulta disponibilidad con anticipación.</li>
</ul>
<p>Conoce <a href="../sede.html#como-llegar">cómo llegar</a> y planea un día completo sin complicaciones en la Mesa de los Santos.</p>
""",
},
{
"slug":"ia-companera-viaje-cabe-bolsillo",
"title":"La IA, tu compañera de viaje que cabe en el bolsillo",
"date":"Jul 30, 2025",
"cat":"Noticias",
"excerpt":"Herramientas de inteligencia artificial que pueden ayudarte a planear, traducir, organizar fotos y disfrutar mejor tus viajes.",
"hero":"../assets/pc/crecimiento-empresarial-26c6da42.webp",
"hero_fallback":"../assets/original/crecimiento-empresarial-26c6da42.jpg",
"body":"""
<p class="article-lead-dropcap">La inteligencia artificial se ha convertido en una aliada que facilita <strong>personalizar nuestros viajes y rutas con mayor precisión</strong>. Desde encontrar opciones de transporte hasta traducir conversaciones en tiempo real, la IA ya hace parte de la experiencia de viajar.</p>
<h2>Asistente inteligente para planear itinerarios</h2>
<p>Herramientas como asistentes conversacionales pueden ayudarte a organizar planes en segundos: basta con indicar tu destino, tiempo disponible, intereses y presupuesto para recibir sugerencias adaptadas.</p>
<h2>Editar y organizar fotos con IA</h2>
<p>Aplicaciones de fotografía permiten organizar recuerdos por fecha y lugar, mejorar imágenes y crear álbumes de forma automática, para que tus momentos de viaje queden aún mejor.</p>
<div class="article-highlight"><h3>Más usos útiles en el camino</h3><ul><li><strong>Música contextual:</strong> playlists según el momento o el destino.</li><li><strong>Traducción en tiempo real:</strong> ideal para menús, señalización y conversaciones básicas.</li><li><strong>Rutas y recomendaciones:</strong> apoyo para moverte con mayor facilidad.</li></ul></div>
<p>Un lugar ideal para desconectarte y capturar momentos es Acuarela Cajasan en la Mesa de los Santos. Conoce nuestros <a href="../planes.html">planes de visita</a> y <a href="../sede.html">experiencias</a>.</p>
""",
},
{
"slug":"festipatitas-2025",
"title":"Festipatitas 2025",
"date":"Jul 22, 2025",
"cat":"Eventos",
"excerpt":"Un festival pensado para disfrutar con las mascotas y compartir momentos especiales en comunidad.",
"hero":"../assets/pc/conservacion-del-ecosistema-acuarela-cajasan-scaled-19e68425.webp",
"hero_fallback":"../assets/original/conservacion-del-ecosistema-acuarela-cajasan-scaled-19e68425.jpg",
"body":"""
<p class="article-lead-dropcap">Festipatitas 2025 fue una invitación para celebrar junto a las mascotas en un ambiente de diversión y comunidad. Un espacio para compartir, disfrutar y vivir momentos diferentes en familia, incluyendo a los peludos del hogar.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>9 de agosto de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>4:00 p.m. a 7:00 p.m.</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Un espacio pet friendly para compartir</h2>
<p>Este tipo de encuentros reflejan el espíritu de Acuarela Cajasan como un lugar para disfrutar en compañía y crear recuerdos especiales. Consulta las <a href="../sede.html">experiencias</a> y recomendaciones de visita para planear tu próximo día en la sede.</p>
""",
},
{
"slug":"dia-lleno-de-diversion-junio-29-de-2025",
"title":"Día lleno de diversión junio 29 de 2025",
"date":"Jun 27, 2025",
"cat":"Eventos",
"excerpt":"Música en vivo, talleres y actividades recreativas para grandes y chicos en un día especial en familia.",
"hero":"../assets/pc/DJI_0651-scaled-1f66d8c4.webp",
"hero_fallback":"../assets/original/DJI_0651-scaled-1f66d8c4.jpg",
"body":"""
<p class="article-lead-dropcap">Acuarela Cajasan preparó un día lleno de diversión con música en vivo, talleres y actividades recreativas para grandes y chicos, pensado para disfrutar en familia durante el puente festivo.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>29 de junio de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>9:00 a.m. a 5:00 p.m.</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Recreación para todas las edades</h2>
<p>La jornada reunió actividades para diferentes gustos y edades, fomentando la integración familiar y el disfrute al aire libre en un entorno natural único.</p>
<div class="article-highlight"><p>Conoce las <a href="../planes.html">opciones de visita</a> y las <a href="../sede.html">experiencias</a> que siempre están disponibles en Acuarela Cajasan.</p></div>
""",
},
{
"slug":"vacaciones-recreativas-fantasia-junio-2025",
"title":"Vacaciones recreativas: Fantasía",
"date":"Jun 11, 2025",
"cat":"Eventos",
"excerpt":"Dos semanas de talleres, juegos, arte y actividades mágicas para que los niños vivieran una experiencia inolvidable.",
"hero":"../assets/pc/DSC04569-scaled-dce10b6f.webp",
"hero_fallback":"../assets/original/DSC04569-scaled-dce10b6f.jpg",
"body":"""
<p class="article-lead-dropcap">Las Vacaciones Recreativas: Fantasía ofrecieron dos semanas para que los niños vivieran una experiencia inolvidable, con talleres, juegos, arte, sorpresas y actividades llenas de imaginación.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>27 de junio de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>8:00 a.m. a 12:00 p.m.</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Diversión, creatividad y aprendizaje</h2>
<p>Estas jornadas estuvieron diseñadas para estimular la creatividad y el juego en un entorno seguro y recreativo, promoviendo momentos de alegría y socialización para los más pequeños.</p>
<div class="article-highlight"><p>Acuarela Cajasan es un espacio ideal para el disfrute familiar. Descubre nuestras <a href="../sede.html">experiencias</a> y <a href="../planes.html">planes</a>.</p></div>
""",
},
{
"slug":"vacaciones-recreativas-junio-2025",
"title":"Vacaciones recreativas: Niños exploradores",
"date":"Jun 11, 2025",
"cat":"Eventos",
"excerpt":"Aventura y diversión para los niños en planes vacacionales recreativos llenos de actividades y descubrimiento.",
"hero":"../assets/pc/DSC04552-scaled-8ad20149.webp",
"hero_fallback":"../assets/original/DSC04552-scaled-8ad20149.jpg",
"body":"""
<p class="article-lead-dropcap">Vacaciones Recreativas: Niños exploradores invitó a los más pequeños a vivir días llenos de aventura y diversión, con actividades diseñadas para descubrir, jugar y compartir en un entorno recreativo.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>28 de junio de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>2:00 p.m. a 5:00 p.m.</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Explorar, jugar y disfrutar</h2>
<p>Los planes vacacionales recreativos buscan ofrecer experiencias significativas para los niños, combinando entretenimiento, movimiento y aprendizaje en espacios pensados para su bienestar.</p>
<div class="article-highlight"><p>Conoce más actividades y espacios familiares en la sección de <a href="../sede.html">experiencias</a>.</p></div>
""",
},
{
"slug":"dia-del-padre-2025",
"title":"Día del Padre",
"date":"Jun 11, 2025",
"cat":"Eventos",
"excerpt":"Una celebración especial para honrar a papá con momentos de unión, alegría y disfrute en Acuarela Cajasan.",
"hero":"../assets/pc/DSC05336-scaled-8da3b987.webp",
"hero_fallback":"../assets/original/DSC05336-scaled-8da3b987.jpg",
"body":"""
<p class="article-lead-dropcap">Porque papá es fuerza, es guía y también corazón, el Día del Padre fue una ocasión especial para celebrar en grande al héroe de la casa en el parque Acuarela Cajasan.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>22 de junio de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>12:00 p.m. a 4:00 p.m.</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Celebrar en familia</h2>
<p>Esta fecha reunió a familias para compartir momentos de alegría y agradecimiento en un entorno natural, reforzando la importancia de celebrar juntos las ocasiones especiales.</p>
<div class="article-highlight"><p>Encuentra más opciones para disfrutar en familia en <a href="../planes.html">planes</a> y <a href="../sede.html">experiencias</a>.</p></div>
""",
},
{
"slug":"festival-de-musica-urbana",
"title":"Día del trabajo",
"date":"May 1, 2025",
"cat":"Eventos",
"excerpt":"Una jornada recreativa para celebrar el Día del Trabajo con energía, deporte y actividades para compartir.",
"hero":"../assets/pc/sede-acuarela-eventos-empresariales-ab3156d2.webp",
"hero_fallback":"../assets/original/sede-acuarela-eventos-empresariales-ab3156d2.jpg",
"body":"""
<p class="article-lead-dropcap">En el Día del Trabajo se vivió una jornada de energía y diversión en Acuarela Cajasan, con actividades recreativas como circuito de vóley playa, baloncesto y aquafitness para disfrutar en comunidad.</p>
<div class="event-box">
  <div class="event-item"><span>Fecha</span><strong>2 de mayo de 2025</strong></div>
  <div class="event-item"><span>Horario</span><strong>Actividades durante la jornada</strong></div>
  <div class="event-item"><span>Estado</span><strong>Evento finalizado</strong></div>
</div>
<h2>Bienestar y recreación</h2>
<p>Las actividades deportivas y recreativas fueron una oportunidad para compartir, activarse y celebrar en un espacio natural pensado para el bienestar y la integración.</p>
<div class="article-highlight"><p>Descubre las actividades y espacios disponibles para tu visita en la sección de <a href="../sede.html">experiencias</a>.</p></div>
""",
},
{
"slug":"hospedaje-en-la-mesa-de-los-santos",
"title":"Hospedaje en la Mesa de los Santos",
"date":"Mar 21, 2025",
"cat":"Noticias",
"excerpt":"Clima fresco, naturaleza y opciones de alojamiento para disfrutar fines de semana, festivos o vacaciones en Acuarela Cajasan.",
"hero":"../assets/pc/hotel-sede-recreacional-ce17f270.webp",
"hero_fallback":"../assets/original/hotel-sede-recreacional-ce17f270.jpg",
"body":"""
<p class="article-lead-dropcap">La Mesa de los Santos es uno de los destinos más encantadores de Santander por su clima fresco, el contacto con la naturaleza y su cercanía con la ciudad de Bucaramanga. Entre sus lugares más emblemáticos se encuentra Acuarela Cajasan, reconocido por sus actividades y opciones de alojamiento.</p>
<h2>Alojamiento para fines de semana, festivos o vacaciones</h2>
<p>Dentro del parque puedes alojarte y tener acceso inmediato a las atracciones y servicios. El hospedaje incluye diferentes opciones como habitaciones, cabañas/suites y camping, con instalaciones pensadas para una estadía tranquila rodeada de naturaleza.</p>
<p>Es una alternativa ideal para familias, amigos o parejas, y también para grupos empresariales que buscan un ambiente para actividades o encuentros. Conoce nuestras opciones en <a href="../hotel.html">Hotel</a>, <a href="../suites.html">Suites</a> y <a href="../camping.html">Camping</a>.</p>
<h2>Entretenimiento en las instalaciones del parque</h2>
<ul>
  <li><strong>Recorrido por el lago</strong> y paisajes naturales.</li>
  <li><strong>Piscina, juegos y senderos</strong> para todas las edades.</li>
  <li><strong>Canchas y actividades deportivas</strong> al aire libre.</li>
  <li><strong>Restaurante</strong> con opciones para disfrutar durante tu visita.</li>
</ul>
<div class="article-highlight"><h3>Planea tu estadía</h3><p>Consulta <a href="../planes.html">tarifas y planes</a>, revisa <a href="../sede.html#como-llegar">cómo llegar</a> y reserva tu experiencia en Acuarela Cajasan.</p></div>
""",
},
{
"slug":"pasadias-en-santander-planes-en-pareja-amigos-y-familia",
"title":"Pasadías en Santander – Planes en pareja, amigos y familia",
"date":"Feb 7, 2025",
"cat":"Noticias",
"excerpt":"Ideas y recomendaciones para disfrutar escapadas de un día en Santander, con naturaleza, aventura y descanso.",
"hero":"../assets/pc/vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c.webp",
"hero_fallback":"../assets/original/vista-aerea-sede-recreacional-cajasan-acuarela-0d0c083c.jpg",
"body":"""
<p class="article-lead-dropcap">Santander es un destino perfecto para quienes quieren recargar energías y disfrutar de la naturaleza, ya sea con un toque de aventura o en un espacio de total relajación. Si estás buscando un plan de un día que realmente valga la pena y que esté cerca de Bucaramanga, hay opciones para todos los gustos.</p>
<h2>¿Qué es un pasadía?</h2>
<p>Un pasadía es una <strong>escapada de un solo día</strong> en la que puedes disfrutar de diversas actividades sin necesidad de hospedarte. Es ideal para quienes desean hacer algo diferente sin organizar un viaje largo.</p>
<h2>Opciones recomendadas en Santander</h2>
<ul>
  <li><strong>Parque Nacional del Chicamocha (Panachi):</strong> aventura y vistas impresionantes del cañón.</li>
  <li><strong>Barichara:</strong> turismo cultural, arquitectura y recorridos tranquilos.</li>
  <li><strong>Zapatoca:</strong> naturaleza, historia y paisajes para desconectarse.</li>
  <li><strong>Mesa de los Santos y Acuarela Cajasan:</strong> naturaleza, lago, piscina y espacios para compartir en familia.</li>
  <li><strong>Embalse Topocoro:</strong> planes alrededor del agua y el paisaje.</li>
</ul>
<div class="article-highlight"><h3>Acuarela Cajasan para tu pasadía</h3><p>Ubicado en la Mesa de los Santos, Acuarela Cajasan combina piscina, zonas verdes, lago y espacios recreativos en un entorno natural. Conoce los <a href="../planes.html">planes</a>, las <a href="../sede.html">experiencias</a> y <a href="../sede.html#como-llegar">cómo llegar</a>.</p></div>
""",
},
{
"slug":"acuarela-cajasan-un-lugar-para-fortalecer-vinculos-y-vivir-emociones-positivas",
"title":"Acuarela Cajasan, un lugar para fortalecer vínculos y vivir emociones positivas",
"date":"Dic 20, 2024",
"cat":"Noticias",
"excerpt":"Un destino para reconectar con la naturaleza, compartir en familia y generar experiencias que fortalecen el bienestar.",
"hero":"../assets/pc/DSC07347-scaled-d0b9f6db.webp",
"hero_fallback":"../assets/original/DSC07347-scaled-d0b9f6db.jpg",
"body":"""
<p class="article-lead-dropcap">En un mundo cada vez más digitalizado, la búsqueda de experiencias auténticas y conexiones humanas se ha vuelto una prioridad. Acuarela Cajasan, ubicada en la hermosa Mesa de los Santos, se ha posicionado como un destino ideal para fortalecer los lazos familiares, sociales y laborales.</p>
<h2>Actividades y espacios para todos</h2>
<p>La sede ofrece una amplia oferta de actividades y servicios diseñados para todas las edades y gustos: experiencias acuáticas, deportes, zonas de juego, piscina, restaurante y espacios para eventos como celebraciones y encuentros corporativos.</p>
<p>Las experiencias vividas en un entorno natural y seguro contribuyen significativamente al bienestar emocional. Al participar en actividades al aire libre y compartir momentos de diversión, se fortalecen los vínculos afectivos y se generan recuerdos duraderos.</p>
<div class="article-highlight"><h3>Bienestar en la naturaleza</h3><p>Desconectarse de la rutina y disfrutar de la naturaleza ayuda a reducir el estrés y a mejorar la calidad de vida. Acuarela Cajasan integra aventura, descanso y bienestar en un mismo lugar.</p></div>
<p>Conoce más sobre la <a href="../sede.html">sede recreacional</a>, el <a href="../hotel.html">hospedaje</a> y las opciones para <a href="../empresas.html">empresas</a>.</p>
""",
},
{
"slug":"cajasan-inaugura-nueva-sede-recreacional-en-la-mesa-de-los-santos",
"title":"Cajasan inaugura nueva sede recreacional en la Mesa de Los Santos",
"date":"Dic 18, 2024",
"cat":"Noticias",
"excerpt":"Un nuevo espacio para el bienestar, la felicidad y el turismo en Santander, con la inauguración de Acuarela Cajasan.",
"hero":"../assets/pc/_dsc5538-2-b324cdd3.webp",
"hero_fallback":"../assets/original/_dsc5538-2-b324cdd3.jpg",
"body":"""
<p class="article-lead-dropcap">Con una ceremonia que reunió a socios, directivos, empresarios, habitantes de Los Santos, afiliados y medios de comunicación, se realizó la inauguración oficial de Acuarela Cajasan en la Mesa de Los Santos, un momento que marcó el inicio de una nueva etapa para la recreación y el turismo en la región.</p>
<h2>Un nuevo destino para Santander</h2>
<p>La inauguración destacó el propósito de Cajasan de brindar un nuevo destino de disfrute para los santandereanos, un lugar donde el bienestar, la felicidad y el desarrollo se encuentran en armonía con la naturaleza. Este espacio ofrece servicios para que afiliados, familias y empresas fortalezcan sus relaciones y vivan experiencias memorables.</p>
<div class="article-highlight"><h3>Impulso al turismo y al bienestar</h3><p>Con esta sede, Cajasan amplía su oferta de servicios, impulsa el turismo local y contribuye a la generación de oportunidades en la Mesa de Los Santos, consolidando a Acuarela como un referente para la región.</p></div>
<div class="article-quote">Acuarela se pinta de azul, por el bienestar y la felicidad de todos.</div>
""",
},
{
"slug":"aventuras-descanso-club-acuarela-cajasan",
"title":"Aventuras y descanso: Tu escapada perfecta en Acuarela Cajasan",
"date":"Dic 8, 2024",
"cat":"Noticias",
"excerpt":"Diversión, relajación y naturaleza en un solo lugar: planes para familias, parejas, grupos y empresas en la Mesa de los Santos.",
"hero":"../assets/pc/DJI_0909-2-scaled-8e29c316.webp",
"hero_fallback":"../assets/original/DJI_0909-2-scaled-8e29c316.jpg",
"body":"""
<p class="article-lead-dropcap">El parque Acuarela Cajasan, ubicado en la espectacular Mesa de los Santos, es mucho más que un parque recreativo. Es el destino ideal para familias, parejas, grupos de amigos y empresas que desean vivir experiencias únicas, combinando diversión, relajación y conexión con la naturaleza.</p>
<h2>Actividades para todos los gustos</h2>
<ul>
  <li><strong>Piscinas y juegos acuáticos:</strong> espacios para disfrutar y refrescarse.</li>
  <li><strong>Paseos en el lago:</strong> tranquilidad y conexión con el entorno natural.</li>
  <li><strong>Zonas deportivas y recreativas:</strong> canchas, senderos y espacios para compartir.</li>
  <li><strong>Hospedaje y camping:</strong> opciones para descansar al aire libre o con mayor confort.</li>
  <li><strong>Restaurante:</strong> oferta gastronómica para completar la experiencia.</li>
</ul>
<h2>Espacios ideales para celebraciones y eventos</h2>
<p>Desde cumpleaños hasta reuniones empresariales, Acuarela Cajasan ofrece instalaciones y servicios para que cada ocasión sea especial. Conoce las opciones para <a href="../empresas.html">eventos empresariales</a> y <a href="../contacto.html">contáctanos</a> para planificar tu experiencia.</p>
<div class="article-highlight"><p>Ya sea que busques aventura, descanso o una mezcla de ambas, planifica tu próxima escapada en <a href="../sede.html">Acuarela Cajasan</a>.</p></div>
""",
},
{
"slug":"acuarela-se-pinta-de-azul",
"title":"¡Acuarela se pinta de azul para todos!",
"date":"Nov 25, 2024",
"cat":"Noticias",
"excerpt":"Acuarela se integra a Cajasan como un nuevo centro turístico y de bienestar en la Mesa de los Santos para todos los santandereanos.",
"hero":"../assets/pc/club-acuarela-8432ce06.webp",
"hero_fallback":"../assets/original/club-acuarela-8432ce06.jpg",
"body":"""
<p class="article-lead-dropcap">Acuarela ahora es Cajasan y se convierte en un nuevo centro turístico en la Mesa de los Santos. Este espacio se proyecta como un referente regional que integra bienestar, recreación, turismo y oportunidades para familias, afiliados y visitantes.</p>
<h2>Hotel, pasadías, actividades recreacionales y más</h2>
<p>Acuarela Cajasan ofrece una amplia variedad de servicios que incluyen alojamiento, escenarios deportivos, actividades recreacionales, espacios culturales y opciones para el encuentro empresarial y familiar. Es un lugar pensado para fortalecer lazos y disfrutar de la riqueza natural y cultural del territorio.</p>
<div class="article-highlight"><h3>Un espacio para el desarrollo y el bienestar</h3><p>Esta iniciativa impulsa el turismo en Santander, fortalece el territorio y genera nuevas oportunidades, consolidando a la Mesa de los Santos como un destino de primer nivel.</p></div>
<p>Conoce todo lo que puedes vivir en la <a href="../sede.html">sede recreacional</a>, las opciones de <a href="../hotel.html">hospedaje</a>, los <a href="../planes.html">planes</a> y las alternativas para <a href="../empresas.html">empresas</a>.</p>
<div class="article-quote">Acuarela Cajasan se pinta de azul, por el bienestar y la felicidad de todos.</div>
""",
},
]

def article_page(post, others):
    title = esc(post["title"])
    desc = esc(post["excerpt"])
    hero = post["hero"]
    hero_fb = post["hero_fallback"]
    cat = esc(post["cat"])
    date = esc(post["date"])
    body = post["body"]
    # related: pick 3 others
    rel = [p for p in others if p["slug"]!=post["slug"]][:3]
    rel_html = ''.join([f'<li><a href="{esc(p["slug"])}.html"><span>{esc(p["title"])}</span><span>→</span></a></li>' for p in rel])
    return f'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | Blog Acuarela Cajasan</title>
  <meta name="description" content="{desc}">
  <link rel="stylesheet" href="../styles.css">
</head>
<body>
{nav('blog', root=False)}
  <main>
    <section class="article-hero">
      <div class="hero-bg"><img src="{hero}" alt="{title}" onerror="this.onerror=null;this.src='{hero_fb}'"></div>
      <div class="container article-hero-inner">
        <div class="article-head-card reveal-up">
          <div class="breadcrumbs"><a href="../index.html">Inicio</a> / <a href="../blog.html">Blog</a> / Artículo</div>
          <div class="article-meta-bar"><span class="chip alt">{cat}</span><span class="chip">{date}</span><span class="chip">Acuarela Cajasan</span></div>
          <h1>{title}</h1>
          <p class="lead">{desc}</p>
        </div>
      </div>
    </section>

    <section style="padding-top:0">
      <div class="container article-layout">
        <article class="article-main reveal-up">
          <div class="article-content">
{body}
          </div>
          <div class="article-back">
            <a class="btn btn-secondary" href="../blog.html">← Volver al blog</a>
            <a class="btn btn-primary" href="https://reservasenlinea.cajasan.com/reservas/home">Reservar ahora</a>
          </div>
        </article>
        <aside class="article-sidebar reveal-up delay-1">
          <div class="side-card accent">
            <h3>Vive la experiencia</h3>
            <p>Descubre hospedaje, planes y actividades en la Mesa de los Santos.</p>
            <a class="btn btn-secondary" href="../planes.html">Ver planes</a>
          </div>
          <div class="side-card">
            <h4>Más artículos</h4>
            <ul class="side-links">{rel_html}</ul>
          </div>
          <div class="side-card">
            <h4>Explora Acuarela</h4>
            <ul class="side-links">
              <li><a href="../sede.html"><span>Experiencias y sede</span><span>→</span></a></li>
              <li><a href="../hotel.html"><span>Hospedaje</span><span>→</span></a></li>
              <li><a href="../empresas.html"><span>Eventos empresariales</span><span>→</span></a></li>
              <li><a href="../contacto.html"><span>Contacto</span><span>→</span></a></li>
            </ul>
          </div>
        </aside>
      </div>
    </section>

    <section class="cta-full reveal-up">
      <div class="cta-full-bg"><img src="../assets/pc/club-acuarela-8432ce06.webp" alt="Acuarela Cajasan" loading="lazy" onerror="this.onerror=null;this.src='../assets/original/club-acuarela-8432ce06.jpg'"></div>
      <div class="cta-full-overlay"></div>
      <div class="container cta-full-inner reveal-scale"><div class="cta-full-content"><div class="kicker">Planifica tu visita</div><h2>Convierte la inspiración en tu próxima experiencia</h2><p>Reserva, consulta planes o contáctanos para vivir Acuarela Cajasan en la Mesa de los Santos.</p><div class="hero-actions" style="justify-content:center"><a class="btn btn-primary" href="https://reservasenlinea.cajasan.com/reservas/home">Reservar ahora</a><a class="btn btn-secondary" href="../contacto.html">Contactar</a></div></div></div>
    </section>
  </main>
{footer(root=False)}
</body></html>
'''

# generate article pages
for i,p in enumerate(posts):
    # related: next ones cyclic
    others = posts[i+1:] + posts[:i]
    path = BLOG_DIR / f"{p['slug']}.html"
    path.write_text(article_page(p, others), encoding='utf-8')

print(f"Generated {len(posts)} article pages")
