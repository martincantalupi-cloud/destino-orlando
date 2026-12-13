"""Sitio multilenguaje: genera /pt/ y /en/ (portada, herramientas y tabla de atracciones),
y pone el selector de idioma y los hreflang en todas las páginas. Correr desde la raíz del repo, después de los
generadores en español: python3 scripts/i18n.py
Para sumar una página traducida: agregarla a MAPA (ruta en español -> {pt, en})."""
import re, json, pathlib, html as H

R = pathlib.Path(__file__).resolve().parent
W = R.parent / "web"
B = "https://habiaunavezorlando.com"
MODELO = (W / "blog/test-que-parque-es-tu-familia/index.html").read_text()
ESTILOS = "".join(re.findall(r"<style>.*?</style>", MODELO, re.S)[:2])

# ---------- equivalencias entre idiomas ----------
MAPA = {
    "/": {"pt": "/pt/", "en": "/en/"},
    "/herramientas/cuanto-cuesta-disney/": {"pt": "/pt/ferramentas/quanto-custa-disney/", "en": "/en/tools/disney-cost-calculator/"},
    "/herramientas/a-que-atracciones-llega-mi-hijo/": {"pt": "/pt/ferramentas/altura-minima-brinquedos/", "en": "/en/tools/ride-height-checker/"},
    "/blog/atracciones-disney-universal-orlando/": {"pt": "/pt/atracoes-disney-universal-orlando/", "en": "/en/orlando-rides-height-intensity/"},
}
NOMBRE = {"es": "Español", "pt": "Português", "en": "English"}

SEL_CSS = """<style>/* idiomas */
.idiomas{display:flex;gap:4px;align-items:center;font:700 13px Arial,Helvetica,sans-serif;margin-left:auto}
.idiomas a,.idiomas span{display:inline-flex;align-items:center;min-height:32px;padding:4px 9px;border-radius:999px;text-decoration:none;color:#27205F;border:1px solid #D8D1F0;background:#FFFCFA}
.idiomas span{background:#27205F;color:#FFF8EA;border-color:#27205F}
.ld-top .idiomas{margin-left:12px}
</style>"""

def equivalentes(ruta_es):
    m = MAPA.get(ruta_es, {})
    return {"es": ruta_es, "pt": m.get("pt"), "en": m.get("en")}

def selector(actual, eq):
    out = []
    for lg in ("es", "pt", "en"):
        dest = eq.get(lg) or {"es": "/", "pt": "/pt/", "en": "/en/"}[lg]
        if lg == actual:
            out.append(f'<span aria-current="true" lang="{lg}">{lg.upper()}</span>')
        else:
            out.append(f'<a href="{dest}" hreflang="{lg}" lang="{lg}" title="{NOMBRE[lg]}">{lg.upper()}</a>')
    return '<div class="idiomas" role="navigation" aria-label="Idioma / Language">' + "".join(out) + "</div>"

def hreflangs(eq):
    tags = [f'<link rel="alternate" hreflang="{ {"es":"es","pt":"pt","en":"en"}[lg] }" href="{B}{p}">' for lg, p in eq.items() if p]
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{B}{eq["es"]}">')
    return "".join(tags)

# ---------- plantilla para páginas en pt/en ----------
UI = {
 "pt": {"lang": "pt-BR", "locale": "pt_BR", "guias": "Guias (em espanhol)", "planes": "Planejador", "inicio": "Início",
        "pie": "Planejador independente. Sem afiliação com a Disney nem com a Universal.", "creditos": "Créditos das fotos"},
 "en": {"lang": "en", "locale": "en_US", "guias": "Guides (in Spanish)", "planes": "Planner", "inicio": "Home",
        "pie": "Independent planner. Not affiliated with Disney or Universal.", "creditos": "Photo credits"},
}
def pagina(lg, ruta, titulo, desc, h1, cuerpo, extra_css="", scripts="", ld=None, foto="cinderella-castle-january-2021.jpg"):
    u = UI[lg]; eq = {"es": None, "pt": None, "en": None}
    for es, m in MAPA.items():
        if m.get(lg) == ruta: eq = equivalentes(es)
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f"""<!doctype html><html lang="{u['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(titulo)}</title><meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1"><meta name="description" content="{H.escape(desc)}"><link rel="canonical" href="{B}{ruta}">
{hreflangs(eq) if eq['es'] else ''}<meta property="og:title" content="{H.escape(titulo)}"><meta property="og:description" content="{H.escape(desc)}"><meta property="og:url" content="{B}{ruta}"><meta property="og:type" content="website"><meta property="og:locale" content="{u['locale']}"><meta property="og:image" content="{B}/fotos/commons/{foto}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#27205F"><link rel="icon" href="/marca/favicon.svg" type="image/svg+xml">{lds}{ESTILOS}{SEL_CSS}{extra_css}</head><body>
<header class="top"><a href="/{lg}/" aria-label="Había una vez Orlando, {u['inicio']}"><img src="/marca/logo-principal.svg" alt="Había una vez Orlando" width="170" height="70"></a>
<nav aria-label="Menu"><a href="/{lg}/">{u['inicio']}</a><a href="/blog/" hreflang="es">{u['guias']}</a></nav>{selector(lg, eq if eq['es'] else {'es': '/', 'pt': '/pt/', 'en': '/en/'})}</header>
<main><div class="cuerpo" style="max-width:760px;margin:0 auto"><h1>{h1}</h1>
{cuerpo}</div></main>
<footer>{u['pie']} · <a href="/{lg}/">habiaunavezorlando.com</a> · <a href="/creditos/">{u['creditos']}</a></footer>{scripts}</body></html>"""

def escribir(ruta, txt):
    f = W / ruta.strip("/") / "index.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(txt)

# ---------- datos de las herramientas (los mismos que en español) ----------
src_alt = (R / "herramienta_alturas.py").read_text()
NS = {"__file__": str(R / "herramienta_alturas.py")}
exec(src_alt[:src_alt.index("\nURL = ")], NS)
DATA_ALT, PARQUES = NS["data"], NS["PARQUES"]
src_calc = (R / "calculadora_costo.py").read_text()
TABLAS = re.search(r"(var DIS=.*?;\nvar UNI=.*?;)", src_calc, re.S).group(1)
CALC_CSS = re.search(r'CSS_CALC = """(.*?)"""', src_calc, re.S).group(1)
ALT_CSS = re.search(r'CSS = """(.*?)"""', src_alt, re.S).group(1)

