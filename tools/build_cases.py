"""Generate the case-study pages (work-*.html) and their EN/ES strings (i18n-cases.js).

Run from the repo root:  python tools/build_cases.py
Every page shares the nav/footer of the site; the content lives in CASES below.
"""
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- content
# Each text is (english, spanish).
CASES = [
    {
        "slug": "croudy", "title": "Croudy",
        "eyebrow": ("Product · Brand · Build", "Producto · Marca · Desarrollo"),
        "lead": ("A creator platform for LATAM brands. Real people post about a product every week, and the brand pays only for the videos it approves. I founded Croudy and designed and built every part of it.",
                 "Una plataforma de creadores para marcas de LATAM. Personas reales publican sobre un producto cada semana y la marca paga solo los videos que aprueba. Fundé Croudy y diseñé y construí cada parte."),
        "meta": [
            (("Role", "Rol"), ("Founder, product designer, developer", "Fundador, diseñador de producto, desarrollador")),
            (("Platforms", "Plataformas"), ("Website · Brand portal · iOS/Android app · Admin", "Web · Portal de marcas · App iOS/Android · Admin")),
            (("Built with", "Hecho con"), ("Next.js · Supabase · Expo · Claude", "Next.js · Supabase · Expo · Claude")),
            (("Status", "Estado"), ("Live", "En vivo")),
        ],
        "problem": ("Word of mouth moved to TikTok and Reels, but running it at scale is still manual: finding creators, chasing them on WhatsApp, reviewing every cut and paying people across six countries from a spreadsheet. Croudy turns that into one system. The brand brings the product, creators from its niche post every week, and the brand pays only for what it approves.",
                    "El voz a voz se mudó a TikTok y Reels, pero hacerlo a escala sigue siendo manual: buscar creadores, perseguirlos por WhatsApp, revisar cada corte y pagarle a gente en seis países desde una hoja de cálculo. Croudy lo vuelve un solo sistema. La marca pone el producto, creadores de su nicho publican cada semana y la marca paga solo lo que aprueba."),
        "decisions": [
            (("Self-serve, no middleman", "Autoservicio, sin intermediarios"), ("Brands pick creators, review videos and approve them from their own portal. The product has to scale without an ops team in every campaign.", "Las marcas eligen creadores, revisan videos y los aprueban desde su propio portal. El producto tiene que escalar sin un equipo de operaciones en cada campaña.")),
            (("Two ways into a campaign", "Dos formas de entrar a una campaña"), ("For apps and digital products, a creator reserves a paid spot and has 72 hours to deliver. For physical products, they apply, the brand picks them and the product is shipped.", "Para apps y productos digitales, el creador reserva un cupo pagado y tiene 72 horas para entregar. Para productos físicos, se postula, la marca lo elige y le envían el producto.")),
            (("Pay creators can count on", "Un pago con el que se puede contar"), ("A fixed amount per approved video plus a bonus for real views on the account they connected, paid every week to Nequi, Bre-B or a bank account.", "Un monto fijo por video aprobado más un bono por vistas reales en la cuenta que conectaron, pagado cada semana a Nequi, Bre-B o cuenta bancaria.")),
            (("Make the video inside the app", "Hacer el video dentro de la app"), ("AI scripts from the brand's brief, a teleprompter, and Snipo, which cuts silences and filler words before the video reaches the brand.", "Guiones con IA a partir del brief de la marca, un teleprompter y Snipo, que corta silencios y muletillas antes de que el video llegue a la marca.")),
        ],
        "galleries": [
            {"title": ("Brand portal", "Portal de marcas"), "desc": ("Where the brand runs its own campaign: a to-do list on the home page, the order timeline, applicants to pick from, videos to approve or send back with a note, every approved video ready to download with its views, and results by creator and discount code.", "Donde la marca maneja su propia campaña: una lista de pendientes en el inicio, la línea de tiempo del pedido, los postulados para elegir, los videos para aprobar o devolver con una nota, cada video aprobado listo para descargar con sus vistas, y los resultados por creador y código de descuento."),
             "kind": "grid2", "imgs": ["croudy/portal/p-home", "croudy/portal/p-activo", "croudy/portal/p-videos", "croudy/portal/p-entregado-v", "croudy/portal/p-resultados", "croudy/portal/p-nuevo"]},
            {"title": ("Sign up in a minute", "Registro en un minuto"), "desc": ("A phone number, a code, a few topics and the accounts where the creator posts. Payout details can wait until the first video.", "Un número de celular, un código, unos temas y las cuentas donde publica. Los datos de pago pueden esperar hasta el primer video."),
             "kind": "phones", "imgs": ["croudy/app2/o-welcome", "croudy/app2/o-login", "croudy/app2/topics", "croudy/app2/accounts"]},
            {"title": ("Find a campaign", "Encontrar una campaña"), "desc": ("Campaigns that fit the creator's topics, each with the pay, the product and the rules up front. Digital products are reserve-and-record; physical ones are apply-and-get-picked.", "Campañas según los temas del creador, cada una con el pago, el producto y las reglas desde el inicio. Los productos digitales se reservan y se graban; los físicos se postulan y la marca elige."),
             "kind": "phones", "imgs": ["croudy/app2/t-campaigns", "croudy/app2/c-lume", "croudy/app2/c-pulso", "croudy/app2/applied"]},
            {"title": ("Make the video", "Hacer el video"), "desc": ("Snipo inside Croudy: a teleprompter with the brand's hooks, AI scripts from the brief, and a checklist so the first take already meets the brief.", "Snipo dentro de Croudy: un teleprompter con los hooks de la marca, guiones con IA a partir del brief y una lista para que la primera toma ya cumpla el brief."),
             "kind": "phones", "imgs": ["croudy/app2/snipo", "croudy/app2/t-videos", "croudy/app2/j-review", "croudy/app2/j-approved"]},
            {"title": ("Get paid", "Recibir el pago"), "desc": ("US$10 per approved video plus a bonus for real views, counted for 30 days and paid every Monday. Every rule is written out where the creator can see it.", "US$10 por video aprobado más un bono por vistas reales, contadas durante 30 días y pagadas cada lunes. Cada regla está escrita donde el creador la ve."),
             "kind": "phones", "imgs": ["croudy/app2/t-earnings", "croudy/app2/j-counting", "croudy/app2/rules", "croudy/app2/notif"]},
            {"title": ("Website for brands", "Sitio para marcas"), "desc": ("The brand landing: the promise, a wall of creator videos, how a campaign runs from brief to payout, pricing and the founder spots.", "La landing de marcas: la promesa, un muro de videos de creadores, cómo corre una campaña del brief al pago, precios y los cupos de fundador."),
             "kind": "landing", "imgs": ["croudy/web-brands-full", "croudy/web-brands-mobile-full"], "link": "https://getcroudy.com"},
            {"title": ("Website for creators", "Sitio para creadores"), "desc": ("The creator landing, built for the phone because most of it arrives from WhatsApp: three steps, Snipo, the pay and the sign-up.", "La landing de creadores, pensada para el celular porque casi todo llega desde WhatsApp: tres pasos, Snipo, el pago y el registro."),
             "kind": "landing", "imgs": ["croudy/web-creators-full", "croudy/web-creators-mobile-full"], "link": "https://getcroudy.com/creators"},
            {"title": ("Process", "Proceso"), "desc": ("Every flow and state was mapped in Figma first, then rebuilt as one component library for the web and the app.", "Cada flujo y estado se mapeó primero en Figma y luego se reconstruyó como una sola librería de componentes para la web y la app."),
             "kind": "phones", "imgs": ["croudy/wf/wf-campaigns", "croudy/wf/wf-editor-cuts", "croudy/wf/wf-before-after"]},
            {"title": None, "desc": None, "kind": "wide", "imgs": ["croudy/components"]},
        ],
        "live": "https://getcroudy.com",
    },
    {
        "slug": "comped", "title": "Comped",
        "eyebrow": ("Product · Brand · Web", "Producto · Marca · Web"),
        "lead": ("A word-of-mouth app for restaurants and bars. Guests scan the code on their table, pick something from the menu, post a story and get it on the house. I designed the brand, the guest app, the tools for venues and the website.",
                 "Una app de voz a voz para restaurantes y bares. El cliente escanea el código de su mesa, elige algo del menú, publica una historia y se lo dan por la casa. Diseñé la marca, la app, las herramientas para los lugares y el sitio web."),
        "meta": [
            (("Role", "Rol"), ("Product designer, brand", "Diseñador de producto, marca")),
            (("Platforms", "Plataformas"), ("iOS app · Venue web app · Website", "App iOS · Web para lugares · Sitio web")),
            (("Scope", "Alcance"), ("Brand, 21 app screens, 4 venue screens, bilingual website", "Marca, 21 pantallas, 4 pantallas web, sitio bilingüe")),
            (("Type", "Tipo"), ("Concept", "Concepto")),
        ],
        "problem": ("Restaurants pay influencers for one post that feels like an ad, while their regulars photograph every plate and get nothing back. Comped makes those guests the marketing: a real story from a real table, paid in food instead of cash, and checked automatically so the staff never has to judge a post.",
                    "Los restaurantes le pagan a influencers por un post que se siente como publicidad, mientras sus clientes de siempre fotografían cada plato y no reciben nada. Comped vuelve a esos clientes el marketing: una historia real desde una mesa real, pagada en comida y no en efectivo, y verificada automáticamente para que el equipo nunca tenga que juzgar un post."),
        "decisions": [
            (("Start at the table", "Empezar en la mesa"), ("A code on each table opens the venue's menu with the table filled in. No searching, and the server knows where the comp goes.", "Un código en cada mesa abre el menú del lugar con la mesa ya puesta. Nada que buscar, y el mesero sabe a dónde va el comp.")),
            (("Pick the comp first", "Elegir el comp primero"), ("Guests choose the dish before posting, so the story shows exactly what they got and the venue controls its cost.", "El cliente elige el plato antes de publicar, así la historia muestra lo que recibió y el lugar controla su costo.")),
            (("No follower minimum", "Sin mínimo de seguidores"), ("Any public account works. An honest story from a real guest is the product, not reach.", "Sirve cualquier cuenta pública. El producto es una historia honesta de un cliente real, no el alcance.")),
            (("Checked by the app", "La app lo verifica"), ("It finds the story, checks the tag and comes back after 24 hours. If something is missing, it says what to fix.", "Encuentra la historia, revisa la etiqueta y vuelve a mirar a las 24 horas. Si falta algo, dice qué arreglar.")),
        ],
        "galleries": [
            {"title": ("Sign up", "Registro"), "desc": ("Phone, code, Instagram and location. Four short steps and no follower count.", "Celular, código, Instagram y ubicación. Cuatro pasos cortos y sin contar seguidores."), "kind": "phones", "imgs": [f"comped/c{i:02d}" for i in range(1, 6)]},
            {"title": ("At the venue", "En el lugar"), "desc": ("Find a place or scan the table, pick your comp and check your details.", "Encontrar un lugar o escanear la mesa, elegir el comp y revisar los datos."), "kind": "phones", "imgs": [f"comped/c{i:02d}" for i in range(6, 12)]},
            {"title": ("Post and get comped", "Publicar y recibir el comp"), "desc": ("What to post, the story, the check, the code, and what happens when a tag is missing.", "Qué publicar, la historia, la verificación, el código y qué pasa cuando falta una etiqueta."), "kind": "phones", "imgs": [f"comped/c{i:02d}" for i in range(12, 18)]},
            {"title": ("Your account", "Tu cuenta"), "desc": ("Comps, level, notifications and inviting friends.", "Comps, nivel, notificaciones e invitar amigos."), "kind": "phones", "imgs": [f"comped/c{i:02d}" for i in range(18, 22)]},
            {"title": ("For venues", "Para los lugares"), "desc": ("An overview, every story, the offer editor and printable table codes.", "Un resumen, todas las historias, el editor de la oferta y los códigos para imprimir en las mesas."), "kind": "grid2", "imgs": ["comped/w1", "comped/w2", "comped/w3", "comped/w4"]},
            {"title": ("Website", "Sitio web"), "desc": ("A bilingual page in English and Spanish. The menu works: pick another dish and the story and the code change with it.", "Una página en español e inglés. El menú funciona: al elegir otro plato cambian la historia y el código."), "kind": "landing", "imgs": ["comped/landing-desktop", "comped/landing-mobile"], "link": "https://comped-web-gamma.vercel.app"},
            {"title": ("Brand", "Marca"), "desc": None, "kind": "wide", "imgs": ["comped/brand"]},
        ],
        "live": "https://comped-web-gamma.vercel.app",
    },
    {
        "slug": "snipo", "title": "Snipo",
        "eyebrow": ("Product · Brand · Build", "Producto · Marca · Desarrollo"),
        "lead": ("A video editor for people who talk to the camera. Snipo cuts silences, filler words and retakes from Spanish and English videos. I designed and built it end to end: the cutting engine, the app, the brand and the waitlist site.",
                 "Un editor de video para quienes le hablan a la cámara. Snipo corta silencios, muletillas y retomas de videos en español e inglés. Lo diseñé y construí completo: el motor de corte, la app, la marca y la web de lista de espera."),
        "meta": [
            (("Role", "Rol"), ("Founder, product designer, developer", "Fundador, diseñador de producto, desarrollador")),
            (("Platforms", "Plataformas"), ("iOS app · Website · Cutting engine", "App iOS · Sitio web · Motor de corte")),
            (("Built with", "Hecho con"), ("Expo · Node · Speech-to-text · LLMs", "Expo · Node · Voz a texto · LLMs")),
            (("Status", "Estado"), ("Waitlist open", "Lista de espera abierta")),
        ],
        "problem": ("Most short videos are one person talking to their phone, and editing them is the slow part: finding the good take, cutting every pause and “eh”, adding subtitles. Snipo does that first pass automatically, so the creator only reviews and posts.",
                    "La mayoría de videos cortos son una persona hablándole a su celular, y lo lento es editarlos: encontrar la buena toma, cortar cada pausa y cada “eh”, poner subtítulos. Snipo hace esa primera pasada solo, y el creador solo revisa y publica."),
        "decisions": [
            (("Edit by words", "Editar por palabras"), ("The cut is shown as a transcript. Tap a word to keep it or cut it, which is faster than scrubbing a timeline.", "El corte se muestra como texto. Tocar una palabra la deja o la corta, más rápido que moverse por una línea de tiempo.")),
            (("Cut the filler, keep the voice", "Cortar el relleno, no la voz"), ("Silences, filler words and retakes go. Personality stays, and the intensity is the creator's choice.", "Se van los silencios, las muletillas y las retomas. La personalidad se queda, y la intensidad la elige el creador.")),
            (("Record with a teleprompter", "Grabar con teleprompter"), ("Scripts and hooks scroll while you record, so the first take is closer to the final one.", "Los guiones y los ganchos pasan en pantalla mientras se graba, así la primera toma queda más cerca de la final.")),
            (("One engine, two products", "Un motor, dos productos"), ("The same engine runs in the Snipo app and inside Croudy, where creators clean up their videos before a brand sees them.", "El mismo motor corre en la app de Snipo y dentro de Croudy, donde los creadores limpian sus videos antes de que los vea una marca.")),
        ],
        "galleries": [
            {"title": ("An onboarding that sells", "Un onboarding que vende"), "desc": ("Five questions about how the creator films, then the hours and money Snipo gives back, and a plan sized to how much they post.", "Cinco preguntas sobre cómo graba el creador, luego las horas y la plata que Snipo le devuelve, y un plan a la medida de lo que publica."),
             "kind": "phones", "imgs": ["snipo/app2/ob-idioma", "snipo/app2/ob-ritmo", "snipo/app2/ob-resultado", "snipo/app2/ob-plan"]},
            {"title": ("The app", "La app"), "desc": ("A home that walks through the first steps, one button to film or pick videos, scripts for the teleprompter, caption templates with the creator's brand, and cut preferences in plain words.", "Un inicio que guía los primeros pasos, un botón para grabar o elegir videos, guiones para el teleprompter, plantillas de subtítulos con la marca del creador y preferencias de corte en palabras simples."),
             "kind": "phones", "imgs": ["snipo/app2/videos", "snipo/app2/nuevo", "snipo/app2/guiones", "snipo/app2/estilos", "snipo/app2/corte"]},
            {"title": ("Inside Croudy", "Dentro de Croudy"), "desc": ("Recording with the brand's hooks, cutting by words and the before and after.", "Grabar con los ganchos de la marca, cortar por palabras y el antes y después."), "kind": "phones", "imgs": ["snipo/s08-in-croudy", "snipo/wf-cuts", "snipo/wf-before-after"]},
            {"title": ("Website", "Sitio web"), "desc": ("A bilingual waitlist page for creators, UGC makers and clippers.", "Una página bilingüe de lista de espera para creadores, UGC y clippers."), "kind": "landing", "imgs": ["snipo/web-full", "snipo/web-mobile"], "link": "https://snipo-landing.vercel.app"},
        ],
        "live": "https://snipo-landing.vercel.app",
    },
    {
        "slug": "kipu", "title": "Kipu",
        "eyebrow": ("Product · Brand · Web", "Producto · Marca · Web"),
        "lead": ("A savings app and debit card for teenagers in Colombia. They save for something they want, learn money through short games and sell their first product, while a parent keeps control from their own phone. I designed the brand, the mascot, the app and the website.",
                 "Una app de ahorro y tarjeta débito para adolescentes en Colombia. Ahorran para algo que quieren, aprenden de plata con juegos cortos y venden su primer producto, mientras un adulto mantiene el control desde su celular. Diseñé la marca, la mascota, la app y el sitio."),
        "meta": [
            (("Role", "Rol"), ("Product designer, brand", "Diseñador de producto, marca")),
            (("Platforms", "Plataformas"), ("iOS/Android app · Debit card · Website", "App iOS/Android · Tarjeta débito · Sitio web")),
            (("Scope", "Alcance"), ("Brand, mascot, 26 app screens, landing", "Marca, mascota, 26 pantallas, landing")),
            (("Type", "Tipo"), ("Concept", "Concepto")),
        ],
        "problem": ("Most teenagers get their first money in cash and spend it the same day. Banks don't talk to them, and money classes feel like homework. Kipu starts from a goal they care about, makes saving a habit with small wins, and gives parents control without reading over their shoulder.",
                    "La mayoría de adolescentes recibe su primera plata en efectivo y se la gasta el mismo día. Los bancos no les hablan y las clases de finanzas parecen tarea. Kipu parte de una meta que les importa, vuelve el ahorro un hábito con logros pequeños y le da control a los papás sin que tengan que vigilar todo."),
        "decisions": [
            (("A goal before an account", "Una meta antes que una cuenta"), ("Sign-up asks what you're saving for and builds a weekly plan around it. The balance matters less than the headphones.", "El registro pregunta para qué se ahorra y arma un plan semanal alrededor de eso. Importan más los audífonos que el saldo.")),
            (("Saving without thinking", "Ahorrar sin pensarlo"), ("Round-ups move the change from every purchase to the goal, so progress happens even in weeks without a deposit.", "El redondeo pasa las vueltas de cada compra a la meta, así hay avance incluso en semanas sin depósitos.")),
            (("Play that pays", "Jugar paga"), ("Weekly challenges and one-minute quizzes add real money and XP. Streaks and badges reward patience, not spending.", "Retos semanales y quizzes de un minuto suman plata real y XP. Las rachas y las insignias premian la paciencia, no el gasto.")),
            (("Parents see goals, not messages", "Los papás ven metas, no mensajes"), ("An adult approves the card, sets limits and sends the allowance. The teen keeps their privacy and their decisions.", "Un adulto aprueba la tarjeta, pone límites y manda la mesada. El adolescente conserva su privacidad y sus decisiones.")),
        ],
        "galleries": [
            {"title": ("Get started", "Empieza"), "desc": ("Name, a trusted adult, the goal and a weekly plan, with Kipu along the way.", "Nombre, un adulto de confianza, la meta y un plan semanal, con Kipu acompañando."), "kind": "phones", "imgs": [f"kipu/k{i:02d}" for i in range(1, 6)]},
            {"title": ("Save", "Ahorra"), "desc": ("Home, goal detail, adding money, round-ups and the moment the goal is reached.", "Inicio, detalle de la meta, agregar plata, redondeo y el momento en que se cumple la meta."), "kind": "phones", "imgs": [f"kipu/k{i:02d}" for i in range(6, 11)]},
            {"title": ("Play", "Juega"), "desc": ("Challenges, quizzes, badges and a savings group with friends.", "Retos, quizzes, insignias y un grupo de ahorro con amigos."), "kind": "phones", "imgs": [f"kipu/k{i:02d}" for i in range(11, 16)]},
            {"title": ("Card", "Tarjeta"), "desc": ("The card, transactions, sending money to friends and card controls.", "La tarjeta, movimientos, enviar plata a amigos y controles."), "kind": "phones", "imgs": [f"kipu/k{i:02d}" for i in range(16, 20)]},
            {"title": ("Start a business", "Emprende"), "desc": ("A five-lesson path, a pricing calculator and a simple sales log.", "Una ruta de cinco lecciones, una calculadora de precios y un registro de ventas."), "kind": "phones", "imgs": [f"kipu/k{i:02d}" for i in range(20, 24)]},
            {"title": ("Profile and parents", "Perfil y papás"), "desc": ("Profile, the parent view and security.", "Perfil, la vista para papás y seguridad."), "kind": "phones", "imgs": [f"kipu/k{i:02d}" for i in range(24, 27)]},
            {"title": ("Website", "Sitio web"), "desc": ("One page for teens with a section for parents, on desktop and phone.", "Una página para adolescentes con una sección para papás, en computador y celular."), "kind": "landing", "imgs": ["kipu/landing-desktop", "kipu/landing-mobile"], "link": "https://kipu-web-eight.vercel.app"},
            {"title": ("Brand", "Marca"), "desc": None, "kind": "wide", "imgs": ["kipu/brand"]},
        ],
        "live": "https://kipu-web-eight.vercel.app",
    },
    {
        "slug": "peek", "title": "Peek",
        "eyebrow": ("Product · Brand · Web", "Producto · Marca · Web"),
        "lead": ("One photo a day, shared only with the people you choose. Peek keeps each day in a calendar instead of a feed, and turns the year into something you can hold. I designed the brand, the app, the memories and the website.",
                 "Una foto al día, compartida solo con quienes uno elige. Peek guarda cada día en un calendario en vez de un feed y convierte el año en algo que se puede tener en la mano. Diseñé la marca, la app, los recuerdos y el sitio."),
        "meta": [
            (("Role", "Rol"), ("Product designer, brand", "Diseñador de producto, marca")),
            (("Platforms", "Plataformas"), ("iOS/Android app · Website · Printed book", "App iOS/Android · Sitio web · Libro impreso")),
            (("Scope", "Alcance"), ("Brand, 22 app screens, landing", "Marca, 22 pantallas, landing")),
            (("Type", "Tipo"), ("Concept", "Concepto")),
        ],
        "problem": ("We take hundreds of photos a month and look at almost none of them. Social apps reward the best moments, so ordinary days disappear. Peek collects one real photo a day, shows it only to the people who matter and gives it back a year later.",
                    "Tomamos cientos de fotos al mes y casi no vemos ninguna. Las redes premian los mejores momentos y los días normales desaparecen. Peek junta una foto real al día, la muestra solo a quienes importan y la devuelve un año después."),
        "decisions": [
            (("One ping, inside a window you pick", "Un aviso, dentro de una franja elegida"), ("The reminder arrives once, somewhere in your window, so the photo is of whatever is happening, not a planned shot.", "El recordatorio llega una vez, en algún momento de la franja, así la foto es de lo que está pasando y no algo planeado.")),
            (("Post to see", "Publicar para ver"), ("Friends' photos unlock after you post yours. It keeps the app small and fair.", "Las fotos de los amigos se ven después de publicar la propia. Mantiene la app pequeña y justa.")),
            (("A calendar, not a feed", "Un calendario, no un feed"), ("Each day is a square. Streaks, one year ago and the year in review all come from the same calendar.", "Cada día es un cuadro. Las rachas, el “hace un año” y el resumen del año salen del mismo calendario.")),
            (("Private by default", "Privado por defecto"), ("No public profiles, no follower counts and no ads. Close friends is the default audience.", "Sin perfiles públicos, sin contador de seguidores y sin anuncios. Los amigos cercanos son el público por defecto.")),
        ],
        "galleries": [
            {"title": ("Get started", "Empieza"), "desc": ("Phone, the reminder window, friends and one permission.", "Celular, la franja del recordatorio, amigos y un permiso."), "kind": "phones", "imgs": [f"peek/p{i:02d}" for i in range(1, 6)]},
            {"title": ("Today", "Hoy"), "desc": ("The ping, the two-camera shot, a note, today's photos and reactions.", "El aviso, la foto con las dos cámaras, una nota, las fotos de hoy y las reacciones."), "kind": "phones", "imgs": [f"peek/p{i:02d}" for i in range(6, 11)]},
            {"title": ("Memories", "Recuerdos"), "desc": ("The calendar, a single day, one year ago, the year in review and a map.", "El calendario, un día, hace un año, el resumen del año y un mapa."), "kind": "phones", "imgs": [f"peek/p{i:02d}" for i in range(11, 16)]},
            {"title": ("Friends", "Amigos"), "desc": ("Friends, a friend's page, shared albums and requests.", "Amigos, la página de un amigo, álbumes compartidos y solicitudes."), "kind": "phones", "imgs": [f"peek/p{i:02d}" for i in range(16, 20)]},
            {"title": ("You", "Tú"), "desc": ("Streak, privacy and the printed book.", "Racha, privacidad y el libro impreso."), "kind": "phones", "imgs": [f"peek/p{i:02d}" for i in range(20, 23)]},
            {"title": ("Website", "Sitio web"), "desc": ("A quiet page that shows the photos first, on desktop and phone.", "Una página tranquila que muestra primero las fotos, en computador y celular."), "kind": "landing", "imgs": ["peek/landing-desktop", "peek/landing-mobile"]},
            {"title": ("Brand", "Marca"), "desc": None, "kind": "wide", "imgs": ["peek/brand"]},
        ],
    },
    {
        "slug": "glubuddy", "title": "Glubuddy",
        "eyebrow": ("Product · Brand", "Producto · Marca"),
        "lead": ("Glubuddy is a friendly glucose-tracking experience for young people living with diabetes. A customizable avatar keeps them company and helps them keep track of their glucose through a connected sensor. As the product designer, I shaped the experience and the interface. It was a class project: a prototype that never became a real product.",
                 "Glubuddy es una experiencia amigable para jóvenes que viven con diabetes. Un avatar personalizable los acompaña y les permite llevar el registro de su glucosa a través de la conexión con un sensor. Como diseñador de producto, definí la experiencia y la interfaz. Fue un proyecto de clase: un prototipo que no llegó a ser un producto real."),
        "meta": [
            (("Role", "Rol"), ("Product designer", "Diseñador de producto")),
            (("Type", "Tipo"), ("Branding + Product design", "Branding + Diseño de producto")),
            (("Platform", "Plataforma"), ("iOS app with a glucose sensor", "App iOS con sensor de glucosa")),
            (("Context", "Contexto"), ("Class project", "Proyecto de clase")),
        ],
        "problem": None, "decisions": [],
        "galleries": [
            {"title": ("App screens", "Pantallas de la app"), "desc": ("Fifteen screens, from login to asking for supplies.", "Quince pantallas, del inicio de sesión a pedir insumos."), "kind": "glubuddy", "imgs": []},
            {"title": ("Wireframes", "Wireframes"), "desc": None, "kind": "phones", "imgs": [f"wf-{i:02d}" for i in range(1, 14)]},
        ],
    },
    {
        "slug": "webs", "title": "Brand websites",
        "title_es": "Webs de marca",
        "eyebrow": ("Brand · Web", "Marca · Web"),
        "lead": ("Four sites where the brand is the experience: a barre studio, a karaoke bar, a writer and a fictional office of magic. Each one designed and built by me.",
                 "Cuatro sitios donde la marca es la experiencia: un estudio de barre, un bar de karaoke, un escritor y una oficina mágica de ficción. Cada uno diseñado y construido por mí."),
        "meta": [
            (("Role", "Rol"), ("Designer and developer", "Diseñador y desarrollador")),
            (("Built with", "Hecho con"), ("HTML · CSS · JavaScript", "HTML · CSS · JavaScript")),
            (("Projects", "Proyectos"), ("Eira Barre · Nick Havana · Felipe Morris · OAM", "Eira Barre · Nick Havana · Felipe Morris · OAM")),
            (("Year", "Año"), ("2026", "2026")),
        ],
        "problem": None, "decisions": [],
        "galleries": [
            {"title": ("Eira Barre", "Eira Barre"), "desc": ("The website for a boutique barre studio in Cali: the three classes, the first-week offer, the studio's philosophy, plans and online booking, with WhatsApp one tap away.", "El sitio de un estudio boutique de barre en Cali: las tres clases, la oferta de la primera semana, la filosofía del estudio, los planes y la reserva en línea, con WhatsApp a un toque."), "kind": "landing", "imgs": ["webs/eira-web-full", "webs/eira-web-mobile"], "link": "https://eirabarre.com"},
            {"title": ("Nick Havana", "Nick Havana"), "desc": ("The website for Bogotá's original karaoke bar, built for its rebrand: an opening curtain, the menu, song requests, table bookings and the brand manual.", "El sitio del bar de karaoke original de Bogotá, hecho para su rebranding: un telón de apertura, la carta, pedir canciones, reservar mesa y el manual de marca."), "kind": "landing", "imgs": ["webs/nick-web-full", "webs/nick-web-mobile"], "link": "https://nick-havana.vercel.app"},
            {"title": ("Felipe Morris", "Felipe Morris"), "desc": ("An author page for a Colombian writer and his first book of river chronicles, with the trailer, the trips behind the book and the Paris launch.", "Una página de autor para un escritor colombiano y su primer libro de crónicas de ríos, con el tráiler, los viajes detrás del libro y el lanzamiento en París."), "kind": "landing", "imgs": ["webs/morris-web-full", "webs/morris-web-mobile"], "link": "https://felipe-morris.vercel.app"},
            {"title": ("Oficina de Asuntos Mágicos", "Oficina de Asuntos Mágicos"), "desc": ("A website for a fictional brand from a branding class. The intro and the interactions add the experience the brandbook could only describe.", "Un sitio para una marca de ficción de una clase de branding. La intro y las interacciones agregan la experiencia que el manual solo podía describir."), "kind": "landing", "imgs": ["webs/oam-web-full", "webs/oam-web-mobile"], "link": "https://oficina-asuntos-magicos.vercel.app"},
        ],
    },
]

