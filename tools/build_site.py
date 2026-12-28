"""Build the whole site: index.html and one work-<slug>.html per project.

Run from the repo root:  python tools/build_site.py
Every text is a pair (english, spanish). Long product cases live in build_cases.py (CASES);
the projects, their order, color and idea live here in SITE.
"""
import html
import json
from pathlib import Path

from PIL import Image

from build_cases import CASES as OLD

ROOT = Path(__file__).resolve().parent.parent
URL = "https://felipe-portfolio-chi.vercel.app"
MAIL = "pipe.ceballos17@gmail.com"

DISC = {
    "product": ("Product", "Producto"),
    "brand": ("Brand and strategy", "Marca y estrategia"),
    "web": ("Web", "Web"),
    "3d": ("3D and material", "3D y material"),
    "photo": ("Photography", "Fotografía"),
}

old = {c["slug"]: c for c in OLD}
webs = {g["title"][0]: g for g in old["webs"]["galleries"]}
CONCEPT = ("Concept", "Concepto")
CLASS = ("Class project", "Proyecto de clase")
SITEKIND = ("Website", "Sitio web")


def landing(name):
    g = dict(webs[name])
    g["title"] = ("The full site", "El sitio completo")
    g["desc"] = None
    return g


SITE = [
    dict(slug="croudy", bg="#0481f4", ink="#fff", disc=["product", "brand", "web"], size=12,
         kind=("My company", "Mi empresa"),
         line=("A platform where brands pay creators for short videos", "Una plataforma donde las marcas les pagan a creadores por videos cortos"),
         idea=("The brand pays only for the videos it approves.", "La marca paga solo los videos que aprueba."),
         lead=("Brands set a budget, creators record short videos, and the brand approves each one before paying. I founded Croudy, and I designed and built all of it: the brand, the website, the brand portal and the app.",
               "Las marcas ponen un presupuesto, los creadores graban videos cortos y la marca aprueba cada uno antes de pagar. Fundé Croudy, y diseñé y construí todo: la marca, el sitio, el portal de marcas y la app."),
         meta=[
             (("Role", "Rol"), ("Founder, designer, developer", "Fundador, diseñador, desarrollador")),
             (("What I made", "Qué hice"), ("Brand, website, brand portal, iOS and Android app", "Marca, sitio, portal de marcas, app para iOS y Android")),
             (("Built with", "Hecho con"), ("Figma, Claude, Next.js, Expo, Supabase", "Figma, Claude, Next.js, Expo, Supabase")),
             (("Status", "Estado"), ("Website and portal live, app in testing", "Sitio y portal en vivo, app en pruebas")),
         ],
         problem=("Word of mouth moved to TikTok and Reels, but brands still run it by hand: looking for creators, chasing them on WhatsApp, reviewing every cut and paying from a spreadsheet.",
                  "El voz a voz se mudó a TikTok y Reels, pero las marcas lo siguen manejando a mano: buscar creadores, perseguirlos por WhatsApp, revisar cada corte y pagar desde una hoja de cálculo."),
         decisions=[
             (("The waiting problem", "El problema de la espera"), ("A creator posts today and gets paid for the views more than a week later. That gap is where people quit. The home screen, the morning report and the streak fill it with real news: views, clicks and money on the way.",
                                                                   "Un creador publica hoy y cobra las vistas más de una semana después. En ese vacío la gente se va. El inicio, el reporte de la mañana y la racha lo llenan con noticias reales: vistas, clics y plata en camino.")),
             (("Levels by views, not followers", "Niveles por vistas, no por seguidores"), ("Someone with 300 followers can make the best video of the month. Levels count the views of approved videos, so a new account can reach Pro.",
                                                                                         "Alguien con 300 seguidores puede hacer el mejor video del mes. Los niveles cuentan las vistas de los videos aprobados, así una cuenta nueva puede llegar a Pro.")),
             (("Views don't always sell", "Las vistas no siempre venden"), ("Each creator gets a code and a link. The brand sees who brought results, which is often not the video with the most views.",
                                                                      "Cada creador tiene un código y un link. La marca ve quién trajo resultados, y muchas veces no es el video con más vistas.")),
             (("No middleman", "Sin intermediarios"), ("Brands open the campaign, pick creators and approve videos on their own. It has to work without a team behind every campaign.",
                                                      "Las marcas abren la campaña, eligen creadores y aprueban videos por su cuenta. Tiene que funcionar sin un equipo detrás de cada campaña.")),
         ],
         galleries=[
             dict(title=("The creator's day", "El día del creador"), desc=("What to record today, how the month is going and what happened overnight. The numbers on every screen are examples.", "Qué grabar hoy, cómo va el mes y qué pasó en la noche. Los números de las pantallas son de ejemplo."), kind="phones", imgs=["croudy/v3/hoy", "croudy/v3/reporte", "croudy/v3/numeros", "croudy/v3/video"]),
             dict(title=("Reasons to come back", "Razones para volver"), desc=("Every reward is tied to approved videos and real views. There are no points for opening the app.", "Cada premio depende de videos aprobados y vistas reales. No hay puntos por abrir la app."), kind="phones", imgs=["croudy/v3/racha", "croudy/v3/nivel", "croudy/v3/pro", "croudy/v3/misiones"]),
             dict(title=("Starting out", "El comienzo"), desc=("Sign-up asks how much you want to earn and answers with a plan. Each campaign shows the pay before anything else.", "El registro pregunta cuánto quieres ganar y responde con un plan. Cada campaña muestra el pago antes que todo lo demás."), kind="phones", imgs=["croudy/v3/donde", "croudy/v3/meta", "croudy/v3/resultados", "croudy/v3/perfil"]),
             dict(title=("Paying for results", "Pagar por resultados"), desc=("The next step for the brand portal, designed in Figma: choose a goal, decide how it's measured and see which creator brought each install.", "El siguiente paso del portal de marcas, diseñado en Figma: elegir una meta, decidir cómo se mide y ver qué creador trajo cada instalación."), kind="row", imgs=["croudy/v3/portal-resultados"]),
             dict(title=None, desc=None, kind="row", imgs=["croudy/v3/portal-meta", "croudy/v3/portal-medir"]),
             dict(title=("Website for brands", "Sitio para marcas"), desc=None, kind="landing", imgs=["croudy/v3/web-marcas-d", "croudy/v3/web-marcas-m"], link="https://getcroudy.com"),
             dict(title=("Website for creators", "Sitio para creadores"), desc=None, kind="landing", imgs=["croudy/v3/web-creadores-d", "croudy/v3/web-creadores-m"], link="https://getcroudy.com/creators"),
         ],
         live="https://getcroudy.com",
         media=("phones", ["croudy/v3/hoy", "croudy/v3/reporte", "croudy/v3/numeros", "croudy/v3/racha"])),
    dict(slug="nick", title="Nick Havana", bg="#eae3d7", ink="#231e1b", disc=["brand", "web"], size=12,
         kind=("Class project for a real bar, team of five", "Proyecto de clase para un bar real, equipo de cinco"),
         line=("Rebrand of Bogotá's original karaoke bar", "Rebranding del karaoke original de Bogotá"),
         idea=("The gap isn't in the product. It's in the wait.", "La brecha no está en el producto. Está en la espera."),
         lead=("A rebrand for a karaoke bar that has been open since 2002. We did the research, the strategy and the identity as a team of five. I designed and built the website and the online brand manual.",
               "El rebranding de un bar de karaoke que existe desde 2002. Hicimos la investigación, la estrategia y la identidad entre cinco. Yo diseñé y construí el sitio web y el manual de marca en línea."),
         strategy=[
             (("Research", "Investigación"), ("We interviewed the owner, sent a questionnaire and read the bar's public reviews. People love the place. Their main complaint is going home without having sung.",
                                              "Entrevistamos al dueño, enviamos un cuestionario y leímos las reseñas públicas del bar. A la gente le encanta el lugar. Su queja principal es irse sin haber cantado.")),
             (("Audience", "Audiencia"), ("Groups of 4 to 10 and couples over 25 who come to celebrate sitting down: birthdays, farewells, heartbreak.",
                                          "Grupos de 4 a 10 y parejas mayores de 25 que vienen a celebrar sentados: cumpleaños, despedidas, despecho.")),
             (("Position", "Posición"), ("Newer bars hand out microphones or rent private booths. Nick has one stage, and the whole bar is the audience and the choir. The line became “Una tarima. Todo el bar.” (One stage. The whole bar.)",
                                         "Los bares nuevos reparten micrófonos o alquilan cabinas. Nick tiene una sola tarima, y todo el bar es público y coro. De ahí salió la frase “Una tarima. Todo el bar.”")),
             (("Experience", "Experiencia"), ("If the wait is the problem, the brand has to show it. Each table has a code to request a song, and the request goes straight to the DJ.",
                                              "Si el problema es la espera, la marca tiene que mostrarla. Cada mesa tiene un código para pedir la canción, y el pedido le llega al DJ.")),
             (("Identity", "Identidad"), ("We kept the oval people already knew and redrew the name as an autograph, because here anyone can be an artist for a while. The N ends in a microphone.",
                                          "Conservamos el óvalo que la gente ya conocía y volvimos el nombre un autógrafo, porque aquí cualquiera puede ser artista por un rato. La N termina en un micrófono.")),
         ],
         galleries=[
             dict(title=("Identity on the table", "La identidad en la mesa"), desc=None, kind="phones", imgs=["v3/nick-menu-bebidas-0", "v3/nick-menu-bebidas-3", "v3/nick-menu-comida-0", "v3/nick-menu-comida-1"]),
             dict(title=None, desc=None, kind="row", imgs=["v3/nick-portavasos-0", "v3/nick-redes-grid", "v3/nick-portavasos-1"]),
             dict(title=("Brand manual", "Manual de marca"), desc=("Research, strategy, voice, identity and uses, in one page the bar can open on a phone.", "Investigación, estrategia, voz, identidad y usos, en una página que el bar puede abrir desde el celular."), kind="row", imgs=["v3/nick-manual-0", "v3/nick-manual-4"], link="https://nick-havana.vercel.app/marca/"),
             dict(title=("Website", "Sitio web"), desc=("The room is dark, a light turns on over the microphone, and the night starts.", "La sala está a oscuras, se prende una luz sobre el micrófono y empieza la noche."), kind="row", imgs=["v3/nick-0", "v3/nick-5"]),
             landing("Nick Havana"),
         ],
         live="https://nick-havana.vercel.app",
         media=("trio", ["v3/nick-menu-bebidas-0", "v3/nick-redes-grid", "v3/nick-menu-comida-0"])),
    dict(slug="band", title="Tracking band", title_es="Banda de seguimiento", bg="#e9e9e9", ink="#111", disc=["3d", "product"], size=12,
         kind=("Personal project", "Proyecto personal"),
         line=("A wearable modelled in Blender, four times", "Un wearable modelado en Blender, cuatro veces"),
         idea=("Four versions, from a strap to a cord.", "Cuatro versiones, de una correa a un cordón."),
         lead=("A concept for a screenless tracking band. I modelled it in Blender with Python scripts written together with Claude, so every measure is a number I can change and render again.",
               "Un concepto de banda de seguimiento sin pantalla. La modelé en Blender con scripts de Python escritos junto con Claude, así cada medida es un número que puedo cambiar y volver a renderizar."),
         galleries=[
             dict(title=("1. The strap", "1. La correa"), desc=("A 22 mm woven strap, a module 6.5 mm thick and one line of light instead of a screen.", "Una correa tejida de 22 mm, un módulo de 6,5 mm y una línea de luz en vez de pantalla."), kind="row", imgs=["v3/band-detail", "v3/band-side", "v3/band-back"]),
             dict(title=("2. The abacus", "2. El ábaco"), desc=("Cylinders in graduated sizes on a thin strap. It had character, and it was too much for something you wear every day.", "Cilindros de distintos tamaños sobre una correa delgada. Tenía carácter, y era demasiado para algo de todos los días."), kind="row", imgs=["v3/band-v2", "v3/band-v2-front"]),
             dict(title=("3. The rod", "3. La vara"), desc=("The same idea with a single cylinder.", "La misma idea con un solo cilindro."), kind="row", imgs=["v3/band-v3-side", "v3/band-v3"]),
             dict(title=("4. The cord", "4. El cordón"), desc=("A round cord, a straight matte body and a small rod on the side. This is the one I kept.", "Un cordón redondo, un cuerpo recto mate y una varilla pequeña al lado. Esta es la que se quedó."), kind="row", imgs=["v3/band-v4", "v3/band-v4-detail"]),
         ],
         media=("bleed", ["v3/band-hero"])),
    dict(slug="oam", title="Oficina de Asuntos Mágicos", short="OAM", bg="#4b243b", ink="#f0d9a7", disc=["brand", "web"], size=6,
         kind=CLASS,
         line=("An office of magic that takes itself seriously", "Una oficina de magia que se toma en serio"),
         idea=("To preserve isn't to store. It's to share.", "Preservar no significa guardar. Significa compartir."),
         lead=("A public office for magical traditions, set in the world of Shrek. Another team in class wrote the brand, my team made its brandbook, and I designed and built this website.",
               "Una entidad pública para las tradiciones mágicas, en el universo de Shrek. Otro equipo de la clase escribió la marca, mi equipo hizo el manual y yo diseñé y construí este sitio."),
         strategy=[
             (("Concept", "Concepto"), ("Enchanted bureaucracy: a very serious institution for a kingdom where nothing is quite normal.", "Burocracia encantada: una institución muy seria para un reino donde nada es completamente normal.")),
             (("Personality", "Personalidad"), ("Mostly jester, part friend. The jokes come from the paperwork, never from making fun of the office.", "Sobre todo bufón, en parte amigo. El humor sale de los trámites, nunca de burlarse de la oficina.")),
             (("Purpose", "Propósito"), ("No magical tradition should disappear for lack of someone to share it with.", "Que ninguna tradición mágica desaparezca por falta de alguien con quien compartirla.")),
             (("On the site", "En el sitio"), ("You take a number, go to a window, open drawers and register a tradition. The visitor does the paperwork, so the concept doesn't need explaining.", "Tomas un turno, vas a una ventanilla, abres cajones y registras una tradición. El visitante hace el trámite, así no hay que explicar el concepto.")),
         ],
         galleries=[
             dict(title=None, desc=None, kind="row", imgs=["v3/oam-0", "v3/oam-1"]),
             dict(title=None, desc=None, kind="row", imgs=["v3/oam-4", "v3/oam-5"]),
             landing("Oficina de Asuntos Mágicos"),
         ],
         live="https://oficina-asuntos-magicos.vercel.app",
         media=("site", ["v3/oam-0"])),
    dict(slug="biobricks", title="Biobricks", bg="#ffe15a", ink="#2e3324", disc=["brand", "3d"], size=6,
         kind=("Class project, team of seven", "Proyecto de clase, equipo de siete"),
         line=("Bricks made by hand from earth and algae", "Ladrillos de tierra y alga hechos a mano"),
         idea=("It started as something nobody wanted.", "Empezó como algo que nadie quería."),
         lead=("ALIS, in Mexico, cleans industrial water with microalgae. What's left over has no use. As a team of seven we turned it into a brick, and then into a brand and a story an architect would care about.",
               "ALIS, en México, limpia agua industrial con microalgas. Lo que sobra no tiene uso. Entre siete lo convertimos en un ladrillo, y después en una marca y una historia que le importe a un arquitecto."),
         strategy=[
             (("What we tried", "Qué probamos"), ("Cement with algae swelled as it dried. In fired clay the algae made no difference. Pressed earth needed no kiln, and the block with the most algae barely cracked.", "El cemento con alga se expandió al secar. En arcilla quemada el alga no hacía diferencia. La tierra prensada no necesitó horno, y el bloque con más alga casi no se agrietó.")),
             (("Who it's for", "Para quién"), ("Architecture firms working on sustainable projects. They already design with brick, and we give them one with a story.", "Firmas de arquitectura con proyectos sostenibles. Ya diseñan con ladrillo, y nosotros les damos uno con historia.")),
             (("What we sell", "Qué vendemos"), ("Texture and origin. It goes over a wall that already exists, and no two are the same.", "Textura y origen. Se pega sobre un muro que ya existe, y no hay dos iguales.")),
         ],
         galleries=[
             dict(title=("Three paths, one choice", "Tres caminos, una elección"), desc=None, kind="row", imgs=["v3/bio-caminos"]),
             dict(title=("From sketch to press", "Del boceto a la prensa"), desc=None, kind="row", imgs=["v3/bio-bocetos", "v3/bio-mano"]),
             dict(title=("The material", "El material"), desc=None, kind="row", imgs=["v3/bio-textura"]),
             dict(title=None, desc=None, kind="row", imgs=["v3/bio-fachada", "v3/bio-musgo"]),
         ],
         media=("site", ["v3/bio-portada"])),
    dict(slug="refruto", title="Refruto", bg="#b95638", ink="#fff", disc=["brand", "3d"], size=12,
         kind=("Class project, made in a group", "Proyecto de clase, hecho en grupo"),
         line=("A tea bag made of fruit peel", "Una bolsa de té hecha de cáscara de fruta"),
         idea=("The packaging is the food.", "El empaque es el alimento."),
         lead=("Fruit peel becomes a thin sheet that works as a tea bag. You pour hot water, it gives colour and flavour, and what's left is eaten or composted. We did the research, the material tests, the brand and the business model.",
               "La cáscara de fruta se vuelve una lámina delgada que sirve de bolsa de té. Echas agua caliente, suelta color y sabor, y lo que queda se come o se composta. Hicimos la investigación, las pruebas de material, la marca y el modelo de negocio."),
         strategy=[
             (("The problem", "El problema"), ("Colombia loses or wastes 6.1 million tonnes of fruit and vegetables a year, according to its planning department. Peel is part of that, with its pectin, fibre and flavour still in it.",
              "Colombia pierde o desperdicia 6,1 millones de toneladas de frutas y verduras al año, según el DNP. La cáscara es parte de eso, todavía con su pectina, su fibra y su sabor.")),
             (("The decision", "La decisión"), ("NakedPak already makes edible films from algae. Refruto uses the pectin of the fruit itself, so the wrapper and what it wraps are the same material.",
              "NakedPak ya hace películas comestibles con algas. Refruto usa la pectina de la misma fruta, así el empaque y lo que envuelve son el mismo material.")),
             (("What the material said", "Lo que dijo el material"), ("Strawberry and grape dry stiff and crack, so they became a snack or a topping. Blueberry stays flexible and folds, so it became the bag.",
              "La fresa y la uva se secan rígidas y se craquelan, así que quedaron como snack o topping. El arándano queda flexible y se deja doblar, así que quedó como bolsa.")),
             (("Who it's for", "Para quién"), ("People who drink tea every day and read labels, and specialty cafés, where the pour is part of what they sell.",
              "Gente que toma té todos los días y lee etiquetas, y cafés de especialidad, donde servir es parte de lo que venden.")),
             (("The model", "El modelo"), ("The plan: juice makers and markets give the peel, and income comes from boxes for people and contracts with cafés and hotels.",
              "El plan: las jugueras y las plazas dan la cáscara, y el ingreso viene de cajas para personas y contratos con cafés y hoteles.")),
         ],
         galleries=[
             dict(title=("Kitchen tests", "Pruebas en la cocina"), desc=("Peel is crushed, spread thin and dried until it can be lifted as a sheet.", "La cáscara se tritura, se extiende delgada y se seca hasta que se puede levantar como lámina."), kind="row", imgs=["v3/refruto-table", "v3/refruto-sheet"]),
             dict(title=("Strawberry and grape", "Fresa y uva"), desc=("Dry, they break into pieces. Useful, but not as a bag.", "Secas se parten en pedazos. Sirven, pero no como bolsa."), kind="row", imgs=["v3/refruto-strawberry", "v3/refruto-grape"]),
             dict(title=("The pour", "El servido"), desc=("The sheet sits on the glass with the dried flowers inside. Hot water goes through it and takes the colour.", "La lámina va sobre el vaso con las flores secas adentro. El agua caliente la atraviesa y toma el color."), kind="row", imgs=["v3/refruto-dry", "v3/refruto-kettle", "v3/refruto-glass"]),
             dict(title=("The packaging", "El empaque"), desc=("My design, laid out to print, cut and fold: a sleeve about the Magdalena river and a small round box for each fruit, with its own colour.", "Diseño mío, armado para imprimir, cortar y doblar: un sobre dedicado al río Magdalena y una cajita redonda por fruta, cada una con su color."), kind="grid2", imgs=["v3/refruto-pack-rust", "v3/refruto-pack-green", "v3/refruto-pack-fruits", "v3/refruto-pack-strips"]),
             dict(title=("From the presentations", "De las presentaciones"), desc=("The proof that it works, the system around it, three ways to close it, and the brand: one word and a green dot. Slides are in Spanish.", "La prueba de que funciona, el sistema alrededor, tres formas de cerrarla y la marca: una palabra y un punto verde."), kind="grid2", imgs=["v3/refruto-slide-viable", "v3/refruto-slide-system", "v3/refruto-slide-shapes", "v3/refruto-logo-a"]),
         ],
         media=("trio", ["v3/refruto-sheet", "v3/refruto-pour", "v3/refruto-glass"])),
    dict(slug="snipo", bg="#dcdcda", ink="#111", disc=["product", "brand", "web"], size=6,
         kind=("My product, in development", "Mi producto, en desarrollo"),
         line=("A video editor for content creators", "Un editor de video para creadores de contenido"),
         idea=("Edit the words and the video follows.", "Editas las palabras y el video te sigue."),
         media=("phones", ["snipo/wf-cuts", "snipo/app2/videos"])),
    dict(slug="comped", bg="#f95200", ink="#0b0b0c", disc=["product", "brand", "web"], size=6, kind=CONCEPT,
         line=("Post a story from your table, get a dish on the house", "Publica una historia desde tu mesa y el plato va por la casa"),
         idea=("The best influencers are already sitting at the table.", "Los mejores influencers ya están sentados a la mesa."),
         media=("phones", ["comped/c13", "comped/c08"])),
    dict(slug="kipu", bg="#775ceb", ink="#fff", disc=["product", "brand", "web"], size=12, kind=CONCEPT,
         line=("A savings app and card for teenagers", "Una app de ahorro y tarjeta para adolescentes"),
         idea=("A goal before an account.", "Una meta antes que una cuenta."),
         media=("phones", ["kipu/k06", "kipu/k16", "kipu/k01", "kipu/k11"])),
    dict(slug="morris", title="Felipe Morris", bg="#262625", ink="#f7f6f2", disc=["web"], size=6, kind=SITEKIND,
         line=("A writer, his first book and the rivers in it", "Un escritor, su primer libro y los ríos que cuenta"),
         idea=("The author first, then the book.", "Primero el autor, después el libro."),
         lead=("The site of a Colombian writer and his first book of river chronicles, in Spanish, English and French. The drawings are by Matador, who illustrated the book.",
               "El sitio de un escritor colombiano y su primer libro de crónicas de ríos, en español, inglés y francés. Los dibujos son de Matador, que ilustró el libro."),
         galleries=[
             dict(title=None, desc=None, kind="row", imgs=["v3/morris-0", "v3/morris-4"]),
             dict(title=None, desc=None, kind="row", imgs=["v3/morris-2", "v3/morris-5"]),
             landing("Felipe Morris"),
         ],
         live="https://felipe-morris.vercel.app", media=("site", ["v3/morris-0"])),
    dict(slug="eira", title="Eira Barre", bg="#75614f", ink="#fff", disc=["web"], size=6, kind=SITEKIND,
         line=("A barre studio in Cali", "Un estudio de barre en Cali"),
         idea=("Show the studio first. Booking is one tap away.", "Primero se ve el estudio. Reservar queda a un toque."),
         lead=webs["Eira Barre"]["desc"],
         galleries=[dict(title=None, desc=None, kind="row", imgs=["v3/eira-0", "v3/eira-1"]), landing("Eira Barre")],
         live="https://eirabarre.com", media=("site", ["v3/eira-0"])),
    dict(slug="f3li", title="F3LI", bg="#fc4fba", ink="#0a0a0a", disc=["web"], size=12, kind=SITEKIND,
         line=("A photographer's private sale, as a virtual gallery", "La venta privada de un fotógrafo, como galería virtual"),
         idea=("See the photo framed before you ask for it.", "Ver la foto enmarcada antes de pedirla."),
         lead=("F3LI is the name Felipe Morris uses as a photographer. I designed and built this site from his PDF catalogue, in Spanish and English. The photos, the logo and the drawings are his.",
               "F3LI es el nombre de Felipe Morris como fotógrafo. Diseñé y construí este sitio a partir de su catálogo en PDF, en español e inglés. Las fotos, el logo y los dibujos son de él."),
         galleries=[
             dict(title=("The entrance", "La entrada"), desc=("The staircase of type moves when you touch it. Further down, the photos rise at three speeds around the logo.", "La escalera de letras se mueve al tocarla. Más abajo, las fotos suben a tres velocidades alrededor del logo."), kind="row", imgs=["v3/f3li-0", "v3/f3li-1"]),
             dict(title=("The gallery", "La galería"), desc=("39 photos, each with its reference number. In the virtual gallery you open one, change the frame and order it.", "39 fotos, cada una con su número de referencia. En la galería virtual abres una, cambias el marco y la pides."), kind="row", imgs=["v3/f3li-2", "v3/f3li-3"]),
             dict(title=("The full site", "El sitio completo"), desc=None, kind="landing", imgs=["webs/f3li-web-full", "webs/f3li-web-mobile"], link="https://f3li.vercel.app"),
         ],
         live="https://f3li.vercel.app", media=("trio", ["v3/f3li-foto-1", "v3/f3li-0", "v3/f3li-foto-2"])),
    dict(slug="gotafria", title="Gota Fría", bg="#1d241c", ink="#f4f4f2", disc=["brand"], size=12,
         kind=("Class project, 2024", "Proyecto de clase, 2024"),
         line=("A mezcal brand with a twist", "Una marca de mezcal con un toque distinto"),
         idea=("The F is the nose. The drop is the tear.", "La F es la nariz. La gota es la lágrima."),
         lead=("Gota Fría means cold drop. It's a mezcal brand I made for Universos Visuales, a class at Universidad de los Andes: the name, the mark, the lettering, the label and the poster.",
               "Una marca de mezcal que hice para Universos Visuales, una clase de la Universidad de los Andes: el nombre, el símbolo, la letra, la etiqueta y el póster."),
         strategy=[
             (("The mark", "El símbolo"), ("A few brush strokes make a face with its eyes closed. The nose is also the F of Fría, and a single drop falls from one eye. It's the name, drawn.",
              "Unos pocos trazos hacen una cara con los ojos cerrados. La nariz también es la F de Fría, y de un ojo cae una sola gota. Es el nombre, dibujado.")),
             (("The lettering", "La letra"), ("The first label used heavy, chipped letters that fought with the face. The final one has a line close to the weight of the drawing, with a cross inside the O.",
              "La primera etiqueta tenía letras pesadas, como talladas, que peleaban con la cara. La final tiene un trazo de peso parecido al del dibujo, con una cruz dentro de la O.")),
             (("The label", "La etiqueta"), ("One ink on white. The face takes half of it, so it's what you see first on a shelf. The line under the name, gota por gota, means drop by drop.",
              "Una tinta sobre blanco. La cara ocupa la mitad, así que es lo primero que se ve en un estante. Debajo del nombre dice: gota por gota.")),
         ],
         galleries=[
             dict(title=("From sketch to mark", "Del boceto al símbolo"), desc=("In the first drawing the nose was only a line.", "En el primer dibujo la nariz era solo una línea."), kind="row", imgs=["v3/gota-boceto", "v3/gota-marca"]),
             dict(title=("First label, final label", "Primera etiqueta, etiqueta final"), desc=None, kind="row", imgs=["v3/gota-etiqueta-1", "v3/gota-etiqueta-2"]),
             dict(title=("The pattern", "El patrón"), desc=("The same face, eight times around a circle, and repeated.", "La misma cara, ocho veces en círculo, y repetida."), kind="row", imgs=["v3/gota-rueda", "v3/gota-patron"]),
             dict(title=("The poster", "El póster"), desc=None, kind="row", imgs=["v3/gota-foto"]),
         ],
         media=("trio", ["v3/gota-etiqueta-2", "v3/gota-botella", "v3/gota-marca"])),
    dict(slug="peek", bg="#ffffff", ink="#0a0a0a", disc=["product", "brand"], size=6, kind=CONCEPT,
         line=("One photo a day, for close friends", "Una foto al día, para amigos cercanos"),
         idea=("A calendar, not a feed.", "Un calendario, no un feed."),
         media=("phones", ["peek/p14", "peek/p11"])),
    dict(slug="glubuddy", bg="#0d46f1", ink="#fff", disc=["product"], size=6, kind=CLASS,
         line=("Glucose tracking for young people with diabetes", "Seguimiento de glucosa para jóvenes con diabetes"),
         idea=("A companion that shows how your glucose is doing.", "Un compañero que muestra cómo va tu glucosa."),
         media=("phones", ["glubuddy-home", "glubuddy-logros"])),
    dict(slug="film", title="San Francisco, one roll", title_es="San Francisco, un rollo", bg="#aebac2", ink="#0e0e0e", disc=["photo"], size=12,
         kind=("Photography", "Fotografía"),
         line=("35 mm film, one trip", "Película de 35 mm, un viaje"),
         idea=("You understand a trip later, when the roll comes back.", "Un viaje se entiende después, cuando vuelve el rollo."),
         lead=("The first days were all fog and we barely saw the bridge. On the last day the sky opened. I found out what I had when the film was developed.",
               "Los primeros días fueron pura niebla y casi no vimos el puente. El último día se abrió el cielo. Supe qué tenía cuando revelaron el rollo."),
         galleries=[
             dict(title=None, desc=None, kind="row", imgs=["v3/film-09", "v3/film-10"], note=("fog.", "niebla.")),
             dict(title=None, desc=None, kind="row", imgs=["v3/film-14", "v3/film-08"], note=("home, sort of.", "casa, más o menos.")),
             dict(title=None, desc=None, kind="row", imgs=["v3/film-24"], note=("then, sun.", "y luego, sol.")),
         ],
         media=("bleed", ["v3/film-24"])),
]
for p in SITE:
    if p["slug"] in old:
        for k in ("title", "lead", "meta", "problem", "decisions", "galleries", "live"):
            if k in old[p["slug"]]:
                p.setdefault(k, old[p["slug"]][k])