# ---------- textos ----------
T = {
"pt": {
 "home_t": "Había una vez Orlando: Disney e Universal Orlando em português",
 "home_d": "Calculadoras gratuitas para planejar a viagem a Disney e Universal Orlando: quanto custa e quais brinquedos as crianças podem ir pela altura.",
 "home_h1": "Era uma vez uma viagem a Orlando. <em>A de vocês.</em>",
 "home_body": """<p><strong>Somos uma equipe com centenas de visitas à Disney e à Universal, e montamos ferramentas gratuitas para que a família planeje a viagem sem se perder.</strong> O site nasceu em espanhol; aos poucos vamos traduzindo tudo para o português.</p>
<h2>Ferramentas gratuitas</h2>
<ul class="lista"><li class="card"><a href="/pt/ferramentas/quanto-custa-disney/"><img src="/fotos/commons/cinderella-castle-january-2021.jpg" alt="" loading="lazy" width="640" height="400"><span class="card-t">🧮 Quanto custa a Disney?</span></a><p>Ingressos, hotel, comida, filas rápidas, transporte e voos, para toda a família. Com o IOF de quem paga com cartão do Brasil.</p></li>
<li class="card"><a href="/pt/ferramentas/altura-minima-brinquedos/"><img src="/fotos/commons/slinky-dog-dash-sunset.jpg" alt="" loading="lazy" width="640" height="400"><span class="card-t">📏 Em quais brinquedos meu filho pode ir?</span></a><p>Coloquem a altura e vejam na hora os brinquedos da Disney e da Universal liberados e quantos centímetros faltam.</p></li>
<li class="card"><a href="/pt/atracoes-disney-universal-orlando/"><img src="/fotos/commons/stardust-racers-in-twilight.jpg" alt="" loading="lazy" width="640" height="400"><span class="card-t">🎢 As atrações de Orlando numa tabela</span></a><p>Altura mínima, intensidade e fila rápida das 23 atrações mais procuradas.</p></li></ul>
<h2>Em breve em português</h2><p>Os guias por parque, as alturas mínimas e o planejador dia a dia. Enquanto isso, estão todos em espanhol no <a href="/blog/" hreflang="es">nosso blog</a>.</p>""",
 # calculadora
 "c_ruta": "/pt/ferramentas/quanto-custa-disney/", "c_t": "Calculadora: quanto custa uma viagem à Disney?",
 "c_h1": "Quanto custa a Disney? A calculadora da viagem",
 "c_d": "Calculem quanto custa a viagem à Disney e à Universal em 2027: ingressos, hotel, comida, filas rápidas, transporte e voos, para toda a família.",
 "c_intro": "<p><strong>Coloquem quantos são, quantos dias de parque querem e onde vão dormir, e mostramos o valor da viagem com cada parte da conta.</strong> É a mesma conta que fazemos antes de cada viagem, com os preços de 2027 que a imprensa especializada publicou. Tudo em dólares.</p>",
 "paises": [("BR", "Brasil"), ("PT", "Portugal"), ("OT", "Outro país")],
 "s_desde": "De onde vocês viajam?", "s_pais": "País", "s_vuelo": "Voo ida e volta, por pessoa (USD)", "s_vuelo_ayuda": "Vocês colocam: muda muito com a data e a cidade de saída.",
 "s_quienes": "Quem vai?", "s_ad": "Adultos e crianças de 10 anos ou mais", "s_ch": "Crianças de 3 a 9 anos", "s_bb": "Menores de 3", "s_bb_ayuda": "Não pagam ingresso.",
 "s_dias": "Os dias", "s_dd": "Dias de parque na Disney", "s_du": "Dias de parque na Universal", "s_no": "Noites de hotel",
 "s_aloj": "Onde vão dormir?", "s_value": "Hotel econômico da Disney (Pop Century, All-Star, Art of Animation)", "s_value_ayuda": "Entre USD 150 e 320 por noite com impostos, conforme a data. Inclui o ônibus para os parques.",
 "s_otro": "Outro hotel, apartamento ou casa", "s_otro_ayuda": "Coloquem o preço por noite com impostos.", "s_noche": "Preço por noite com impostos (USD)",
 "s_mov": "Como vão se locomover?", "s_uber": "Sem carro", "s_uber_ayuda": "Uber do aeroporto ao hotel e volta: entre USD 35 e 65 cada trecho. Dentro da Disney, os ônibus do hotel. Até a Universal, Uber: calculamos como o do aeroporto, que é mais longe, então sobra.",
 "s_auto": "Carro alugado", "s_auto_ayuda": "Estacionamento dos parques: USD 35 por dia (grátis na Disney para quem dorme em hotel da Disney).", "s_auto_dia": "Aluguel do carro por dia, com seguro (USD)",
 "s_comida": "Comida e extras", "s_aj": "Balcões e lanches próprios", "s_aj_ayuda": "Uns USD 60 por adulto e 30 por criança, por dia.", "s_mesa": "Uma refeição em restaurante com mesa por dia", "s_mesa_ayuda": "Uns USD 100 por adulto e 45 por criança, por dia, com gorjeta.",
 "s_ll": "Dias com Lightning Lane Multi Pass", "s_ll_ayuda": "Entre USD 16 e 45 por pessoa e por dia, conforme o parque e a data.", "s_rec": "Limite para lembrancinhas, viagem toda (USD)",
 "s_total": "A viagem, estimada", "s_cuenta": "A conta, parte por parte", "s_que": "O quê", "s_desde2": "De", "s_hasta": "Até",
 "s_plan": "Ver os guias da viagem ✨", "s_plan_href": "/pt/", "s_comp": "Compartilhar esta conta",
 "js": {"ent_d": "Ingressos da Disney", "ent_u": "Ingressos da Universal", "dia": "dia", "dias": "dias", "hotel_d": "Hotel da Disney", "noches": "noites", "hab": "quartos",
        "aloj": "Hospedagem", "comida": "Comida", "ll": "Lightning Lane Multi Pass", "auto": "Carro e estacionamento", "tras": "Transporte (aeroporto", "tras_u": " e Universal", "rec": "Lembrancinhas (seu limite)",
        "vuelos": "Voos", "pasajes": "passagens", "total": "Total da viagem", "pp": "por pessoa", "unos": "Uns", "a": " a ",
        "sinvuelo": "Ainda sem voos: somem acima para ver a viagem completa. ", "nota": "A diferença entre o \\\"de\\\" e o \\\"até\\\" é, principalmente, a data: os mesmos dias custam muito menos em agosto que nas festas de fim de ano.",
        "copiado": "Pronto! Copiamos o link com a sua conta.", "share_t": "Quanto custa a Disney?", "share": "Nossa viagem a Orlando deu entre ", "share2": ". Façam a conta de vocês:"},
 "pais_nota": {"BR": "<strong>Do Brasil:</strong> nas compras com cartão no exterior (crédito, débito ou pré-pago) há IOF de 3,5%. Com esta conta, seriam entre USD {mi} e {ma} a mais. Comparem com uma conta global em dólar e perguntem ao banco qual câmbio usa.",
               "PT": "<strong>De Portugal:</strong> paguem em dólares e não aceitem a conversão para euros que alguns comércios e caixas eletrônicos oferecem: quase sempre sai mais cara. Perguntem ao banco a comissão por pagamentos noutra moeda.",
               "OT": "<strong>De outro país:</strong> perguntem ao banco quanto cobra por pagar em dólares no exterior e qual câmbio usa. Quando a maquininha oferecer cobrar na sua moeda, escolham dólares."},
 "c_como": """<h2 id="como">Como fazemos a conta</h2>
<p><strong>Ingressos da Disney.</strong> O preço por dia cai conforme somam dias. Um único dia vai de USD 119 a 219, conforme a data e o parque; com 5 dias fica entre USD 107 e 164 por dia, e com 7, entre 83 e 130. Crianças de 3 a 9 pagam uns USD 5 a menos por dia. São ingressos de um parque por dia, sem Park Hopper, e somamos o imposto da Flórida (entre 6,5% e 7,5%).</p>
<p><strong>Ingressos da Universal.</strong> Os de 3 dias para os três parques começam em USD 85 por dia em promoção e costumam ficar perto de USD 126 por dia com Park-to-Park. Para um único dia usamos o piso do Epic Universe, USD 139,99. Em datas de pico sai mais caro: por isso a parte alta da faixa deixa margem. Para 2, 4 e 5 dias estimamos com a mesma lógica.</p>
<p><strong>O que fica de fora:</strong> seguro viagem, chip ou eSIM, compras fora dos parques e taxas do seu banco.</p>""",
 "c_cierre": "<p>Para esta calculadora usamos os preços que a imprensa especializada acompanha de perto (WDWInfo, Disney Tourist Blog, Inside the Magic e o site da Universal) e o que aprendemos em mais de 10 anos e centenas de visitas aos parques. Os preços mudam: o valor final é o que o site oficial mostrar no dia da compra.</p>",
 # alturas
 "a_ruta": "/pt/ferramentas/altura-minima-brinquedos/", "a_t": "Altura mínima dos brinquedos da Disney e Universal: calculadora",
 "a_h1": "Em quais brinquedos meu filho pode ir? A calculadora de alturas",
 "a_d": "Coloquem a altura do seu filho e vejam em quais brinquedos da Disney e da Universal Orlando ele pode ir, quais faltam e quantos centímetros precisa.",
 "a_intro": "<p><strong>Mexam na barra até a altura do seu filho e vejam em quais brinquedos da Disney e da Universal ele pode ir, quais faltam e por quantos centímetros.</strong> Usamos as alturas mínimas oficiais de cada atração.</p>",
 "a_o": "Ou digitem a altura:", "a_disney": "Disney", "a_uni": "Universal", "a_parques": "Parques",
 "a_js": {"puede": "Pode ir em ", "de": " de ", "atr": " atrações", "pide": "pede ", "sin": "sem altura mínima ✓", "faltan": "faltam ", "con": "Com ", "mas": " cm a mais (", "suma": " cm) entra", "suman": " cm) entram ", "y": " e ", "masx": " mais", "todas": "Pode ir em todas: que nenhuma fique de fora!", "pulg": " polegadas"},
 "a_rs": "<p>Um irmão pode ir e o outro não? Disney e Universal têm troca de pais (Rider Switch / Child Swap): um adulto espera com o menor enquanto o resto vai, e depois trocam sem enfrentar a fila de novo.</p>",
 "a_cierre": "<p>As alturas são as oficiais da Disney e da Universal, cruzadas com o que aprendemos em centenas de visitas. As atrações mudam e algumas fecham para reforma: antes de viajar, deem uma última olhada no site oficial.</p>",
 # tabla
 "h_ruta": "/pt/atracoes-disney-universal-orlando/", "h_t": "Atrações da Disney e Universal Orlando: altura e filas",
 "h_h1": "As atrações da Disney e da Universal Orlando: altura mínima, intensidade e fila rápida",
 "h_d": "As atrações mais procuradas da Disney World e da Universal Orlando numa tabela: altura mínima, quanto assustam e como é a fila rápida.",
 "h_intro": "<p><strong>Estas são as atrações mais procuradas da Disney World e da Universal Orlando, com a altura mínima, a intensidade e o tipo de fila rápida.</strong> Para ver na hora em quais seu filho pode ir, usem a <a href=\"/pt/ferramentas/altura-minima-brinquedos/\">calculadora de alturas</a>.</p>",
 "h_cols": ("Atração", "Parque", "Altura mínima", "Intensidade", "Fila rápida"),
 "h_trad": {"Sin mínimo": "Sem mínimo", "Suave": "Suave", "Media": "Média", "Fuerte": "Forte", "Media a fuerte": "Média a forte",
            "Multi Pass": "Multi Pass", "Single Pass (aparte)": "Single Pass (pago à parte)", "Express": "Express", "Sin Express": "Sem Express", "Express de Epic (aparte)": "Express do Epic (pago à parte)"},
 "h_leer": """<h2>Como ler a fila rápida</h2><ul><li><strong>Multi Pass:</strong> entra no Lightning Lane Multi Pass da Disney, pago por pessoa e por dia.</li><li><strong>Single Pass:</strong> na Disney, as mais procuradas são pagas uma a uma e não entram no Multi Pass.</li><li><strong>Express:</strong> na Universal Studios e na Islands of Adventure aceita o Express, que vem grátis com três hotéis da Universal (Hard Rock, Portofino Bay e Royal Pacific).</li><li><strong>Express do Epic:</strong> no Epic Universe o Express é sempre comprado à parte, mesmo hospedado em hotel da Universal.</li></ul>
<p>A intensidade é o nosso resumo: suave é para todos, média tem quedas ou giros moderados, e forte é para quem busca adrenalina. Os guias detalhados de cada atração estão em espanhol, no link de cada nome.</p>""",
},
"en": {
 "home_t": "Había una vez Orlando: Disney World and Universal Orlando planning tools",
 "home_d": "Free tools to plan a Disney World and Universal Orlando trip: what it costs, and which rides your kids can go on by height.",
 "home_h1": "Once upon a time, a trip to Orlando. <em>Yours.</em>",
 "home_body": """<p><strong>We're a team with hundreds of visits to Disney and Universal, and we build free tools so families can plan their trip without getting lost.</strong> The site started in Spanish; we're translating it into English step by step.</p>
<h2>Free tools</h2>
<ul class="lista"><li class="card"><a href="/en/tools/disney-cost-calculator/"><img src="/fotos/commons/cinderella-castle-january-2021.jpg" alt="" loading="lazy" width="640" height="400"><span class="card-t">🧮 How much does Disney cost?</span></a><p>Tickets, hotel, food, Lightning Lane, transportation and flights for the whole family, with a low and a high estimate.</p></li>
<li class="card"><a href="/en/tools/ride-height-checker/"><img src="/fotos/commons/slinky-dog-dash-sunset.jpg" alt="" loading="lazy" width="640" height="400"><span class="card-t">📏 Which rides can my kid go on?</span></a><p>Enter their height and see which Disney and Universal rides they can do, and how many inches they're missing for the rest.</p></li>
<li class="card"><a href="/en/orlando-rides-height-intensity/"><img src="/fotos/commons/stardust-racers-in-twilight.jpg" alt="" loading="lazy" width="640" height="400"><span class="card-t">🎢 Orlando's top rides in one table</span></a><p>Height requirement, intensity and line-skipping option for the 23 most popular rides.</p></li></ul>
<h2>Coming soon in English</h2><p>Park guides, height requirements and the day-by-day planner. In the meantime, they're all in Spanish on <a href="/blog/" hreflang="es">our blog</a>.</p>""",
 "c_ruta": "/en/tools/disney-cost-calculator/", "c_t": "Disney World Cost Calculator 2027: what will your trip cost?",
 "c_h1": "How much does Disney cost? Your trip calculator",
 "c_d": "Work out what a 2027 Disney World and Universal Orlando trip costs: tickets, hotel, food, Lightning Lane, transportation and flights for the whole family.",
 "c_intro": "<p><strong>Enter who's going, how many park days you want and where you're staying, and we'll show you the cost of the trip, line by line.</strong> It's the same math we do before every trip, using the 2027 prices reported by the theme park press. Everything is in US dollars.</p>",
 "paises": [("US", "United States"), ("UK", "United Kingdom"), ("CA", "Canada"), ("OT", "Another country")],
 "s_desde": "Where are you traveling from?", "s_pais": "Country", "s_vuelo": "Round-trip flight, per person (USD)", "s_vuelo_ayuda": "You fill this in: it changes a lot by date and departure city.",
 "s_quienes": "Who's going?", "s_ad": "Adults and kids 10 and up", "s_ch": "Kids 3 to 9", "s_bb": "Under 3", "s_bb_ayuda": "Free park admission.",
 "s_dias": "Your days", "s_dd": "Disney park days", "s_du": "Universal park days", "s_no": "Hotel nights",
 "s_aloj": "Where are you staying?", "s_value": "Disney Value resort (Pop Century, All-Star, Art of Animation)", "s_value_ayuda": "USD 150 to 320 a night with tax, depending on the date. Includes buses to the parks.",
 "s_otro": "Another hotel, condo or house", "s_otro_ayuda": "Enter the nightly price with tax.", "s_noche": "Nightly price with tax (USD)",
 "s_mov": "How will you get around?", "s_uber": "No car", "s_uber_ayuda": "Uber between the airport and the hotel: USD 35 to 65 each way. Inside Disney, the resort buses. To Universal, Uber: we count it like the airport ride, which is longer, so there's margin.",
 "s_auto": "Rental car", "s_auto_ayuda": "Park parking: USD 35 a day (free at Disney if you stay at a Disney hotel).", "s_auto_dia": "Car rental per day, with insurance (USD)",
 "s_comida": "Food and extras", "s_aj": "Quick service and your own snacks", "s_aj_ayuda": "About USD 60 per adult and 30 per kid, per day.", "s_mesa": "One table-service meal a day", "s_mesa_ayuda": "About USD 100 per adult and 45 per kid, per day, with tip.",
 "s_ll": "Days with Lightning Lane Multi Pass", "s_ll_ayuda": "USD 16 to 45 per person per day, depending on park and date.", "s_rec": "Souvenir budget, whole trip (USD)",
 "s_total": "Your trip, estimated", "s_cuenta": "The math, line by line", "s_que": "Item", "s_desde2": "From", "s_hasta": "To",
 "s_plan": "See more free tools ✨", "s_plan_href": "/en/", "s_comp": "Share this estimate",
 "js": {"ent_d": "Disney tickets", "ent_u": "Universal tickets", "dia": "day", "dias": "days", "hotel_d": "Disney hotel", "noches": "nights", "hab": "rooms",
        "aloj": "Lodging", "comida": "Food", "ll": "Lightning Lane Multi Pass", "auto": "Car and parking", "tras": "Transfers (airport", "tras_u": " and Universal", "rec": "Souvenirs (your budget)",
        "vuelos": "Flights", "pasajes": "tickets", "total": "Trip total", "pp": "per person", "unos": "About", "a": " to ",
        "sinvuelo": "No flights yet: add them above to see the full trip. ", "nota": "The gap between \\\"from\\\" and \\\"to\\\" is mostly the date: the same days cost far less in August than over the holidays.",
        "copiado": "Done! We copied the link with your estimate.", "share_t": "How much does Disney cost?", "share": "Our Orlando trip came out between ", "share2": ". Do your own math:"},
 "pais_nota": {"US": "<strong>From the US:</strong> you're paying in your own currency, so there are no conversion fees. Check whether your credit card earns travel points and whether your hotel charges a daily resort fee.",
               "UK": "<strong>From the UK:</strong> pay in dollars and decline the conversion to pounds that some shops and ATMs offer: it's almost always more expensive. Ask your bank about its foreign transaction fee.",
               "CA": "<strong>From Canada:</strong> pay in US dollars and decline dynamic currency conversion. Ask your bank about its foreign transaction fee, or use a card without one.",
               "OT": "<strong>From another country:</strong> ask your bank what it charges for paying in US dollars abroad and which exchange rate it uses. When the card machine offers to charge in your currency, choose dollars."},
 "c_como": """<h2 id="como">How we do the math</h2>
<p><strong>Disney tickets.</strong> The price per day drops as you add days. A single day runs from USD 119 to 219 depending on date and park; with 5 days it's USD 107 to 164 a day, and with 7, USD 83 to 130. Kids 3 to 9 pay about USD 5 less per day. These are one-park-per-day tickets without Park Hopper, plus Florida sales tax (6.5% to 7.5%).</p>
<p><strong>Universal tickets.</strong> 3-day, 3-park tickets start at USD 85 a day on promotion and usually run close to USD 126 a day with Park-to-Park. For a single day we use the Epic Universe starting price, USD 139.99. Peak dates cost more, so the high end leaves room. For 2, 4 and 5 days we estimate with the same logic.</p>
<p><strong>Not included:</strong> travel insurance, phone data, shopping outside the parks and your bank's fees.</p>""",
 "c_cierre": "<p>For this calculator we used the prices tracked closely by WDWInfo, Disney Tourist Blog, Inside the Magic and Universal's own site, cross-checked with what we've learned over 10+ years and hundreds of park visits. Prices change: the final number is the one the official site shows on the day you buy.</p>",
 "a_ruta": "/en/tools/ride-height-checker/", "a_t": "Disney & Universal Ride Height Requirements: Checker",
 "a_h1": "Which rides can my kid go on? The height requirement checker",
 "a_d": "Enter your child's height and see which Disney World and Universal Orlando rides they can go on, which they can't yet, and how much they're missing.",
 "a_intro": "<p><strong>Slide the bar to your child's height and see which Disney and Universal rides they can go on, which they can't yet, and by how much.</strong> We use each ride's official minimum height.</p>",
 "a_o": "Or type the height:", "a_disney": "Disney", "a_uni": "Universal", "a_parques": "Parks",
 "a_js": {"puede": "Can ride ", "de": " of ", "atr": " attractions", "pide": "requires ", "sin": "no minimum ✓", "faltan": "needs ", "con": "With ", "mas": " cm more (", "suma": " cm) they add", "suman": " cm) they add ", "y": " and ", "masx": " more", "todas": "They can ride everything!", "pulg": " inches"},
 "a_rs": "<p>One sibling can ride and the other can't? Disney and Universal both offer Rider Switch (Child Swap): one adult waits with the younger child while the rest ride, then they swap without waiting in line again.</p>",
 "a_cierre": "<p>Heights are the official Disney and Universal requirements, cross-checked over hundreds of visits. Rides change and some close for refurbishment: give the official site a final look before you go.</p>",
 "h_ruta": "/en/orlando-rides-height-intensity/", "h_t": "Orlando's Top Rides: Height, Intensity and Line-Skipping",
 "h_h1": "Disney World and Universal Orlando's top rides: height requirement, intensity and line-skipping",
 "h_d": "The most popular Disney World and Universal Orlando rides in one table: minimum height, how intense they are and which line-skipping option they use.",
 "h_intro": "<p><strong>These are the most popular rides at Disney World and Universal Orlando, with minimum height, intensity and line-skipping option.</strong> To see instantly which ones your child can do, use the <a href=\"/en/tools/ride-height-checker/\">height checker</a>.</p>",
 "h_cols": ("Ride", "Park", "Minimum height", "Intensity", "Line-skipping"),
 "h_trad": {"Sin mínimo": "Any height", "Suave": "Mild", "Media": "Moderate", "Fuerte": "Intense", "Media a fuerte": "Moderate to intense",
            "Multi Pass": "Multi Pass", "Single Pass (aparte)": "Single Pass (paid separately)", "Express": "Express", "Sin Express": "No Express", "Express de Epic (aparte)": "Epic Express (paid separately)"},
 "h_leer": """<h2>Reading the line-skipping column</h2><ul><li><strong>Multi Pass:</strong> included in Disney's Lightning Lane Multi Pass, paid per person per day.</li><li><strong>Single Pass:</strong> at Disney, the most in-demand rides are paid one by one and aren't part of Multi Pass.</li><li><strong>Express:</strong> at Universal Studios and Islands of Adventure it accepts Express, which comes free with three Universal hotels (Hard Rock, Portofino Bay and Royal Pacific).</li><li><strong>Epic Express:</strong> at Epic Universe, Express is always bought separately, even if you stay at a Universal hotel.</li></ul>
<p>Intensity is our own summary: mild is for everyone, moderate has some drops or spins, and intense is for thrill-seekers. Each ride's detailed guide is in Spanish, linked from its name.</p>""",
}}

