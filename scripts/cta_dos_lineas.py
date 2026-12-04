import pathlib

base = pathlib.Path(r"c:\wamp64\www\acuarela")

def repl_map():
    return {
        # blog articles
        '<h2>Convierte la inspiración en tu próxima experiencia</h2>':
            '<h2 class="cta-title-two-lines">Convierte la inspiración<br>en tu próxima experiencia</h2>',
        '<p>Reserva, consulta planes o contáctanos para vivir Acuarela Cajasan en la Mesa de los Santos.</p>':
            '<p class="cta-lead-single">Reserva, consulta planes o contáctanos para vivir Acuarela Cajasan.</p>',
        # index
        '<h2>Tu próxima escapada a la Mesa de los Santos empieza aquí</h2>':
            '<h2 class="cta-title-two-lines">Tu próxima escapada<br>a la Mesa de los Santos</h2>',
        '<p>Consulta disponibilidad, elige tu plan o resuelve dudas al instante por WhatsApp. Estamos listos para ayudarte a planear una visita inolvidable.</p>':
            '<p class="cta-lead-single">Consulta disponibilidad, elige tu plan o resuelve dudas por WhatsApp.</p>',
        # empresas
        '<h2>Haz de tu encuentro empresarial una experiencia inolvidable</h2>':
            '<h2 class="cta-title-two-lines">Haz de tu reunión<br>una experiencia inolvidable</h2>',
        '<p>Contáctanos y te ayudamos a diseñar el espacio, las actividades y los servicios ideales para tu equipo.</p>':
            '<p class="cta-lead-single">Contáctanos y diseñamos el espacio, las actividades y los servicios ideales para tu equipo.</p>',
        # camping
        '<h2>Vive la experiencia de camping en Acuarela</h2>':
            '<h2 class="cta-title-two-lines">Vive la experiencia de camping<br>en Acuarela Cajasan</h2>',
        '<p>Naturaleza, descanso y aventura te esperan en la Mesa de los Santos.</p>':
            '<p class="cta-lead-single">Naturaleza, descanso y aventura te esperan en la Mesa de los Santos.</p>',
        # contacto
        '<h2>¿Prefieres atención inmediata?</h2>':
            '<h2 class="cta-title-two-lines">¿Prefieres<br>atención inmediata?</h2>',
        '<p>Escríbenos por WhatsApp y te ayudamos a elegir plan, fechas y disponibilidad.</p>':
            '<p class="cta-lead-single">Escríbenos por WhatsApp y te ayudamos a elegir plan, fechas y disponibilidad.</p>',
        # planes
        '<h2>Arma tu plan y reserva hoy</h2>':
            '<h2 class="cta-title-two-lines">Arma tu plan<br>y reserva hoy</h2>',
        '<p>Te ayudamos a elegir la opción ideal según fecha, número de personas y tipo de experiencia.</p>':
            '<p class="cta-lead-single">Te ayudamos a elegir la opción ideal según fecha, personas y tipo de experiencia.</p>',
        # sede
        '<h2>El plan perfecto te está esperando</h2>':
            '<h2 class="cta-title-two-lines">El plan perfecto<br>te está esperando</h2>',
        '<p>Reserva tu pasadía, hospedaje o plan todo incluido y prepárate para un día inolvidable.</p>':
            '<p class="cta-lead-single">Reserva tu pasadía, hospedaje o plan todo incluido y prepárate para un día inolvidable.</p>',
        # suites
        '<h2>Vive una estadía exclusiva en nuestras suites</h2>':
            '<h2 class="cta-title-two-lines">Vive una estadía exclusiva<br>en nuestras suites</h2>',
        '<p>Consulta disponibilidad y asegura tu experiencia en la Mesa de los Santos.</p>':
            '<p class="cta-lead-single">Consulta disponibilidad y asegura tu experiencia en la Mesa de los Santos.</p>',
        # blog listing
        '<h2>De la lectura a la experiencia</h2>':
            '<h2 class="cta-title-two-lines">De la lectura<br>a la experiencia</h2>',
        '<p>Explora planes, hospedaje y actividades para planear tu próxima visita a la Mesa de los Santos.</p>':
            '<p class="cta-lead-single">Explora planes, hospedaje y actividades para tu próxima visita.</p>',
    }

m = repl_map()
files = list(base.glob("*.html")) + list((base / "blog").glob("*.html"))
nfiles = 0
nrepl = 0
for f in files:
    s = f.read_text(encoding="utf-8")
    orig = s
    for old, new in m.items():
        c = s.count(old)
        if c:
            s = s.replace(old, new)
            nrepl += c
    if s != orig:
        f.write_text(s, encoding="utf-8")
        nfiles += 1
print(f"{nfiles} archivos, {nrepl} reemplazos")