# The moving shelf on the first screen: (image, project, css kind)
SHELF = [("kipu/k01", "kipu", "phone"), ("v3/nick-0", "nick", "wide"), ("v3/band-v4", "band", "wide"), ("comped/c01", "comped", "phone"), ("v3/refruto-logo", "refruto", "wide"),
         ("v3/film-24", "film", "photo"), ("v3/oam-0", "oam", "wide"), ("croudy/v3/reporte", "croudy", "phone"), ("v3/bio-portada", "biobricks", "wide"),
         ("peek/p14", "peek", "phone"), ("v3/gota-foto", "gotafria", "tall"), ("v3/morris-4", "morris", "wide"), ("snipo/wf-cuts", "snipo", "phone")]


# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


def t(tag, pair, cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} data-es="{esc(pair[1])}">{esc(pair[0])}</{tag}>'


def img(path, cls="", eager=False, alt=""):
    for ext in (".webp", ".png"):
        f = ROOT / "assets" / (path + ext)
        if f.exists():
            w, h = Image.open(f).size
            cls = " ".join(filter(None, [cls, "tall" if w / h < .85 else ""]))
            c = f' class="{cls}"' if cls else ""
            load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
            return f'<img{c} src="assets/{path}{ext}" width="{w}" height="{h}" alt="{esc(alt)}"{load} style="--r:{w / h:.4f}">'
    raise FileNotFoundError(path)