def cm_in(s):  # "97 cm" -> "97 cm (38 in)" para inglés
    m = re.match(r"(\d+) cm", s); return f"{m.group(1)} cm ({round(int(m.group(1))/2.54)} in)" if m else s

def calc(lg):
    t = T[lg]; j = t["js"]
    pais_opts = "".join(f'<option value="{k}">{v}</option>' for k, v in t["paises"])
    form = f"""<form id="calc" class="calc" novalidate>
<fieldset><legend>{t['s_desde']}</legend><div class="fila">
<label class="campo">{t['s_pais']}<select id="pais">{pais_opts}</select></label>
<label class="campo">{t['s_vuelo']}<input id="vuelo" type="number" min="0" step="10" inputmode="numeric" placeholder="900"><span>{t['s_vuelo_ayuda']}</span></label></div></fieldset>
<fieldset><legend>{t['s_quienes']}</legend><div class="fila">
<label class="campo">{t['s_ad']}<input id="adultos" type="number" min="1" max="12" value="2" inputmode="numeric"></label>
<label class="campo">{t['s_ch']}<input id="chicos" type="number" min="0" max="10" value="2" inputmode="numeric"></label>
<label class="campo">{t['s_bb']}<input id="bebes" type="number" min="0" max="6" value="0" inputmode="numeric"><span>{t['s_bb_ayuda']}</span></label></div></fieldset>
<fieldset><legend>{t['s_dias']}</legend><div class="fila">
<label class="campo">{t['s_dd']}<input id="ddisney" type="number" min="0" max="10" value="4" inputmode="numeric"></label>
<label class="campo">{t['s_du']}<input id="duniversal" type="number" min="0" max="5" value="2" inputmode="numeric"></label>
<label class="campo">{t['s_no']}<input id="noches" type="number" min="1" max="30" value="8" inputmode="numeric"></label></div></fieldset>
<fieldset><legend>{t['s_aloj']}</legend><div class="ops">
<label class="op"><input type="radio" name="aloj" value="value" checked><span>{t['s_value']}<small>{t['s_value_ayuda']}</small></span></label>
<label class="op"><input type="radio" name="aloj" value="otro"><span>{t['s_otro']}<small>{t['s_otro_ayuda']}</small></span></label></div>
<label class="campo oculto" id="caja-noche" style="margin-top:10px">{t['s_noche']}<input id="noche" type="number" min="0" step="5" inputmode="numeric" placeholder="140"></label></fieldset>
<fieldset><legend>{t['s_mov']}</legend><div class="ops">
<label class="op"><input type="radio" name="mov" value="uber" checked><span>{t['s_uber']}<small>{t['s_uber_ayuda']}</small></span></label>
<label class="op"><input type="radio" name="mov" value="auto"><span>{t['s_auto']}<small>{t['s_auto_ayuda']}</small></span></label></div>
<label class="campo oculto" id="caja-auto" style="margin-top:10px">{t['s_auto_dia']}<input id="auto" type="number" min="0" step="5" inputmode="numeric" placeholder="60"></label></fieldset>
<fieldset><legend>{t['s_comida']}</legend><div class="ops">
<label class="op"><input type="radio" name="comida" value="aj" checked><span>{t['s_aj']}<small>{t['s_aj_ayuda']}</small></span></label>
<label class="op"><input type="radio" name="comida" value="mesa"><span>{t['s_mesa']}<small>{t['s_mesa_ayuda']}</small></span></label></div>
<div class="fila" style="margin-top:12px"><label class="campo">{t['s_ll']}<input id="ll" type="number" min="0" max="10" value="2" inputmode="numeric"><span>{t['s_ll_ayuda']}</span></label>
<label class="campo">{t['s_rec']}<input id="recuerdos" type="number" min="0" step="10" value="200" inputmode="numeric"></label></div></fieldset>
<div class="total" aria-live="polite"><small>{t['s_total']}</small><b id="total-vivo">—</b><small id="pp-vivo"></small></div></form>
<section class="res" id="resultado" aria-labelledby="res-t"><h2 id="res-t">{t['s_cuenta']}</h2>
<table><thead><tr><th>{t['s_que']}</th><th class="n">{t['s_desde2']}</th><th class="n">{t['s_hasta']}</th></tr></thead><tbody id="tabla"></tbody></table>
<p class="nota" id="nota-dia"></p><div class="pais" id="nota-pais"></div>
<div class="res-botones"><a class="btn" href="{t['s_plan_href']}">{t['s_plan']}</a><button type="button" class="btn btn-borde" id="compartir">{t['s_comp']}</button></div><p class="estado-c" id="estado-c" aria-live="polite"></p></section>"""
    loc = "pt-BR" if lg == "pt" else "en-US"
    notas = json.dumps(t["pais_nota"], ensure_ascii=False)
    js = f"""<script>(function(){{
{TABLAS}
var TAX=[1.065,1.075],J={json.dumps(j, ensure_ascii=False)},NOT={notas};
var f=document.getElementById('calc'),$=function(i){{return document.getElementById(i)}};
function n(i,max){{var v=parseFloat($(i).value);if(isNaN(v)||v<0)v=0;if(max!=null&&v>max)v=max;return v}}
function radio(nm){{var x=f.querySelector('input[name='+nm+']:checked');return x?x.value:''}}
function usd(v){{return 'USD '+Math.round(v).toLocaleString('{loc}')}}
function dd_(k){{return k+' '+(k>1?J.dias:J.dia)}}
function calcular(){{
 var ad=Math.max(1,n('adultos',12)),ch=n('chicos',10),bb=n('bebes',6),pagan=ad+ch,todos=ad+ch+bb;
 var dd=Math.round(n('ddisney',10)),du=Math.round(n('duniversal',5)),no=Math.max(1,Math.round(n('noches',30))),dias=no+1;
 var aloj=radio('aloj'),mov=radio('mov'),com=radio('comida');
 $('caja-noche').classList.toggle('oculto',aloj!=='otro');$('caja-auto').classList.toggle('oculto',mov!=='auto');
 var L=[];
 if(dd>0){{var p=DIS[dd];L.push([J.ent_d+' ('+dd_(dd)+')',(ad*p[0]+ch*p[2])*dd*TAX[0],(ad*p[1]+ch*p[3])*dd*TAX[1]])}}
 if(du>0){{var u=UNI[du];L.push([J.ent_u+' ('+dd_(du)+')',pagan*u[0]*du*TAX[0],pagan*u[1]*du*TAX[1]])}}
 if(aloj==='value'){{var hab=Math.max(1,Math.ceil(todos/4));L.push([J.hotel_d+' ('+no+' '+J.noches+(hab>1?', '+hab+' '+J.hab:'')+')',150*no*hab,320*no*hab])}}
 else{{var pn=n('noche');L.push([J.aloj+' ('+no+' '+J.noches+')',pn*no,pn*no])}}
 var cA=com==='mesa'?100:60,cC=com==='mesa'?45:30;L.push([J.comida+' ('+dd_(dias)+')',(ad*cA+ch*cC)*dias,(ad*cA+ch*cC)*dias*1.15]);
 var ll=Math.min(Math.round(n('ll',10)),dd);if(ll>0)L.push([J.ll+' ('+dd_(ll)+')',pagan*16*ll*TAX[0],pagan*45*ll*TAX[1]]);
 if(mov==='auto'){{var ap=n('auto'),est=(aloj==='value'?0:dd*35)+du*35;L.push([J.auto,ap*dias+est,ap*dias+est])}}
 else{{L.push([J.tras+(du>0?J.tras_u:'')+')',70+du*70,130+du*130])}}
 var rec=n('recuerdos');if(rec>0)L.push([J.rec,rec,rec]);
 var vu=n('vuelo');if(vu>0)L.push([J.vuelos+' ('+pagan+' '+J.pasajes+')',vu*pagan,vu*pagan]);
 var mi=0,ma=0,h='';L.forEach(function(r){{mi+=r[1];ma+=r[2];h+='<tr><td>'+r[0]+'</td><td class="n">'+usd(r[1])+'</td><td class="n">'+usd(r[2])+'</td></tr>'}});
 h+='<tr class="suma"><td>'+J.total+'</td><td class="n">'+usd(mi)+'</td><td class="n">'+usd(ma)+'</td></tr>';$('tabla').innerHTML=h;
 $('total-vivo').textContent=Math.round(mi)===Math.round(ma)?usd(mi):usd(mi)+J.a+usd(ma).replace('USD ','');
 $('pp-vivo').textContent=J.unos+' '+usd(mi/todos)+J.a+usd(ma/todos).replace('USD ','')+' '+J.pp;
 $('nota-dia').textContent=(vu>0?'':J.sinvuelo)+J.nota;
 var pa=$('pais').value;$('nota-pais').innerHTML=(NOT[pa]||NOT.OT).replace('{{mi}}',Math.round(mi*.035).toLocaleString('{loc}')).replace('{{ma}}',Math.round(ma*.035).toLocaleString('{loc}'));
 return {{mi:mi,ma:ma,aloj:aloj,mov:mov,com:com}};
}}
var CAMPOS=['pais','vuelo','adultos','chicos','bebes','ddisney','duniversal','noches','noche','auto','ll','recuerdos'];
f.addEventListener('input',calcular);f.addEventListener('change',calcular);f.addEventListener('submit',function(e){{e.preventDefault()}});
try{{var q=new URLSearchParams(location.search);CAMPOS.forEach(function(c){{if(q.has(c))$(c).value=q.get(c)}});['aloj','mov','comida'].forEach(function(r){{if(q.has(r)){{var x=f.querySelector('input[name='+r+'][value="'+q.get(r)+'"]');if(x)x.checked=true}}}})}}catch(_){{}}
calcular();
$('compartir').addEventListener('click',function(){{var r=calcular(),q=new URLSearchParams();CAMPOS.forEach(function(c){{if($(c).value!=='')q.set(c,$(c).value)}});q.set('aloj',r.aloj);q.set('mov',r.mov);q.set('comida',r.com);
 var url=location.origin+location.pathname+'?'+q.toString(),tx=J.share+usd(r.mi)+J.a+usd(r.ma).replace('USD ','')+J.share2;
 if(navigator.share){{navigator.share({{title:J.share_t,text:tx,url:url}}).catch(function(){{}})}}
 else if(navigator.clipboard){{navigator.clipboard.writeText(tx+' '+url).then(function(){{$('estado-c').textContent=J.copiado}},function(){{$('estado-c').textContent=url}})}}else{{$('estado-c').textContent=url}}}});
}})();</script>"""
    # la nota de Brasil usa {mi}/{ma} del IOF; las demás no tienen marcadores
    cuerpo = t["c_intro"] + form + t["c_como"] + t["c_cierre"]
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": t["c_h1"], "description": t["c_d"], "url": B + t["c_ruta"],
           "inLanguage": UI[lg]["lang"], "applicationCategory": "TravelApplication", "operatingSystem": "Any",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": "Había una vez Orlando", "url": B}}]
    escribir(t["c_ruta"], pagina(lg, t["c_ruta"], t["c_t"], t["c_d"], t["c_h1"], cuerpo, extra_css=CALC_CSS, scripts=js, ld=ld))