COMMON = {
    "case.problem": ("The problem", "El problema"),
    "case.decisions": ("Key decisions", "Decisiones clave"),
    "case.live": ("See it live", "Verlo en vivo"),
    "case.visit": ("Visit the site", "Visitar el sitio"),
    "case.next": ("Next project", "Siguiente proyecto"),
    "case.scrollHint": ("Scroll inside to see the full page", "Desliza adentro para ver la página completa"),
    "case.figma": ("All screens are organized in Figma, available on request.", "Todas las pantallas están organizadas en Figma, disponibles si las pides."),
    "case.croudy.card": ("Creator platform for LATAM brands", "Plataforma de creadores para marcas de LATAM"),
    "case.comped.card": ("Word-of-mouth app for restaurants and bars", "App de voz a voz para restaurantes y bares"),
    "case.snipo.card": ("Video editor for people who talk to the camera", "Editor de video para quienes le hablan a la cámara"),
    "case.kipu.card": ("Savings app and card for teenagers", "App de ahorro y tarjeta para adolescentes"),
    "case.peek.card": ("One photo a day, for close friends", "Una foto al día, para amigos cercanos"),
    "case.glubuddy.card": ("Glucose tracking for young people", "Seguimiento de glucosa para jóvenes"),
    "case.webs.card": ("Eira Barre · Nick Havana · Felipe Morris · OAM", "Eira Barre · Nick Havana · Felipe Morris · OAM"),
    "workIndex.lead": ("Products I founded and built, concepts designed end to end, and brand websites.", "Productos que fundé y construí, conceptos diseñados de principio a fin y webs de marca."),
}

# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


def asset(path):
    base = ROOT / "assets"
    for ext in (".webp", ".png"):
        if (base / (path + ext)).exists():
            return f"assets/{path}{ext}"
    raise FileNotFoundError(path)


def glubuddy_figures():
    """Reuse the captioned screens of the original Glubuddy page (git HEAD), keys gs.* stay in i18n.js."""
    src = subprocess.run(["git", "show", "HEAD:work-glubuddy.html"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout
    figs = re.findall(r"<figure[^>]*>\s*<img[^>]*src=\"(assets/glubuddy-[^\"]+)\"[^>]*>\s*<figcaption>([\s\S]*?)</figcaption>\s*</figure>", src)
    out = []
    for img, cap in figs:
        out.append(f'<figure class="case__shot screen" tabindex="0"><img src="{img}" alt="" loading="lazy" /><figcaption>{cap.strip()}</figcaption></figure>')
    return out


def build():
    strings = {"en": {}, "es": {}}

    def put(key, pair):
        strings["en"][key], strings["es"][key] = pair
        return key

    for k, v in COMMON.items():
        put(k, v)

    template = subprocess.run(["git", "show", "HEAD:work-comped.html"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout
    head, rest = template.split('<main id="top">', 1)
    _, tail = rest.split("</main>", 1)
    if "i18n-cases.js" not in tail:
        tail = tail.replace('<script src="i18n.js"></script>', '<script src="i18n-cases.js"></script>\n  <script src="i18n.js"></script>')
    if "ui-polish.js" not in tail:
        tail = tail.replace('<script src="logo-blink.js"></script>', '<script src="logo-blink.js"></script>\n  <script src="ui-polish.js"></script>')

    order = [c["slug"] for c in CASES]
    for idx, c in enumerate(CASES):
        s = c["slug"]
        p = f"case.{s}"
        title_en = c["title"]
        title_es = c.get("title_es", c["title"])
        put(f"{p}.title", (title_en, title_es))
        lines = []
        lines.append('<article class="case">')
        lines.append('  <a class="work-detail__back" href="work.html" data-i18n="workDetail.back">← All work</a>')
        lines.append('  <header class="case__intro" data-reveal="up">')
        lines.append(f'    <span class="case__eyebrow" data-i18n="{put(p + ".eyebrow", c["eyebrow"])}">{esc(c["eyebrow"][0])}</span>')
        lines.append(f'    <h1 class="case__title" data-i18n="{p}.title">{esc(title_en)}</h1>')
        lines.append(f'    <p class="case__lead" data-i18n="{put(p + ".lead", c["lead"])}">{esc(c["lead"][0])}</p>')
        lines.append('    <dl class="case__meta">')
        for i, (lab, val) in enumerate(c["meta"]):
            lines.append(f'      <div><dt data-i18n="{put(f"{p}.meta{i}.k", lab)}">{esc(lab[0])}</dt><dd data-i18n="{put(f"{p}.meta{i}.v", val)}">{esc(val[0])}</dd></div>')
        lines.append("    </dl>")
        if c.get("live"):
            host = c["live"].split("//")[1]
            lines.append(f'    <a class="case__live" href="{c["live"]}" target="_blank" rel="noopener noreferrer"><span data-i18n="case.live">See it live</span> · {esc(host)} ↗</a>')
        lines.append("  </header>")
        lines.append(f'  <figure class="case__hero" data-reveal="up"><img src="{asset("covers/" + s)}" alt="{esc(title_en)} cover" /></figure>')
        if c.get("problem"):
            lines.append('  <section class="case__split" data-reveal="up">')
            lines.append('    <h2 class="case__h2" data-i18n="case.problem">The problem</h2>')
            lines.append(f'    <p class="case__body" data-i18n="{put(p + ".problem", c["problem"])}">{esc(c["problem"][0])}</p>')
            lines.append("  </section>")
        if c.get("decisions"):
            lines.append('  <section class="case__section" data-reveal="up">')
            lines.append('    <h2 class="case__h2" data-i18n="case.decisions">Key decisions</h2>')
            lines.append('    <div class="case__decisions">')
            for i, (h, b) in enumerate(c["decisions"]):
                lines.append(f'      <div class="case__decision"><h3 data-i18n="{put(f"{p}.d{i}.h", h)}">{esc(h[0])}</h3><p data-i18n="{put(f"{p}.d{i}.b", b)}">{esc(b[0])}</p></div>')
            lines.append("    </div>")
            lines.append("  </section>")
        for gi, g in enumerate(c["galleries"]):
            lines.append('  <section class="case__section">')
            if g.get("title"):
                lines.append(f'    <h2 class="case__h2" data-i18n="{put(f"{p}.g{gi}.t", g["title"])}" data-reveal="up">{esc(g["title"][0])}</h2>')
            if g.get("desc"):
                lines.append(f'    <p class="case__body case__body--narrow" data-i18n="{put(f"{p}.g{gi}.d", g["desc"])}" data-reveal="up">{esc(g["desc"][0])}</p>')
            k = g["kind"]
            if k == "phones":
                lines.append('    <div class="case__phones">')
                for im in g["imgs"]:
                    lines.append(f'      <figure class="case__shot"><img src="{asset(im)}" alt="" loading="lazy" /></figure>')
                lines.append("    </div>")
            elif k == "glubuddy":
                lines.append('    <div class="case__phones case__phones--captions">')
                lines.extend("      " + f for f in glubuddy_figures())
                lines.append("    </div>")
            elif k == "wide":
                lines.append('    <div class="case__wide">')
                for im in g["imgs"]:
                    lines.append(f'      <img src="{asset(im)}" alt="" loading="lazy" />')
                lines.append("    </div>")
            elif k == "grid2":
                lines.append('    <div class="case__grid2">')
                for im in g["imgs"]:
                    lines.append(f'      <img src="{asset(im)}" alt="" loading="lazy" />')
                lines.append("    </div>")
            elif k == "landing":
                desk, mob = g["imgs"]
                lines.append('    <div class="case__landing">')
                lines.append(f'      <div class="case__scroll case__scroll--desktop" tabindex="0" aria-label="Desktop page"><img src="{asset(desk)}" alt="" loading="lazy" /></div>')
                lines.append(f'      <div class="case__scroll case__scroll--mobile" tabindex="0" aria-label="Mobile page"><img src="{asset(mob)}" alt="" loading="lazy" /></div>')
                lines.append("    </div>")
                lines.append('    <p class="case__hint" data-i18n="case.scrollHint">Scroll inside to see the full page</p>')
                if g.get("link"):
                    lines.append(f'    <a class="case__live" href="{g["link"]}" target="_blank" rel="noopener noreferrer"><span data-i18n="case.visit">Visit the site</span> · {esc(g["link"].split("//")[1])} ↗</a>')
            lines.append("  </section>")
        nxt = CASES[(idx + 1) % len(CASES)]
        lines.append('  <a class="case__next" href="work-' + nxt["slug"] + '.html" data-reveal="up">')
        lines.append('    <span class="case__eyebrow" data-i18n="case.next">Next project</span>')
        lines.append(f'    <span class="case__next-title"><span data-i18n="case.{nxt["slug"]}.title">{esc(nxt["title"])}</span> →</span>')
        lines.append("  </a>")
        lines.append("</article>")

        page_head = re.sub(r"<title>.*?</title>", f"<title>{esc(title_en)} — Felipe Ceballos</title>", head)
        page_head = re.sub(r'<meta name="description" content="[^"]*" />', f'<meta name="description" content="{esc(c["lead"][0][:155])}" />', page_head)
        out = page_head + '<main id="top">\n    ' + "\n    ".join(lines) + "\n  </main>" + tail
        (ROOT / f"work-{s}.html").write_text(out, encoding="utf-8")
        print("wrote", f"work-{s}.html")

    js = "/* Generated by tools/build_cases.py — case-study strings, merged into i18n.js's dictionary. */\nwindow.I18N_EXTRA = " + json.dumps(strings, ensure_ascii=False, indent=1) + ";\n"
    (ROOT / "i18n-cases.js").write_text(js, encoding="utf-8")
    print("wrote i18n-cases.js", len(strings["en"]), "keys")


if __name__ == "__main__":
    build()
