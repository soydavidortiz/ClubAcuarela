import pathlib, re

BASE = pathlib.Path(r"c:\wamp64\www\acuarela\propuesta")

def footer_html(root=False):
    p = "" if root else "../"
    # social icon svgs
    fb = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M22 12.07C22 6.48 17.52 2 11.93 2S2 6.48 2 12.07c0 4.99 3.66 9.13 8.44 9.93v-7.03H7.9v-2.9h2.54V9.85c0-2.5 1.49-3.89 3.77-3.89 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.77-1.63 1.56v1.88h2.78l-.44 2.9h-2.34V22c4.78-.8 8.44-4.94 8.44-9.93z"/></svg>'
    ig = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3H7zm5 3.5A5.5 5.5 0 1 1 6.5 13 5.5 5.5 0 0 1 12 7.5zm0 2A3.5 3.5 0 1 0 15.5 13 3.5 3.5 0 0 0 12 9.5zM18 6.2a1 1 0 1 1-1 1 1 1 0 0 1 1-1z"/></svg>'
    yt = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23 12s0-3.2-.4-4.6a3 3 0 0 0-2.1-2.1C19.1 4.9 12 4.9 12 4.9s-7.1 0-8.5.4A3 3 0 0 0 1.4 7.4C1 8.8 1 12 1 12s0 3.2.4 4.6a3 3 0 0 0 2.1 2.1c1.4.4 8.5.4 8.5.4s7.1 0 8.5-.4a3 3 0 0 0 2.1-2.1c.4-1.4.4-4.6.4-4.6zM10 15.5v-7l6 3.5-6 3.5z"/></svg>'
    pin = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 14.5 9 2.5 2.5 0 0 1 12 11.5z"/></svg>'
    phone = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.62 10.79a15.05 15.05 0 0 0 6.59 6.59l2.2-2.2a1 1 0 0 1 1-.24 11.36 11.36 0 0 0 3.56.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1 11.36 11.36 0 0 0 .57 3.56 1 1 0 0 1-.25 1z"/></svg>'
    user = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 12a5 5 0 1 0-5-5 5 5 0 0 0 5 5zm0 2c-3.33 0-10 1.67-10 5v3h20v-3c0-3.33-6.67-5-10-5z"/></svg>'
    mail = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/></svg>'
    globe = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm6.93 6h-3a15.6 15.6 0 0 0-1.38-3.39A8 8 0 0 1 18.93 8zM12 4a13.5 13.5 0 0 1 1.88 4H10.12A13.5 13.5 0 0 1 12 4zM4.26 14a7.9 7.9 0 0 1 0-4h3.44a16.3 16.3 0 0 0-.13 2 16.3 16.3 0 0 0 .13 2zm.81 2h3a15.6 15.6 0 0 0 1.38 3.39A8 8 0 0 1 5.07 16zm3-8h-3a8 8 0 0 1 4.38-3.39A15.6 15.6 0 0 0 8.07 8zM12 20a13.5 13.5 0 0 1-1.88-4h3.76A13.5 13.5 0 0 1 12 20zm2.3-6H9.7a14.4 14.4 0 0 1-.15-2 14.4 14.4 0 0 1 .15-2h4.6a14.4 14.4 0 0 1 .15 2 14.4 14.4 0 0 1-.15 2zm.25 5.39A15.6 15.6 0 0 0 15.93 16h3a8 8 0 0 1-4.38 3.39zM16.3 14a16.3 16.3 0 0 0 .13-2 16.3 16.3 0 0 0-.13-2h3.44a7.9 7.9 0 0 1 0 4z"/></svg>'
    cal = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M19 4h-1V2h-2v2H8V2H6v2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 16H5V9h14zm0-13H5V6h14z"/></svg>'
    bed = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 13a3 3 0 1 0-3-3 3 3 0 0 0 3 3zm12-6h-8v7H3V5H1v14h2v-3h18v3h2v-9a3 3 0 0 0-3-3z"/></svg>'
    ext = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 3h7v7h-2V6.41l-9.29 9.3-1.42-1.42 9.3-9.29H14zm5 16H5V5h7V3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7h-2z"/></svg>'

    return f'''  <footer class="site-footer-new">
    <div class="container footer-cols">
      <div class="footer-col footer-brand-col">
        <a class="footer-brand" href="{p}index.html"><img class="brand-logo footer-logo" src="{p}assets/original/LOGO-ACUARELA-300x132-1-a55d3cf2.webp" alt="Acuarela Cajasan"></a>
        <div class="footer-social-block">
          <h4>Social Acuarela cajasan</h4>
          <div class="footer-social-row">
            <a href="https://www.facebook.com/AcuarelaCajasan/" target="_blank" rel="noopener" aria-label="Facebook Acuarela" title="Facebook">{fb}</a>
            <a href="https://www.instagram.com/acuarelacajasan/" target="_blank" rel="noopener" aria-label="Instagram Acuarela" title="Instagram">{ig}</a>
          </div>
        </div>
        <div class="footer-social-block">
          <h4>Social Cajasan</h4>
          <div class="footer-social-row">
            <a href="https://www.facebook.com/CajasanSantander/" target="_blank" rel="noopener" aria-label="Facebook Cajasan" title="Facebook">{fb}</a>
            <a href="https://www.instagram.com/cajasansantander/" target="_blank" rel="noopener" aria-label="Instagram Cajasan" title="Instagram">{ig}</a>
            <a href="https://www.youtube.com/c/Cajasanoficial/videos" target="_blank" rel="noopener" aria-label="YouTube Cajasan" title="YouTube">{yt}</a>
          </div>
        </div>
      </div>

      <div class="footer-col">
        <h4>Políticas</h4>
        <ul class="footer-links">
          <li><a href="https://clubacuarela.com/politica-ingreso-acuarela/" target="_blank" rel="noopener">Políticas de ingreso a la sede Acuarela</a></li>
          <li><a href="https://clubacuarela.com/politica-ingreso-mascotras-acuarela/" target="_blank" rel="noopener">Políticas de ingreso de mascotas</a></li>
          <li><a href="{p}contacto.html">Políticas de tratamiento de datos Hotel</a></li>
        </ul>
      </div>

      <div class="footer-col footer-contact-col">
        <h4>Contacto</h4>
        <p class="footer-address"><span class="ficon">{pin}</span><a href="https://maps.app.goo.gl/zAF6L7kZ2CQiyJxg9" target="_blank" rel="noopener">Km 38 vereda El verde, vía a Los Santos, Santander</a></p>
        <div class="footer-contact-group">
          <p class="fline ftitle"><span class="ficon">{bed}</span><strong>Reservas Hotel, Cabañas, Camping:</strong></p>
          <p class="fline"><span class="ficon">{phone}</span><a href="tel:+573160237777">316 023 77 77</a></p>
          <p class="fline"><span class="ficon">{user}</span>Nayra Vásquez</p>
          <p class="fline"><span class="ficon">{mail}</span><a href="mailto:analista.acuarela@cajasan.com">analista.acuarela@cajasan.com</a></p>
          <p class="fline"><span class="ficon">{globe}</span><a href="https://reservasenlinea.cajasan.com/" target="_blank" rel="noopener">Reservas en línea</a></p>
        </div>
        <div class="footer-contact-group">
          <p class="fline ftitle"><span class="ficon">{cal}</span><strong>Eventos y reuniones sociales:</strong></p>
          <p class="fline"><span class="ficon">{phone}</span><a href="tel:+573160237775">316 023 77 75</a></p>
          <p class="fline"><span class="ficon">{user}</span>Lizette Mantilla</p>
          <p class="fline"><span class="ficon">{mail}</span><a href="mailto:l.mantilla@cajasan.com">l.mantilla@cajasan.com</a></p>
        </div>
      </div>

      <div class="footer-col">
        <h4>Enlaces de interés</h4>
        <ul class="footer-links footer-interest">
          <li><a href="https://cajasan.com/sede-recreacional-mundo-guarigua" target="_blank" rel="noopener"><span class="ficon">{ext}</span>Sede Recreacional Mundo Guarigua</a></li>
          <li><a href="https://cajasan.com/topocoro" target="_blank" rel="noopener"><span class="ficon">{ext}</span>Sede recreacional Topocoro</a></li>
          <li><a href="https://cajasan.com/sede-recreacional-campoalegre" target="_blank" rel="noopener"><span class="ficon">{ext}</span>Sede Recreacional Campoalegre</a></li>
          <li><a href="https://cajasan.com/sede-recreacional-cayumba" target="_blank" rel="noopener"><span class="ficon">{ext}</span>Sede Recreacional Cayumba</a></li>
          <li><a href="https://cajasan.com/parque-cajasan-puerta-del-sol" target="_blank" rel="noopener"><span class="ficon">{ext}</span>Parque cajasan Puerta del Sol</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom-bar">
      <div class="container"><p>Diseño por Dpto Comunicaciones Cajasan - <a href="https://www.cajasan.com/" target="_blank" rel="noopener">www.cajasan.com</a></p></div>
    </div>
  </footer>
  <a class="wa-float" href="https://wa.me/573160237777?text=Hola%2C%20quiero%20informaci%C3%B3n%20sobre%20Acuarela%20Cajasan" aria-label="WhatsApp" title="Escríbenos por WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path fill="currentColor" d="M19.11 17.24c-.27-.14-1.6-.79-1.84-.88-.25-.09-.43-.14-.61.14-.18.27-.7.88-.86 1.06-.16.18-.32.2-.59.07-.27-.14-1.15-.42-2.19-1.35-.81-.72-1.36-1.61-1.52-1.88-.16-.27-.02-.42.12-.55.12-.12.27-.32.41-.48.14-.16.18-.27.27-.45.09-.18.05-.34-.02-.48-.07-.14-.61-1.48-.84-2.03-.22-.53-.45-.46-.61-.47l-.52-.01c-.18 0-.48.07-.73.34-.25.27-.95.93-.95 2.27s.98 2.63 1.11 2.81c.14.18 1.93 2.95 4.68 4.13.65.28 1.16.45 1.56.58.66.21 1.26.18 1.74.11.53-.08 1.6-.66 1.83-1.29.23-.63.23-1.18.16-1.29-.07-.11-.25-.18-.52-.32zM16.03 5.33c-5.88 0-10.66 4.77-10.66 10.64 0 1.88.49 3.71 1.43 5.33l-1.52 5.56 5.69-1.49a10.6 10.6 0 0 0 5.06 1.29h.01c5.88 0 10.66-4.78 10.66-10.65 0-2.84-1.11-5.52-3.12-7.53a10.58 10.58 0 0 0-7.55-3.15zm0 19.54h-.01a8.83 8.83 0 0 1-4.5-1.23l-.32-.19-3.38.89.9-3.29-.21-.34a8.84 8.84 0 0 1-1.36-4.74c0-4.88 3.98-8.86 8.89-8.86 2.37 0 4.6.93 6.28 2.61a8.81 8.81 0 0 1 2.6 6.27c0 4.89-3.99 8.88-8.89 8.88z"/></svg></a>
  <script src="{p}app.js"></script>'''

def replace_footer(path, root=False):
    s = path.read_text(encoding='utf-8')
    new = footer_html(root)
    # match from <footer ...> up to and including </footer> plus following wa-float and script if present in our pages
    # try to replace footer block and wa-float+script after it
    pattern = r'  <footer[\s\S]*?</footer>[\s\S]*?<script src="[^"]*app\.js"></script>'
    if not re.search(pattern, s):
        # try simpler
        pattern = r'<footer[\s\S]*?</footer>'
        if not re.search(pattern, s):
            return False
        s = re.sub(pattern, new.rsplit('\n  <a class="wa-float"',1)[0] + '\n  </footer>', s, count=1)
        path.write_text(s, encoding='utf-8')
        return True
    s = re.sub(pattern, new, s, count=1)
    path.write_text(s, encoding='utf-8')
    return True

count=0
for f in BASE.glob('*.html'):
    if replace_footer(f, root=True):
        count+=1
        print('ok', f.name)
for f in (BASE/'blog').glob('*.html'):
    if replace_footer(f, root=False):
        count+=1
        print('ok', f"blog/{f.name}")
print('total', count)