def alturas(lg):
    t = T[lg]; j = t["a_js"]
    form = f"""<form class="alt" id="alt" novalidate onsubmit="return false"><div class="alt-medida"><b id="cm-ver">100 cm</b><span id="in-ver"></span></div>
<input type="range" id="cm" min="75" max="150" step="1" value="100" aria-label="cm">
<div class="alt-fila"><label>{t['a_o']} <input type="number" id="cm-num" min="60" max="200" value="100" inputmode="numeric"> cm</label></div>
<div class="chips" role="group" aria-label="{t['a_parques']}"><button type="button" class="chip" data-g="d" aria-pressed="true">{t['a_disney']}</button><button type="button" class="chip" data-g="u" aria-pressed="true">{t['a_uni']}</button></div></form>
<div class="resumen" aria-live="polite"><p><b id="res-n"></b></p><p class="prox" id="res-prox"></p></div><div id="lista"></div>"""
    js = f"""<script>(function(){{
var P={json.dumps(PARQUES, ensure_ascii=False)},D={json.dumps(DATA_ALT, ensure_ascii=False)},J={json.dumps(j, ensure_ascii=False)};
var r=document.getElementById('cm'),nu=document.getElementById('cm-num'),grupos={{d:true,u:true}};
function esc(s){{return s.replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
function pinta(cm){{
 document.getElementById('cm-ver').textContent=cm+' cm';document.getElementById('in-ver').textContent=Math.round(cm/2.54)+J.pulg;
 var vis=D.filter(function(a){{return (a.p<4&&grupos.d)||(a.p>=4&&grupos.u)}}),si=vis.filter(function(a){{return a.cm<=cm}}),h='';
 P.forEach(function(pq,i){{var l=vis.filter(function(a){{return a.p===i}});if(!l.length)return;
  l.sort(function(a,b){{return (a.cm<=cm)===(b.cm<=cm)?a.cm-b.cm||a.n.localeCompare(b.n):(a.cm<=cm?-1:1)}});
  var ok=l.filter(function(a){{return a.cm<=cm}}).length;
  h+='<section class="grupo"><h3>'+pq+' <small style="font-size:.6em;color:var(--muted)">'+ok+J.de+l.length+'</small></h3><ul class="lst">'+l.map(function(a){{var s=a.cm<=cm;
   return '<li class="'+(s?'si':'no')+'"><span>'+esc(a.n.replace(' (manejar)',''))+'</span><small>'+(s?(a.cm?J.pide+a.cm+' cm ✓':J.sin):J.faltan+(a.cm-cm)+' cm')+'</small></li>'}}).join('')+'</ul></section>'}});
 document.getElementById('lista').innerHTML=h;
 document.getElementById('res-n').textContent=J.puede+si.length+J.de+vis.length+J.atr;
 var falt=vis.filter(function(a){{return a.cm>cm}}).map(function(a){{return a.cm}}).sort(function(a,b){{return a-b}}),px='';
 if(falt.length){{var sig=falt[0],nv=vis.filter(function(a){{return a.cm===sig}});px=J.con+(sig-cm)+J.mas+sig+(nv.length>1?J.suman:J.suma+' ')+nv.slice(0,3).map(function(a){{return a.n}}).join(', ')+(nv.length>3?J.y+(nv.length-3)+J.masx:'')+'.'}}
 else px=J.todas;
 document.getElementById('res-prox').textContent=px;try{{history.replaceState(null,'','?cm='+cm)}}catch(_){{}}
}}
function set(v){{v=Math.max(60,Math.min(200,Math.round(+v||0)));r.value=Math.max(75,Math.min(150,v));nu.value=v;pinta(v)}}
r.addEventListener('input',function(){{set(r.value)}});nu.addEventListener('input',function(){{if(nu.value!=='')set(nu.value)}});
document.querySelectorAll('.chip').forEach(function(b){{b.addEventListener('click',function(){{var g=b.dataset.g,on=b.getAttribute('aria-pressed')!=='true';
 if(!on&&!grupos[g==='d'?'u':'d'])return;grupos[g]=on;b.setAttribute('aria-pressed',on);pinta(+nu.value)}})}});
var m=/[?&]cm=(\\d+)/.exec(location.search);set(m?m[1]:100);
}})();</script>"""
    cuerpo = t["a_intro"] + form + t["a_rs"] + t["a_cierre"]
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": t["a_h1"], "description": t["a_d"], "url": B + t["a_ruta"],
           "inLanguage": UI[lg]["lang"], "applicationCategory": "TravelApplication", "operatingSystem": "Any",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": "Había una vez Orlando", "url": B}}]
    escribir(t["a_ruta"], pagina(lg, t["a_ruta"], t["a_t"], t["a_d"], t["a_h1"], cuerpo, extra_css=ALT_CSS, scripts=js, ld=ld, foto="slinky-dog-dash-sunset.jpg"))