def flat(path):  # the trimmed copy of a Glubuddy screen
    name = path.split("/")[-1]
    return f"v3/glu-{name}" if (ROOT / "assets/v3" / f"glu-{name}.webp").exists() else path


def iphone(path, eager=False, alt="", scroll=False):
    """A screen inside an iPhone. Screens without their own status bar move down and get one."""
    path = flat(path)
    f = next(ROOT / "assets" / (path + e) for e in (".webp", ".png") if (ROOT / "assets" / (path + e)).exists())
    im = Image.open(f).convert("RGB")
    w, h = im.size
    bare = scroll or "/app2/" in path or "/glu-" in path or "nick-menu" in path or path.endswith("-phone")
    style, cls = "", "iphone"
    if bare:
        r, g, b = im.getpixel((w // 2, 3))
        ink = "#fff" if r * .3 + g * .59 + b * .11 < 140 else "#111"
        style, cls = f' style="--sb:rgb({r},{g},{b});--si:{ink}"', cls + " iphone--bar"
        if scroll or w / h < .455:
            cls += " iphone--scroll"
    pic = img(path, eager=eager, alt=alt)
    tab = ' tabindex="0" role="region" aria-label="Phone screen"' if "scroll" in cls and scroll else ""
    return f'<span class="{cls}"{style}><span class="iphone__screen"><span class="iphone__in"{tab}>{pic}</span></span></span>'


def names(p):
    return (p["title"], p.get("title_es", p["title"]))


ARROW = '<svg class="arrow" viewBox="0 0 120 74"><path d="M4 9c38-7 74-5 77 5 3 11-58 9-55 20 3 9 45 2 74 27M82 62l20 1-3-20"/></svg>'

# drawn over the About photo (same 1200x811 frame): the arrow points at Felipe
DOODLE = '<svg class="doodle" viewBox="0 0 1200 811" aria-hidden="true"><text x="846" y="222" transform="rotate(-8 846 222)">Feli</text><path pathLength="1" d="M944 252C912 306 872 346 812 378"/><path pathLength="1" d="M822 338C818 354 812 368 800 384C820 386 838 390 856 398"/></svg>'

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.2v13.6L19 12z"/></svg>'
CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'

# the short film: a silent loop over the first screen, full size and with sound when opened
FILM = (f'<button class="film" type="button" aria-haspopup="dialog" aria-label="Watch my work in 21 seconds">'
        f'<video muted loop playsinline preload="none" poster="assets/film/poster.jpg" data-src="assets/film/loop.mp4" width="640" height="360" tabindex="-1" aria-hidden="true"></video>'
        f'<span class="film__cta">{PLAY}{t("span", ("Watch with sound", "Ver con sonido"))}</span></button>')
FILM_BOX = (f'<dialog class="cine" id="cine" aria-label="Felipe Ceballos, short film"><button class="cine__x" type="button" aria-label="Close">{CLOSE}</button>'
            f'<video controls playsinline preload="none" poster="assets/film/poster.jpg" src="assets/film/film.mp4" width="1920" height="1080"></video></dialog>')

# Motion: the two films, right after the first screen. (slug, title, line, note, seconds)
MOTION = [
    ("canonical", ("Canonical", "Canonical"), ("Concept", "Concepto"),
     ("A concept film I made for the brand on my own initiative. It takes one of their use cases, testing campaign posters with Gen Z before launch. The results shown are illustrative.",
      "Un video concepto que hice para la marca por iniciativa propia. Toma uno de sus casos de uso, probar afiches de campaña con la Gen Z antes de lanzar. Los resultados que se ven son ilustrativos.")),
    ("peek", ("Peek", "Peek"), ("My app concept", "Mi concepto de app"),
     ("A photo a day with your friends, and a printed book at the end of the year.",
      "Una foto al día con tus amigos, y un libro impreso al final del año.")),
]


def motion():
    out = []
    for slug, name, tag, line in MOTION:
        v = f"assets/motion/{slug}"
        out.append(f'<article class="reel"><button class="reel__play" type="button" aria-haspopup="dialog" aria-label="{esc(name[0])}, watch with sound" data-film="{v}.mp4" data-poster="{v}.jpg">'
                   f'<video muted loop playsinline preload="none" poster="{v}.jpg" data-src="{v}-loop.mp4" width="1280" height="720" tabindex="-1" aria-hidden="true"></video>'
                   f'<span class="film__cta">{PLAY}{t("span", ("Watch with sound", "Ver con sonido"))}</span></button>'
                   f'<div class="reel__text"><h3>{t("span", name)} {t("span", tag, "reel__tag")}</h3>{t("p", line)}</div></article>')
    return f'<section class="motion" id="motion">{t("h2", ("Motion", "Motion"))}<div class="motion__row">{"".join(out)}</div></section>'


EYE = '''<svg class="eye" viewBox="0 0 56.4 46.5" aria-hidden="true"><g fill="currentColor"><path d="M56.3946 19.9946C56.3946 31.0374 43.7703 10.1933 28.1973 10.1933C12.6244 10.1933 0 31.0374 0 19.9946C0 8.95191 12.6244 0 28.1973 0C43.7703 0 56.3946 8.95191 56.3946 19.9946Z"/><path d="M0 26.448C0 15.4052 12.6244 36.2493 28.1973 36.2493C43.7703 36.2493 56.3946 15.4052 56.3946 26.448C56.3946 37.4907 43.7703 46.4426 28.1973 46.4426C12.6244 46.4426 0 37.4907 0 26.448Z"/><ellipse class="eye__pupil" cx="28.1973" cy="23.2" rx="10.9656" ry="8.29333"/></g></svg>'''


def media(p, eager=False):
    kind, imgs = p["media"]
    inner = "".join((iphone if kind == "phones" or "nick-menu" in i else img)(i, eager=eager) for i in imgs)
    # on a phone, a website is shown as its phone version when there is one
    small = f'v3/{p["slug"]}-phone'
    if kind == "site" and (ROOT / "assets" / (small + ".webp")).exists():
        kind += " media--swap"
        inner += iphone(small, eager=eager)
    return f'<div class="media media--{kind}" aria-hidden="true">{inner}</div>'


def panel(p):
    n = names(p)
    return (f'<a class="panel panel--{p["size"]}" href="work-{p["slug"]}.html" data-disc="{" ".join(p["disc"])}" '
            f'style="--bg:{p["bg"]};--ink:{p["ink"]};view-transition-name:p-{p["slug"]}">'
            f'<span class="panel__text">{t("strong", n, "panel__name")}{t("span", p["line"], "panel__line")}{t("span", p["kind"], "panel__kind")}</span>'
            f'{media(p)}</a>')


def page(title, desc, body, og, cls=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{URL}/{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e0e0e">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/special-gothic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
</head>
<body class="{cls}">
<a class="skip" href="#main" data-es="Ir al contenido">Skip to content</a>
<header class="nav" id="nav">
<a class="nav__logo" href="index.html" aria-label="Felipe Ceballos">{EYE}<span>Felipe Ceballos</span></a>
<nav aria-label="Main">{t("a", ("Work", "Trabajo"), "nav__work", ' href="index.html#work"')}<a href="factory/index.html">Factory</a>{t("a", ("About", "Sobre mí"), "nav__about", ' href="index.html#about"')}{t("a", ("Let's talk", "Hablemos"), "nav__talk", ' href="#contact"')}
<button class="nav__lang" type="button" aria-label="Cambiar a español">ES</button></nav>
</header>
<main id="main">
{body}
</main>
<footer class="foot" id="contact">
{t("h2", ("Let's talk.", "Hablemos."), "foot__title")}
<a class="foot__mail" href="mailto:{MAIL}">{MAIL}</a>
<div class="foot__row"><p class="scribble" aria-hidden="true">{t("span", ("check my socials", "mira mis redes"))}{ARROW}</p>
<ul class="social glass"><li><a href="https://www.linkedin.com/in/felipe-ceballos-6415481a9/" aria-label="LinkedIn"><img src="assets/icon-linkedin.svg" alt="" width="30" height="30"></a></li><li><a href="https://github.com/pipeceballos17-sketch" aria-label="GitHub"><img src="assets/icon-github.svg" alt="" width="30" height="30"></a></li><li><a href="https://www.instagram.com/buildwith.felo/" aria-label="Instagram"><img src="assets/icon-instagram.svg" alt="" width="30" height="30"></a></li><li><a class="social__wa" href="https://wa.me/573227484159">WhatsApp</a></li></ul>
<span class="foot__place">Bogotá, Colombia</span></div>
</footer>
<script src="site.js"></script>
<script src="eye.js"></script>
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''


# ---------------------------------------------------------------- home
def home():
    by = {p["slug"]: p for p in SITE}
    items = "".join(f'<a class="shelf__item shelf__item--{k}" href="work-{s}.html" aria-label="{esc(by[s]["title"])}">{(iphone if k == "phone" else img)(i, eager=True)}</a>' for i, s, k in SHELF)
    filters = "".join(t("button", v, extra=f' type="button" data-filter="{k}" aria-pressed="false"') for k, v in DISC.items())
    skills = [
        (("Product design", "Diseño de producto"), [("Figma",) * 2, ("Prototyping", "Prototipado"), ("Design systems", "Sistemas de diseño")]),
        (("Branding", "Branding"), [("Visual identity", "Identidad visual"), ("Brand strategy", "Estrategia de marca"), ("Art direction", "Dirección de arte")]),
        (("Build", "Construcción"), [("AI-assisted dev", "Desarrollo asistido con IA"), ("HTML / CSS / JS",) * 2, ("Rapid prototyping", "Prototipado rápido")]),
        (("Data and automation", "Datos y automatización"), [("Dashboards",) * 2, ("Analytics", "Analítica"), ("AI agents", "Agentes de IA")]),
    ]
    cols = "".join(f'<div>{t("h3", a)}<ul>{"".join(t("li", x) for x in v)}</ul></div>' for a, v in skills)
    jobs = [
        ("Croudy", ("I founded it. Brands pay creators for short videos.", "La fundé. Las marcas les pagan a creadores por videos cortos.")),
        ("Snipo", ("I'm building it. A video editor for content creators.", "La estoy construyendo. Un editor de video para creadores de contenido.")),
        ("30X", ("Junior developer at Andrés Bilbao's company.", "Desarrollador junior en la compañía de Andrés Bilbao.")),
    ]
    rows = "".join(f'<div><dt>{a}</dt>{t("dd", b)}</div>' for a, b in jobs)
    body = f'''<section class="hero">
<div class="hero__text">
<h1>{t("span", ("Hi!", "¡Hola!"), "hand")} {t("span", ("I design brands and apps", "Diseño marcas y apps"))}</h1>
<p class="scribble scribble--drag" aria-hidden="true">{t("span", ("drag it", "arrástralo"))}{ARROW}</p>
</div>
{FILM}
<div class="shelf" id="shelf"><div class="shelf__track">{items}</div></div>
</section>
{motion()}
<section class="work" id="work">
<div class="work__head"><div class="work__title">{t("h2", ("Work", "Trabajo"))}<span class="count" aria-live="polite">{len(SITE)}</span></div>
<div class="filters" role="group" aria-label="Filter">{t("button", ("All", "Todo"), extra=' type="button" data-filter="all" aria-pressed="true"')}{filters}</div></div>
<div class="grid" id="grid">{"".join(panel(p) for p in SITE)}</div>
</section>
<section class="about" id="about">
<figure class="about__photo">{img("v3/film-27", alt="Felipe Ceballos in San Francisco")}{DOODLE}</figure>
<div class="about__text">
{t("h2", ("Designed, built and measured.", "Diseñado, construido y medido."))}
{t("p", ("I'm Felipe, a product designer based in Bogotá, Colombia. I like owning the whole loop, from the first sketch in Figma to the shipped interface, and then back into the data to see if it actually worked.", "Soy Felipe, diseñador de producto desde Bogotá, Colombia. Me gusta encargarme de todo el ciclo, desde el primer boceto en Figma hasta la interfaz ya en producción, y después volver a los datos para ver si realmente funcionó."), "about__lead")}
{t("p", ("AI is part of how I work, not just what I design. I use it to move faster from idea to working product, prototyping, building and automating the parts that used to take days, so I can spend more time on the decisions that actually need a human.", "La IA es parte de cómo trabajo, no solo de lo que diseño. La uso para pasar más rápido de la idea al producto funcionando, prototipando, construyendo y automatizando lo que antes tomaba días, así puedo dedicar más tiempo a las decisiones que sí necesitan un humano."))}
<dl class="jobs">{rows}</dl>
</div>
<div class="skills">{cols}</div>
</section>
{FILM_BOX}'''
    return page("Felipe Ceballos, designer", "Brands, digital products, websites, 3D and photography by Felipe Ceballos, a designer in Bogotá.", body, "assets/og.jpg", "home")


# ---------------------------------------------------------------- cases
def gallery(g):
    out = ['<section class="gal">']
    if g.get("title") or g.get("desc"):
        out.append('<div class="gal__head">')
        if g.get("title"):
            out.append(t("h2", g["title"]))
        if g.get("desc"):
            out.append(t("p", g["desc"]))
        out.append("</div>")
    k = g["kind"]
    if k == "phones":
        out.append(f'<div class="phones" style="--n:{min(7, max(4, len(g["imgs"])))}">' + "".join(iphone(i) for i in g["imgs"]) + "</div>")
    elif k == "glubuddy":
        figs = json.loads((ROOT / "tools/glubuddy.json").read_text(encoding="utf8"))
        out.append('<div class="phones phones--cap" style="--n:5">' + "".join(f'<figure>{iphone(f["img"], alt=f["t"][0])}<figcaption>{t("strong", f["t"])}{t("span", f["d"])}</figcaption></figure>' for f in figs) + "</div>")
    elif k in ("row", "wide", "grid2"):
        imgs = g["imgs"]
        step = 2 if k == "grid2" else len(imgs)
        for a in range(0, len(imgs), step):
            out.append('<div class="row">' + "".join(img(i) for i in imgs[a:a + step]) + "</div>")
    elif k == "landing":
        d, m = g["imgs"]
        out.append(f'<div class="land"><div class="land__d" tabindex="0" role="region" aria-label="Desktop page">{img(d)}</div><div class="land__m">{iphone(m, scroll=True)}</div></div>')
    if g.get("note"):
        out.append(t("p", g["note"], "note"))
    if g.get("link"):
        out.append(f'<a class="go" href="{g["link"]}">{esc(g["link"].split("//")[1].rstrip("/"))}</a>')
    out.append("</section>")
    return "".join(out)


def case(p, nxt):
    n = names(p)
    b = [f'<header class="top" style="--bg:{p["bg"]};--ink:{p["ink"]};view-transition-name:p-{p["slug"]}">',
         f'<div class="top__text">{t("h1", n)}<div class="top__side">{t("p", p["lead"], "top__lead")}{t("p", p["kind"], "top__kind")}']
    if p.get("live"):
        b.append(f'<a class="go" href="{p["live"]}">{esc(p["live"].split("//")[1])}</a>')
    b.append(f'</div></div>{media(p, True)}</header>')
    if p.get("meta"):
        b.append('<dl class="facts">' + "".join(f'<div>{t("dt", a)}{t("dd", v)}</div>' for a, v in p["meta"]) + "</dl>")
    b.append(f'<section class="idea">{t("p", p["idea"])}</section>')
    rows = list(p.get("strategy", []))
    if p.get("problem"):
        rows.append((("The problem", "El problema"), p["problem"]))
    rows += p.get("decisions") or []
    if rows:
        b.append('<dl class="why">' + "".join(f'<div>{t("dt", a)}{t("dd", v)}</div>' for a, v in rows) + "</dl>")
    b += [gallery(g) for g in p["galleries"]]
    nn = names(nxt)
    b.append(f'<a class="next" href="work-{nxt["slug"]}.html" style="--bg:{nxt["bg"]};--ink:{nxt["ink"]}">{t("span", ("Next", "Siguiente"))}{t("strong", nn)}</a>')
    og = f'assets/og.jpg'
    return page(f"{n[0]}, Felipe Ceballos", p["lead"][0][:155], "\n".join(b), og, "case")


if __name__ == "__main__":
    (ROOT / "index.html").write_text(home(), encoding="utf8")
    for i, p in enumerate(SITE):
        (ROOT / f"work-{p['slug']}.html").write_text(case(p, SITE[(i + 1) % len(SITE)]), encoding="utf8")
    for f in ("work.html", "work-webs.html"):  # old addresses
        (ROOT / f).write_text('<!doctype html><meta charset="utf-8"><title>Felipe Ceballos</title><meta http-equiv="refresh" content="0;url=index.html#work"><a href="index.html#work">Work</a>\n', encoding="utf8")
    print(len(SITE), "projects")
