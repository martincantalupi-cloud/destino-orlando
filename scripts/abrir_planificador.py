"""Abre el plan gratis (Martín, 8 dic: "dale"). Deshace lo de proximamente.py para el plan gratis;
el Pase sigue en Próximamente hasta que haya cobro con el Sí de Martín."""
import re, sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "web/index.html"); s = p.read_text(encoding="utf-8")
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (a[:80], c); s = s.replace(a, b)

# 1) #empezar: el formulario real vuelve a la vista
ini = s.index('<p class="eyebrow"><span class="sello-pronto">✨ Próximamente</span></p>')
fin = s.index('</form></div>', ini) + len('</form></div>')
bloque = s[ini:fin]
form = bloque[bloque.index('<form id="form-viaje"'):-len('</div>')]
s = s[:ini] + '''<p class="eyebrow">Mi viaje · gratis</p>
      <h1 id="paso-titulo">El viaje empieza en casa</h1>
      <p class="intro">Anoten cuántas personas viajan y cuántos días. Si todavía no eligieron las fechas, pueden empezar igual.</p>
      ''' + form + s[fin:]
rep('Guardar primer paso</button>', 'Armar mi plan ✨</button>')

# 2) Router: el planificador vuelve a sus vistas
rep('''  else if (h === "empezar" || h === "familia" || h === "mis-planes" || VISTAS_APP.includes(h)) vista = "empezar"; /* Próximamente */''',
'''  else if (h === "empezar") vista = "empezar";
  else if (h === "familia") vista = "familia";
  else if (VISTAS_APP.includes(h)) vista = "app";
  else if (h === "mis-planes") vista = "misplanes";''')
rep('empezar:"Próximamente: su plan gratis · Había una vez Orlando"', 'empezar:"Empezar mi plan gratis · Había una vez Orlando"')

# 3) Portada
rep('<a href="#empezar" class="ld-nav-cta">Avísenme ✨</a>', '<a href="#mis-planes" class="secundario">Mis planes</a>\n      <a href="#empezar" class="ld-nav-cta">Empezar gratis</a>')
rep('Quiero mi plan gratis <span aria-hidden="true">↗</span></a>', 'Empezar mi plan gratis <span aria-hidden="true">↗</span></a>', 2)
rep('\n          <span class="sello-pronto">Próximamente</span>', '')
rep('<li>✓ Abre muy pronto</li>', '<li>✓ Sin crear cuenta</li>')
rep('data-evento="cta-como">Quiero mi plan gratis', 'data-evento="cta-como">Empezar mi plan gratis')
rep('data-evento="cta-producto">Avísenme cuando abra', 'data-evento="cta-producto">Probarlo gratis')
rep('<span class="ld-sello ld-sello-gratis">GRATIS · PRÓXIMAMENTE</span>', '<span class="ld-sello ld-sello-gratis">GRATIS</span>')
rep('<a class="btn" href="#empezar">Avísenme cuando abra</a>', '<a class="btn" href="#empezar">Empezar gratis</a>')
p.write_text(s, encoding="utf-8"); print("OK")