def tabla(lg):
    t = T[lg]
    src = (W / "blog/atracciones-disney-universal-orlando/index.html").read_text()
    filas = re.findall(r'<tr><td><a href="(/blog/[^"]+/)">([^<]+)</a></td><td>([^<]+)</td><td>([^<]+)</td><td>([^<]+)</td><td>([^<]+)</td></tr>', src)
    tr = t["h_trad"]
    def alt(a): a = tr.get(a, a); return cm_in(a) if lg == "en" else a
    body = "".join(f'<tr><td><a href="{u}" hreflang="es">{n}</a></td><td>{p}</td><td>{alt(a)}</td><td>{tr.get(i, i)}</td><td>{tr.get(fr, fr)}</td></tr>' for u, n, p, a, i, fr in filas)
    c = t["h_cols"]
    tab = f"<table><thead><tr>{''.join(f'<th>{x}</th>' for x in c)}</tr></thead><tbody>{body}</tbody></table>"
    escribir(t["h_ruta"], pagina(lg, t["h_ruta"], t["h_t"], t["h_d"], t["h_h1"], t["h_intro"] + tab + t["h_leer"]))
    return len(filas)

def home(lg):
    t = T[lg]
    gs = [json.loads(g.read_text()) for g in GUIAS if g.parent.name == lg]
    extra = ""
    if gs:
        tit = {"pt": "Guias em português", "en": "Guides in English"}[lg]
        extra = f"<h2>{tit}</h2><ul>" + "".join(f'<li><a href="{d["ruta"]}">{d["h1"]}</a></li>' for d in gs) + "</ul>"
    body = t["home_body"].replace("<h2>Em breve", extra + "<h2>Em breve").replace("<h2>Coming soon", extra + "<h2>Coming soon")
    escribir(f"/{lg}/", pagina(lg, f"/{lg}/", t["home_t"], t["home_d"], t["home_h1"], body))

