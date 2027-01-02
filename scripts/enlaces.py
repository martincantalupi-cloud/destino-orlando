import re, glob, os, sys, collections
os.chdir(sys.argv[1])
REGLAS = [
 (r"Prince Charming Regal Carrousel", "prince-charming-regal-carrousel"),
 (r"(?:The )?Barnstormer", "the-barnstormer-magic-kingdom"),
 (r"Tomorrowland Speedway", "tomorrowland-speedway"),
 (r"Buzz Lightyear(?:'s Space Ranger Spin)?", "buzz-lightyear-space-ranger-spin"),
 (r"Dumbo(?: the Flying Elephant)?", "dumbo-magic-kingdom"),
 (r"Monsters Unchained(?:: The Frankenstein Experiment)?", "monsters-unchained-frankenstein-experiment"),
 (r"Mine-Cart Madness", "mine-cart-madness"),
 (r"Gran Fiesta Tour(?: Starring The Three Caballeros)?", "gran-fiesta-tour-epcot"),
 (r"Haunted Mansion", "haunted-mansion-disney"),
 (r"Expedition Everest", "expedition-everest"),
 (r"Kilimanjaro Safaris", "kilimanjaro-safaris"),
 (r"Remy's Ratatouille Adventure", "remys-ratatouille-adventure"),
 (r"Toy Story Mania!?", "toy-story-mania"),
 (r"(?:The )?Incredible Hulk Coaster", "incredible-hulk-coaster"),
 (r"(?:Jurassic World )?VelociCoaster", "jurassic-world-velocicoaster"),
 (r"Hagrid's Magical Creatures Motorbike Adventure|Hagrid's", "hagrids-magical-creatures-motorbike-adventure"),
 (r"(?:Harry Potter and the )?Escape from Gringotts", "escape-from-gringotts"),
 (r"Mario Kart: Bowser's Challenge", "mario-kart-bowsers-challenge"),
 (r"Stardust Racers", "stardust-racers"),
 (r"(?:Harry Potter and the )?Battle at the Ministry", "battle-at-the-ministry"),
 (r"Guardians of the Galaxy: Cosmic Rewind|Cosmic Rewind", "guardians-of-the-galaxy-cosmic-rewind"),
 (r"(?:Star Wars: )?Rise of the Resistance", "rise-of-the-resistance"),
 (r"Slinky Dog Dash", "slinky-dog-dash"),
 (r"Tower of Terror", "tower-of-terror-disney"),
 (r"(?:Avatar )?Flight of Passage", "avatar-flight-of-passage"),
 (r"Frozen Ever After", "frozen-ever-after"),
 (r"Seven Dwarfs Mine Train", "seven-dwarfs-mine-train"),
 (r"Space Mountain", "space-mountain-disney"),
 (r"TRON Lightcycle ?/ ?Run|TRON Lightcycle", "tron-lightcycle-run"),
 (r"Big Thunder Mountain(?: Railroad)?", "big-thunder-mountain-railroad"),
 (r"Peter Pan's Flight", "peter-pans-flight"),
 (r"Tiana's Bayou Adventure", "tianas-bayou-adventure"),
 (r"Pirates of the Caribbean", "pirates-of-the-caribbean-disney"),
 (r"it's a small world", "its-a-small-world-disney"),
 (r"Jungle Cruise", "jungle-cruise-disney"),
 (r"Disney y Universal en el mismo viaje", "disney-y-universal-mismo-viaje"),
 (r"Mickey &amp; Minnie's Runaway Railway", "mickey-minnies-runaway-railway"),
 (r"Revenge of the Mummy", "revenge-of-the-mummy-universal"),
 (r"MEN IN BLACK Alien Attack", "men-in-black-alien-attack"),
 (r"The Simpsons Ride", "the-simpsons-ride-universal"),
 (r"Despicable Me Minion Mayhem|Minion Mayhem", "minion-mayhem-universal"),
 (r"The Amazing Adventures of Spider-Man", "amazing-adventures-of-spider-man"),
 (r"Soarin'(?: Across America| Around the World)?", "soarin-epcot"),
 (r"Mission: SPACE", "mission-space-epcot"),
 (r"Na'vi River Journey", "navi-river-journey"),
 (r"(?:Millennium Falcon: )?Smugglers Run", "millennium-falcon-smugglers-run"),
 (r"Star Tours(?: ?[–-] ?The Adventures Continue|: The Adventures Continue)?", "star-tours-hollywood-studios"),
 (r"Kali River Rapids", "kali-river-rapids"),
 (r"(?:Harry Potter and the )?Forbidden Journey", "harry-potter-forbidden-journey"),
 (r"Jurassic Park River Adventure", "jurassic-park-river-adventure"),
 (r"E\.T\. Adventure", "et-adventure-universal"),
 (r"(?:Skull Island: )?Reign of Kong", "skull-island-reign-of-kong"),
 (r"Hiccup's Wing Gliders", "hiccups-wing-gliders"),
 (r"Hogwarts Express", "hogwarts-express-universal"),
 (r"(?:Tomorrowland Transit Authority )?PeopleMover", "peoplemover-magic-kingdom"),
 (r"Festival of the Lion King", "festival-of-the-lion-king"),
 (r"Indiana Jones Epic Stunt Spectacular!?", "indiana-jones-stunt-spectacular"),
 (r"montañas rusas más rápidas", "montanas-rusas-mas-rapidas-orlando"),
 (r"(?:Popeye (?:&amp;|&) Bluto's )?Bilge-Rat Barges", "popeye-bilge-rat-barges"),
 (r"Race Through New York(?: Starring Jimmy Fallon)?", "race-through-new-york-jimmy-fallon"),
 (r"Curse of the Werewolf", "curse-of-the-werewolf-epic-universe"),
 (r"Living with the Land", "living-with-the-land-epcot"),
 (r"Alien Swirling Saucers", "alien-swirling-saucers"),
 (r"Spaceship Earth", "spaceship-earth-epcot"),
 (r"The American Adventure", "the-american-adventure-epcot"),
 (r"Test Track", "test-track-epcot"),
 (r"Doctor Doom's Fearfall|Doctor Doom’s Fearfall", "doctor-dooms-fearfall"),
 (r"Rider Switch|cambio de padres", "cambio-de-padres-rider-switch"),
 (r"Lightning Lane", "vale-la-pena-lightning-lane"),
 (r"alturas? mínimas?", "alturas-minimas-disney"),
 (r"Express (?:Pass|Unlimited)", "express-pass-universal-hoteles"),
 (r"Epic Universe", "epic-universe-guia-primera-visita"),
 (r"Islands of Adventure", "mejores-atracciones-islands-of-adventure"),
 (r"Universal Studios Florida", "mejores-atracciones-universal-studios-florida"),
 (r"Magic Kingdom", "mejores-atracciones-magic-kingdom"),
 (r"EPCOT", "mejores-atracciones-epcot"),
 (r"Hollywood Studios", "mejores-atracciones-hollywood-studios"),
 (r"Animal Kingdom", "mejores-atracciones-animal-kingdom"),
 (r"hoteles? de Disney", "dormir-dentro-o-fuera-de-disney"),
 (r"menos gente|multitudes", "cuando-hay-menos-gente-disney"),
 (r"cuántos días", "cuantos-dias-disney-universal"),
 (r"presupuesto", "cuanto-cuesta-disney-2027"),
 (r"propinas|impuestos", "gastos-ocultos-disney-orlando"),
 (r"abuelos", "abuelos-en-disney"),
 (r"bebés?", "centro-cuidado-bebes-disney"),
 (r"hablar inglés|sin inglés", "disney-sin-hablar-ingles"),
 (r"primera vez", "disney-world-primera-vez-guia-familias"),
 (r"recuerdos", "truco-recuerdos-disney"),
 (r"errores", "errores-primera-vez-disney"),
 (r"mochila", "que-llevar-mochila-disney-universal"),
 (r"cuánto se camina|kilómetros caminando", "cuanto-se-camina-disney"),
 (r"días? de lluvia|si llueve|cuando llueve", "lluvia-disney-universal-orlando"),
 (r"cuánto (?:dinero|plata) llevar|gasto por día", "cuanto-dinero-llevar-por-dia-disney"),
 (r"agentes? de viajes?", "agente-de-viajes-disney-o-solos"),
 (r"alquilar (?:un )?auto|traslado desde el aeropuerto|del aeropuerto (?:a|al) (?:Disney|hotel)", "auto-o-traslado-aeropuerto-orlando"),
]
MAX = 5
BLOQUE = re.compile(r"(<p>.*?</p>|<li>.*?</li>)", re.S)
total = collections.Counter()
for f in sorted(glob.glob("blog/*/index.html")):
    me = f.split("/")[1]
    s = open(f, encoding="utf-8").read()
    a, b = s.index('<div class="cuerpo">'), s.index('<aside class="lateral"')
    cuerpo = s[a:b]
    globals()["puestos"] = 0
    ya = set(re.findall(r'href="/blog/([^"/#]+)/?', cuerpo))
    # tope total por nota: cuenta los enlaces en contexto que ya tiene (antes de la caja final)
    antes_cta = cuerpo.split('<div class="cta">')[0]
    puestos = len(re.findall(r'href="/blog/[^"]+"', antes_cta))
    def en_bloque(m):
        global puestos
        blk = m.group(0)
        if puestos >= MAX or 'class="btn"' in blk: return blk
        partes = re.split(r"(<a\b.*?</a>|<[^>]+>)", blk, flags=re.S)
        for i, p in enumerate(partes):
            if puestos >= MAX: break
            if not p or p.startswith("<"): continue
            for rx, dest in REGLAS:
                if dest == me or dest in ya: continue
                mm = re.search(r"(?<![\wáéíóúñ])(" + rx + r")(?![\wáéíóúñ])", p)
                if mm:
                    p = p[:mm.start()] + f'<a href="/blog/{dest}/">{mm.group(1)}</a>' + p[mm.end():]
                    ya.add(dest); puestos += 1; total[dest] += 1
                    partes[i] = p
                    break  # un enlace por fragmento de texto
        return "".join(partes)
    # no tocar tablas ni el párrafo de fecha
    trozos = re.split(r"(<table.*?</table>)", cuerpo, flags=re.S)
    for k, t in enumerate(trozos):
        if not t.startswith("<table"):
            trozos[k] = BLOQUE.sub(en_bloque, t)
    nuevo = "".join(trozos)
    if nuevo != cuerpo:
        open(f, "w", encoding="utf-8").write(s[:a] + nuevo + s[b:])
    globals()["puestos"] = 0
print(sum(total.values()), "enlaces nuevos")