# ---------- guías traducidas: scripts/guias_i18n/<lg>/<slug>.json ----------
GUIAS = sorted((R / "guias_i18n").glob("*/*.json"))
for g in GUIAS:
    d = json.loads(g.read_text()); MAPA.setdefault(d["es"], {})[g.parent.name] = d["ruta"]

def guia(g):
    d = json.loads(g.read_text()); lg = g.parent.name
    cuerpo = (g.with_suffix(".html")).read_text()
    faq = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in d["faq"])
    titulo_faq = {"pt": "Perguntas frequentes", "en": "FAQ"}[lg]
    meta = {"pt": "Atualizado em 13 de dezembro de 2026", "en": "Updated December 13, 2026"}[lg]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": d["h1"], "description": d["desc"], "inLanguage": UI[lg]["lang"],
           "datePublished": "2026-12-13", "dateModified": "2026-12-13", "image": f"{B}/fotos/commons/{d['foto']}",
           "author": {"@type": "Organization", "name": "Había una vez Orlando", "url": B}, "publisher": {"@type": "Organization", "name": "Había una vez Orlando", "url": B},
           "mainEntityOfPage": B + d["ruta"]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in d["faq"]]}]
    html = f'<p class="meta">{meta}</p>' + cuerpo + f'<h2 id="faq">{titulo_faq}</h2>' + faq
    escribir(d["ruta"], pagina(lg, d["ruta"], d["titulo"], d["desc"], d["h1"], html, ld=ld, foto=d["foto"]))

# ---------- selector y hreflang en las páginas en español ----------
def marcar_espanol():
    n = 0
    for f in W.rglob("index.html"):
        rel = "/" + str(f.parent.relative_to(W)).replace("\\", "/") + "/"
        rel = "/" if rel == "/./" else rel
        if rel.startswith(("/pt/", "/en/", "/redes/")): continue
        s = f.read_text()
        s = re.sub(r'<style>/\* idiomas \*/.*?</style>', "", s, flags=re.S)
        s = re.sub(r'\s*<div class="idiomas".*?</div>', "", s, flags=re.S)
        s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', "", s)
        eq = equivalentes(rel)
        sel = selector("es", eq)
        if '<header class="ld-top">' in s:
            s = re.sub(r'(<header class="ld-top">.*?</nav>)\s*</header>', lambda m: m.group(1) + "\n    " + sel + "\n  </header>", s, count=1, flags=re.S)
        elif '<header class="top">' in s:
            s = re.sub(r'(<header class="top">.*?</nav>)', lambda m: m.group(1) + sel, s, count=1, flags=re.S)
        else:
            continue
        extra = SEL_CSS + (hreflangs(eq) if (eq["pt"] or eq["en"]) else "")
        s = s.replace("</head>", extra + "</head>", 1)
        f.write_text(s); n += 1
    return n

def sitemap():
    sm = (W / "sitemap.xml").read_text()
    urls = ["/pt/", "/en/"] + [m[lg] for m in MAPA.values() for lg in ("pt", "en") if m.get(lg) and m[lg] not in ("/pt/", "/en/")]
    for u in urls:
        if f"<loc>{B}{u}</loc>" not in sm:
            sm = sm.replace("</urlset>", f"  <url><loc>{B}{u}</loc><lastmod>2026-12-13</lastmod></url>\n</urlset>")
    (W / "sitemap.xml").write_text(sm)

if __name__ == "__main__":
    for lg in ("pt", "en"):
        home(lg); calc(lg); alturas(lg); k = tabla(lg)
    for g in GUIAS: guia(g)
    print("guías traducidas:", len(GUIAS))
    print("páginas pt/en listas; filas de la tabla:", k)
    print("selector en", marcar_espanol(), "páginas en español")
    sitemap(); print("sitemap ok")
