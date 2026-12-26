#!/usr/bin/env python3
"""Genera la web estática de Trazzo en ../web.

Uso:  CONTACT_MAIL=tu@correo BASE_URL=https://tudominio python3 build.py
CONTACT_MAIL es el correo de contacto que aparece en la web (obligatorio para publicar).
BASE_URL es el dominio final (para canonical, sitemap y datos estructurados).
Cada página es una entrada en PAGES. Para añadir una página o un artículo,
añade una entrada y vuelve a ejecutar el script.
"""
import json, os, datetime, html

BASE = os.environ.get("BASE_URL", "https://agenciatrazzo.com").rstrip("/")
_MAIL_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contacto.txt")
_mail_from_file = open(_MAIL_FILE, encoding="utf-8").read().strip() if os.path.exists(_MAIL_FILE) else ""
MAIL = os.environ.get("CONTACT_MAIL") or _mail_from_file or "correo-pendiente"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
TODAY = datetime.date(2026, 12, 26).isoformat()

NAV = [("/branding/", "Branding"), ("/diseno-grafico/", "Diseño gráfico"),
       ("/marketing-digital/", "Marketing digital"), ("/estudios-de-mercado/", "Estudios de mercado"),
       ("/blog/", "Blog"), ("/agencia/", "La agencia")]

ORG = {
    "@context": "https://schema.org", "@type": "ProfessionalService", "@id": BASE + "/#trazzo",
    "name": "Trazzo", "url": BASE + "/", "email": MAIL, "logo": BASE + "/img/trazzo-logo.png",
    "image": BASE + "/img/og-trazzo.png",
    "slogan": "Diseño con intención y marketing con resultados",
    "description": "Agencia de diseño de marca, diseño gráfico, marketing digital y estudios de mercado para pymes. Trabajamos en remoto para toda España.",
    "areaServed": {"@type": "Country", "name": "España"}, "knowsLanguage": ["es", "en"],
    "founder": {"@type": "Person", "name": "Eva Moreno", "jobTitle": "Fundadora y directora creativa"},
    "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
                   ["Diseño de identidad de marca", "Diseño gráfico", "Marketing digital", "Estudios de mercado"]],
}

def esc(s): return html.escape(s, quote=True)

def page(path, title, desc, body, schema=None, crumbs=None, kind="website"):
    url = BASE + path
    nav = "".join(f'<li><a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a></li>' for h, t in NAV)
    ld = [ORG]
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]})
    if schema: ld += schema
    crumb_html = ""
    if crumbs and len(crumbs) > 1:
        crumb_html = '<div class="crumbbar"><nav class="crumbs wrap" aria-label="Migas de pan">' + " › ".join(
            f'<a href="{u}">{n}</a>' if i < len(crumbs) - 1 else n for i, (n, u) in enumerate(crumbs)) + "</nav></div>"
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Trazzo">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/img/og-trazzo.png">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/trazzo.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
<header class="top"><div class="wrap nav" id="nav">
<a class="logo" href="/" aria-label="Trazzo, inicio"><img src="/img/trazzo-logo.png" alt="Trazzo" width="600" height="123"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="menu" id="menu-btn">Menú</button>
<ul id="menu">{nav}</ul>
<a class="btn cta" href="/contacto/">Cuéntanos tu proyecto</a>
</div></header>
<main id="main">
{crumb_html}
{body}
</main>
<section class="cta-band"><div class="wrap row">
<h2>¿Tienes un proyecto en mente? Cuéntanoslo y te respondemos en 48 horas.</h2>
<a class="btn" href="/contacto/">Escríbenos</a>
</div></section>
<footer><div class="wrap">
<div class="cols">
<div><img src="/img/trazzo-logo-blanco.png" alt="Trazzo" width="600" height="123" loading="lazy">
<p>Agencia de diseño y marketing.<br>Diseño con intención y marketing con resultados.<br>Trabajamos en remoto con empresas de toda España.</p>
<p class="mail">{MAIL}</p></div>
<div><h3>Servicios</h3><ul>
<li><a href="/branding/">Diseño de marca</a></li><li><a href="/diseno-grafico/">Diseño gráfico</a></li>
<li><a href="/marketing-digital/">Marketing digital</a></li><li><a href="/estudios-de-mercado/">Estudios de mercado</a></li>
<li><a href="/estudios-de-mercado/clinicas/">Estudios para clínicas</a></li></ul></div>
<div><h3>Trazzo</h3><ul>
<li><a href="/agencia/">La agencia</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contacto/">Contacto</a></li>
<li><a href="/aviso-legal/">Aviso legal y privacidad</a></li></ul></div>
</div>
<p class="legal">© 2026 Trazzo · Eva Moreno</p>
</div></footer>
<script>{{const b=document.getElementById('menu-btn'),n=document.getElementById('nav');b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}})}}</script>
</body>
</html>
"""

def faq(items):
    h = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"
    s = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return h, s

def service_schema(name, desc, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "provider": {"@id": BASE + "/#trazzo"}, "areaServed": {"@type": "Country", "name": "España"}, "url": BASE + path}

PROCESS = """<ol class="steps">
<li><h3>Nos cuentas tu objetivo</h3><p>Qué quieres conseguir, para quién y con qué plazo.</p></li>
<li><h3>Revisamos lo que ya tienes</h3><p>Tu marca actual, tus datos, tu competencia y lo que ya funciona.</p></li>
<li class="key"><h3>Te proponemos un plan</h3><p>Alcance, fases y entregables por escrito. No empezamos hasta que lo apruebas.</p></li>
<li><h3>Trabajamos por fases</h3><p>Ves avances en cada fase y das tu opinión antes de seguir.</p></li>
<li><h3>Entregamos y explicamos</h3><p>Archivos finales listos para usar y una guía para que tu equipo los aplique.</p></li>
</ol>"""

def proceso(title="Así trabajamos contigo"):
    return f'<section class="cream"><div class="wrap"><p class="eyebrow">Proceso</p><h2>{title}</h2>{PROCESS}</div></section>'

PAGES = []
def add(path, title, desc, body, schema=None, crumbs=None, kind="website", lastmod=TODAY, priority="0.8"):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, schema=schema, crumbs=crumbs, kind=kind, lastmod=lastmod, priority=priority))

# ---------- Inicio
BOARD = """<div class="board" aria-hidden="true">
<div class="b-logo"><img src="/img/trazzo-logo.png" alt="" width="600" height="123"></div>
<div class="b-sw"><span style="background:#FF915F">Coral</span><span style="background:#111;color:#fff">Negro</span><span style="background:#FFF3EC">Crema</span></div>
<div class="b-type"><b>Aa</b><small>Tipografía principal · títulos y textos</small></div>
<div class="b-card"><strong>Tarjeta de visita</strong><small>Aplicación de la marca</small></div>
<div class="b-post">Plantilla para redes</div>
<div class="b-bars"><b>Estudio de competencia</b>
<div class="bar"><span>Precio</span><i style="width:72%"></i></div>
<div class="bar"><span>Visibilidad</span><i style="width:54%"></i></div>
<div class="bar"><span>Reseñas</span><i style="width:83%"></i></div></div>
</div>"""
add("/", "Trazzo · Agencia de diseño de marca y marketing para pymes",
    "Agencia de diseño de marca, diseño gráfico, marketing digital y estudios de mercado para pymes de toda España. Proyectos a medida y por fases.",
    f"""<section class="hero"><div class="wrap grid">
<div><h1>Agencia de diseño de marca y marketing para pymes que quieren crecer</h1>
<p class="lead">En Trazzo creamos marcas, piezas gráficas y estrategias de marketing que tienen un porqué. Antes de diseñar, entendemos tu mercado; después, lo convertimos en una imagen y un plan que se pueden aplicar.</p>
<div class="actions"><a class="btn" href="/contacto/">Cuéntanos tu proyecto</a><a class="btn ghost" href="#servicios">Ver servicios</a></div>
<p class="note">Trabajamos en remoto con empresas de toda España.</p></div>
{BOARD}
</div></section>
<section id="servicios"><div class="wrap">
<p class="eyebrow">Servicios</p><h2>Todo lo que necesita tu marca, desde el análisis hasta el lanzamiento</h2>
<div class="cards">
<div class="card"><h3>Diseño de marca</h3><p>Logotipo, paleta, tipografías, tono y manual de marca. Una identidad coherente que tu equipo sabe aplicar.</p><a class="more" href="/branding/">Diseño de marca →</a></div>
<div class="card"><h3>Diseño gráfico</h3><p>Papelería, packaging, presentaciones, catálogos y plantillas para redes con tu identidad.</p><a class="more" href="/diseno-grafico/">Diseño gráfico →</a></div>
<div class="card"><h3>Marketing digital</h3><p>Estrategia, redes sociales, contenidos y SEO para que te encuentren los clientes que buscas.</p><a class="more" href="/marketing-digital/">Marketing digital →</a></div>
<div class="card"><h3>Estudios de mercado</h3><p>Competencia, precios, demanda y mystery shopping antes de abrir, lanzar o cambiar tu marca.</p><a class="more" href="/estudios-de-mercado/">Estudios de mercado →</a></div>
</div></div></section>
<section class="dark"><div class="wrap two">
<div><p class="eyebrow">Por qué Trazzo</p><h2>Diseño con intención: cada decisión tiene un motivo</h2>
<p class="lead">Muchas marcas se diseñan solo por gusto. En Trazzo cada color, mensaje y canal sale de entender a tu cliente y a tu competencia.</p></div>
<ul class="list">
<li><b>Análisis antes de diseñar.</b> Estudiamos tu mercado, tu competencia y a tu cliente antes de proponer nada.</li>
<li><b>Plan aprobado por escrito.</b> Sabes qué vas a recibir, en qué fases y en qué plazo.</li>
<li><b>Una persona de referencia.</b> Tienes un único interlocutor de principio a fin, que coordina a los especialistas de cada proyecto.</li>
<li><b>Entregables listos para usar.</b> Archivos finales, plantillas y una guía para aplicarlos.</li>
</ul></div></section>
{proceso()}
""", crumbs=None, priority="1.0")

# ---------- Branding
f_items = [
    ("¿Qué incluye un proyecto de identidad de marca?", "Normalmente: análisis de tu mercado y competencia, concepto de marca, logotipo y sus versiones, paleta de colores, tipografías, tono de comunicación y un manual de marca con ejemplos de aplicación. El alcance exacto lo cerramos en la propuesta."),
    ("¿Cuánto tarda un proyecto de branding?", "Depende del alcance. Un logotipo con su sistema básico suele llevar unas semanas; una identidad completa con manual, algo más. En la propuesta te doy un calendario por fases."),
    ("¿Se puede renovar una marca sin empezar de cero?", "Sí. Un rediseño puede conservar lo que tus clientes ya reconocen, como un color o un símbolo, y modernizar el resto. Lo decidimos juntos después de revisar tu marca actual."),
    ("¿Qué archivos recibo al final?", "El logotipo en todos los formatos (vectorial, PNG, versiones en color, blanco y negro), la paleta con sus códigos, las tipografías y el manual de marca en PDF."),
]
fh, fs = faq(f_items)
add("/branding/", "Diseño de identidad de marca para pymes | Trazzo",
    "Diseño de logotipo, identidad visual y manual de marca para pymes. Analizamos tu mercado antes de diseñar y trabajamos con un plan aprobado. Toda España.",
    f"""<section class="hero"><div class="wrap two">
<div><p class="eyebrow">Diseño de marca</p><h1>Diseño de identidad de marca para pymes</h1>
<p class="lead">Una marca no es solo un logotipo: es cómo te reconocen, qué transmites y cómo lo aplica tu equipo cada día. Diseñamos identidades coherentes, basadas en tu mercado y fáciles de usar.</p>
<div class="actions"><a class="btn" href="/contacto/">Pedir propuesta</a></div></div>
<ul class="list">
<li>Análisis de mercado y competencia</li><li>Concepto y posicionamiento</li><li>Logotipo y versiones</li>
<li>Paleta de colores y tipografías</li><li>Tono de comunicación</li><li>Manual de marca con aplicaciones</li></ul>
</div></section>
<section><div class="wrap two">
<div><h2>¿Cuándo necesitas trabajar tu marca?</h2>
<p>Cuando vas a lanzar un negocio, cuando tu imagen ya no refleja lo que haces, cuando creces y cada sede o franquicia aplica la marca a su manera, o cuando quieres entrar en un público nuevo.</p>
<p>En todos los casos empezamos igual: entender a quién te diriges y cómo se presenta tu competencia. Así la marca no solo es bonita, también te diferencia.</p></div>
<div><h2>Manual de marca: para que tu imagen sea siempre la misma</h2>
<p>El manual recoge cómo usar el logotipo, los colores, las tipografías y el tono, con ejemplos reales: redes, papelería, fachada, documentos. Es la herramienta que evita que cada persona improvise.</p>
<p><a href="/blog/que-incluye-un-manual-de-marca/">Qué debe incluir un buen manual de marca →</a></p></div>
</div></section>
{proceso("Cómo diseño tu marca")}
<section><div class="wrap"><h2>Preguntas frecuentes sobre diseño de marca</h2>{fh}</div></section>
""", schema=[fs, service_schema("Diseño de identidad de marca", "Logotipo, identidad visual y manual de marca para pymes.", "/branding/")],
    crumbs=[("Inicio", "/"), ("Diseño de marca", "/branding/")])

# ---------- Diseño gráfico
f_items = [
    ("¿Diseñáis piezas si ya tengo marca?", "Sí. Trabajamos con tu manual de marca, o con tu logotipo y colores si no tienes manual, y adaptamos cada pieza para que sea coherente con el resto."),
    ("¿Preparáis los archivos para imprenta?", "Sí. Entregamos los archivos con el perfil de color, las sangrías y el formato que pida la imprenta, además de una versión digital."),
    ("¿Diseñáis plantillas que pueda editar yo?", "Sí. Preparamos plantillas editables para redes, presentaciones o documentos, para que tu equipo cree contenido nuevo sin perder la imagen."),
]
fh, fs = faq(f_items)
add("/diseno-grafico/", "Diseño gráfico para empresas: packaging, papelería y redes | Trazzo",
    "Diseño gráfico para empresas: papelería, packaging, presentaciones, catálogos y plantillas para redes, coherentes con tu marca y listos para imprenta.",
    f"""<section class="hero"><div class="wrap two">
<div><p class="eyebrow">Diseño gráfico</p><h1>Diseño gráfico para empresas que cuidan su imagen</h1>
<p class="lead">Cada pieza que ve tu cliente habla de tu marca. Diseñamos materiales coherentes, claros y preparados para imprimir o publicar.</p>
<div class="actions"><a class="btn" href="/contacto/">Pedir propuesta</a></div></div>
<ul class="list"><li>Papelería y tarjetas</li><li>Packaging y etiquetas</li><li>Presentaciones comerciales</li><li>Catálogos y folletos</li><li>Cartelería y señalética</li><li>Plantillas para redes sociales</li></ul>
</div></section>
<section><div class="wrap"><h2>Piezas pensadas para su uso real</h2>
<div class="cards">
<div class="card"><h3>Packaging y etiquetas</h3><p>Diseño pensado para el lineal: qué ve el cliente primero, qué información necesita y cómo destacar frente a la competencia.</p></div>
<div class="card"><h3>Presentaciones</h3><p>Presentaciones comerciales y de empresa que se entienden sin ti delante, en plantilla editable.</p></div>
<div class="card"><h3>Redes sociales</h3><p>Plantillas y piezas para tus redes que mantienen la identidad aunque las publique cualquier persona del equipo.</p></div>
<div class="card"><h3>Material impreso</h3><p>Catálogos, folletos, cartelería y papelería con archivos listos para la imprenta.</p></div>
</div></div></section>
{proceso()}
<section><div class="wrap"><h2>Preguntas frecuentes sobre diseño gráfico</h2>{fh}</div></section>
""", schema=[fs, service_schema("Diseño gráfico", "Papelería, packaging, presentaciones, catálogos y plantillas para redes.", "/diseno-grafico/")],
    crumbs=[("Inicio", "/"), ("Diseño gráfico", "/diseno-grafico/")])

# ---------- Marketing digital
f_items = [
    ("¿Os encargáis de las redes sociales cada mes?", "Podemos preparar la estrategia, el calendario y las plantillas para que tu equipo publique, o encargarnos de la creación de contenido. Lo definimos según tu tiempo y tu presupuesto."),
    ("¿Hacéis SEO?", "Sí. Trabajamos la estructura de la web, los textos y los contenidos pensando en lo que busca tu cliente, y contamos con especialistas en SEO técnico para los proyectos que lo necesitan."),
    ("¿Cuándo se ven resultados?", "Las campañas pueden dar resultados en semanas; el SEO y la marca en redes suelen necesitar varios meses de trabajo constante. En el plan te decimos qué esperar y cómo lo vamos a medir."),
]
fh, fs = faq(f_items)
add("/marketing-digital/", "Marketing digital para pymes: estrategia, redes y SEO | Trazzo",
    "Marketing digital para pymes: plan de marketing, redes sociales, contenidos y SEO. Estrategia basada en tu cliente y tu competencia, con objetivos medibles.",
    f"""<section class="hero"><div class="wrap two">
<div><p class="eyebrow">Marketing digital</p><h1>Marketing digital para pymes, con un plan y con datos</h1>
<p class="lead">Publicar sin estrategia cansa y no vende. Te ayudamos a decidir a quién hablar, en qué canales y con qué mensajes, y a medir si funciona.</p>
<div class="actions"><a class="btn" href="/contacto/">Pedir propuesta</a></div></div>
<ul class="list"><li>Plan de marketing</li><li>Estrategia de redes sociales</li><li>Calendario y creación de contenidos</li><li>SEO y contenidos para la web</li><li>Campañas de lanzamiento</li><li>Medición y mejora</li></ul>
</div></section>
<section><div class="wrap two">
<div><h2>Primero la estrategia, después los canales</h2>
<p>Empezamos por entender a tu cliente: qué busca, dónde está y qué le convence. Con eso, y con lo que hace tu competencia, definimos los canales que tienen sentido para ti y los que no.</p></div>
<div><h2>Contenido que trabaja para ti</h2>
<p>Un buen artículo o una buena página de servicio sigue trayendo visitas meses después. Por eso cuidamos que tu web responda a lo que tus clientes buscan en Google.</p>
<p><a href="/blog/como-preparar-un-brief-de-marca/">Cómo preparar un brief para tu agencia →</a></p></div>
</div></section>
{proceso()}
<section><div class="wrap"><h2>Preguntas frecuentes sobre marketing digital</h2>{fh}</div></section>
""", schema=[fs, service_schema("Marketing digital", "Plan de marketing, redes sociales, contenidos y SEO para pymes.", "/marketing-digital/")],
    crumbs=[("Inicio", "/"), ("Marketing digital", "/marketing-digital/")])

# ---------- Estudios de mercado
f_items = [
    ("¿Qué es un estudio de mercado a medida?", "Es un análisis diseñado para una decisión concreta: dónde abrir, qué precio poner, si un producto tiene demanda o cómo se compara tu marca con la competencia. Partimos de tu objetivo y de la información que ya tienes."),
    ("¿Qué fuentes utilizas?", "Fuentes públicas oficiales (como el INE), datos de búsquedas en Google, información pública de la competencia, reseñas y, cuando hace falta, mystery shopping. Cada dato del informe lleva su fuente."),
    ("¿Qué recibo al final?", "Un Excel con todos los datos y sus fuentes, para que puedas comprobarlos y actualizarlos, y un informe en PDF con las conclusiones y recomendaciones."),
    ("¿Qué es el mystery shopping?", "Es contactar con la competencia como lo haría un cliente real, para conocer su precio, su atención y su proceso de venta. Se hace con un guion igual para todos y se registran los resultados."),
]
fh, fs = faq(f_items)
add("/estudios-de-mercado/", "Estudios de mercado a medida para empresas | Trazzo",
    "Estudios de mercado a medida: competencia, precios, demanda, ubicación y mystery shopping. Metodología aprobada antes de empezar y cada dato con su fuente.",
    f"""<section class="hero"><div class="wrap two">
<div><p class="eyebrow">Estudios de mercado</p><h1>Estudios de mercado a medida para decidir antes de invertir</h1>
<p class="lead">Antes de abrir un local, lanzar un producto o cambiar tus precios, conviene saber qué hay ahí fuera. Preparamos estudios con datos comprobables, pensados para una decisión concreta.</p>
<div class="actions"><a class="btn" href="/contacto/">Pedir propuesta</a></div></div>
<ul class="list"><li>Análisis de la competencia</li><li>Estudios de precios</li><li>Demanda y tendencias de búsqueda</li><li>Estudios de ubicación</li><li>Mystery shopping</li><li>Benchmark de marca y comunicación</li></ul>
</div></section>
<section><div class="wrap"><h2>Metodologías probadas, informes hechos a medida</h2>
<p class="lead">Tenemos metodologías ya diseñadas para cada tipo de estudio, pero ningún informe es igual a otro.</p>
<ol class="steps">
<li><h3>Tu objetivo</h3><p>Qué decisión tienes que tomar.</p></li>
<li><h3>Tu información</h3><p>Qué datos tienes ya, para no repetir trabajo.</p></li>
<li><h3>Tus preguntas</h3><p>Qué quieres saber o comparar.</p></li>
<li class="key"><h3>Metodología para aprobar</h3><p>Te proponemos fuentes, métodos y entregables. No empezamos sin tu visto bueno.</p></li>
<li><h3>El informe</h3><p>Excel con fuentes y PDF con conclusiones.</p></li>
</ol></div></section>
<section class="cream"><div class="wrap two">
<div><h2>Estudios de mercado para clínicas</h2>
<p>Para clínicas dentales, de estética, de fisioterapia o veterinarias que quieren abrir un centro, lanzar un tratamiento o revisar sus precios.</p>
<p><a class="btn coral" href="/estudios-de-mercado/clinicas/">Ver estudios para clínicas</a></p></div>
<div><h2>Cómo trato los datos</h2>
<ul class="list"><li>Cada dato lleva su fuente.</li><li>Separo los datos de las opiniones.</li><li>Digo cuándo un dato es una estimación.</li><li>Los datos de tu empresa no se usan para ningún otro cliente.</li></ul></div>
</div></section>
<section><div class="wrap"><h2>Preguntas frecuentes sobre estudios de mercado</h2>{fh}</div></section>
""", schema=[fs, service_schema("Estudios de mercado", "Análisis de competencia, precios, demanda, ubicación y mystery shopping.", "/estudios-de-mercado/")],
    crumbs=[("Inicio", "/"), ("Estudios de mercado", "/estudios-de-mercado/")])

# ---------- Clínicas
f_items = [
    ("¿Cómo se elige la mejor zona para abrir una clínica?", "Comparando varias zonas con los mismos criterios: población y su evolución, renta de los hogares, demanda del tratamiento, número de clínicas que ya hay y cómo están valoradas. Cada criterio tiene un peso que acordamos antes."),
    ("¿Cómo sé si un tratamiento nuevo tendrá demanda?", "Analizando cuánta gente lo busca en tu zona, cómo evoluciona esa búsqueda, cuántas clínicas lo ofrecen y a qué precio. Con eso se estima si hay hueco y a qué precio tiene sentido salir."),
    ("¿Hacéis mystery shopping en clínicas?", "Sí. Contactamos con las clínicas de la competencia como un paciente, con un guion común, para conocer precios, financiación, tiempos de respuesta y cómo presentan el presupuesto."),
]
fh, fs = faq(f_items)
add("/estudios-de-mercado/clinicas/", "Estudio de mercado para abrir una clínica | Trazzo",
    "Estudios de mercado para clínicas dentales, de estética, fisioterapia y veterinarias: ubicación, demanda, precios de la competencia y mystery shopping.",
    f"""<section class="hero"><div class="wrap two">
<div><p class="eyebrow">Estudios para clínicas</p><h1>Estudios de mercado para clínicas que van a crecer</h1>
<p class="lead">Para clínicas dentales, de estética, de fisioterapia, veterinarias y grupos sanitarios que van a abrir un centro, lanzar un tratamiento o revisar sus precios.</p>
<div class="actions"><a class="btn" href="/contacto/">Pedir propuesta</a></div></div>
<ul class="list"><li>¿Dónde abro la próxima clínica?</li><li>¿Hay demanda para este tratamiento?</li><li>¿Cuánto cobra la competencia y cómo financia?</li><li>¿Cómo atiende la competencia a un paciente?</li></ul>
</div></section>
<section><div class="wrap"><h2>Tipos de estudio para clínicas</h2>
<div class="cards">
<div class="card"><h3>Dónde abrir</h3><p>Ranking de zonas por población, renta, demanda y competencia.</p></div>
<div class="card"><h3>Viabilidad de un tratamiento</h3><p>Demanda en tu zona, oferta existente y precio de salida.</p></div>
<div class="card"><h3>Diagnóstico de captación</h3><p>Por qué no se llena la agenda: visibilidad, reseñas y proceso de primera visita.</p></div>
<div class="card"><h3>Precios y mystery shopping</h3><p>Precios, financiación y atención de la competencia, con guion común.</p></div>
<div class="card"><h3>Benchmark y previsión</h3><p>Cómo estás frente a la competencia y cuántos pacientes puedes esperar.</p></div>
</div>
<p style="margin-top:24px"><a href="/blog/estudio-de-mercado-para-abrir-una-clinica/">Qué datos mirar antes de abrir una clínica →</a></p></div></section>
<section class="cream"><div class="wrap"><h2>Preguntas frecuentes</h2>{fh}</div></section>
""", schema=[fs, service_schema("Estudios de mercado para clínicas", "Ubicación, demanda, precios y mystery shopping para clínicas.", "/estudios-de-mercado/clinicas/")],
    crumbs=[("Inicio", "/"), ("Estudios de mercado", "/estudios-de-mercado/"), ("Clínicas", "/estudios-de-mercado/clinicas/")])

# ---------- La agencia
add("/agencia/", "La agencia: quiénes somos y cómo trabajamos | Trazzo",
    "Trazzo es una agencia de diseño de marca y marketing para pymes fundada por Eva Moreno. Unimos diseño y análisis del mercado, en remoto para toda España.",
    """<section class="hero"><div class="wrap two">
<div><p class="eyebrow">La agencia</p><h1>Diseño y análisis, en la misma agencia</h1>
<p class="lead">Trazzo nació para unir dos cosas que suelen ir por separado: el diseño y el análisis del mercado. Nos gusta que una marca sea bonita, pero sobre todo que funcione.</p></div>
<div><p>Trabajamos con pymes, negocios que se lanzan y empresas que están creciendo. Nuestra forma de trabajar es sencilla: escuchamos, analizamos tu mercado, te proponemos un plan por escrito y, cuando lo apruebas, nos ponemos manos a la obra.</p>
<p>La agencia la dirige <b>Eva Moreno</b>, fundadora y directora creativa, que es tu persona de referencia en cada proyecto. Según lo que necesites, coordina a especialistas en SEO, desarrollo web o producción.</p>
<p>Trabajamos en remoto con empresas de toda España, por videollamada y correo.</p>
<p><a class="btn" href="/contacto/">Cuéntanos tu proyecto</a></p></div>
</div></section>
<section><div class="wrap"><h2>Lo que nos importa en cada proyecto</h2>
<div class="cards">
<div class="card"><h3>Intención</h3><p>Cada decisión de diseño tiene un motivo que te podemos explicar.</p></div>
<div class="card"><h3>Claridad</h3><p>Sabes desde el principio qué vas a recibir y cuándo.</p></div>
<div class="card"><h3>Datos con fuente</h3><p>Lo que afirmamos en un estudio se puede comprobar.</p></div>
<div class="card"><h3>Confidencialidad</h3><p>La información de tu empresa se queda en tu proyecto.</p></div>
</div></div></section>
""", crumbs=[("Inicio", "/"), ("La agencia", "/agencia/")], priority="0.6")

# ---------- Contacto (el enlace de correo se arma en el navegador)
add("/contacto/", "Contacto: pide tu propuesta | Trazzo",
    "Cuéntanos tu proyecto de marca, diseño, marketing o estudio de mercado y te respondemos en 48 horas con los siguientes pasos.",
    f"""<section class="hero"><div class="wrap two">
<div><p class="eyebrow">Contacto</p><h1>Cuéntanos tu proyecto</h1>
<p class="lead">Escríbenos y te respondemos en un máximo de 48 horas laborables. Si nos cuentas estos puntos, la primera respuesta ya será útil:</p>
<ul class="list"><li>Qué hace tu empresa y a quién vende.</li><li>Qué necesitas: marca, diseño, marketing o un estudio.</li><li>Para cuándo lo necesitas.</li><li>Si ya tienes marca, web o datos de partida.</li></ul></div>
<div class="card"><h2>Escríbenos</h2>
<p>Correo electrónico:</p><p class="mail" id="mail" style="font-size:20px">{MAIL}</p>
<p><a class="btn coral" id="mail-btn" href="#mail">Escribir un correo</a></p>
<p class="meta">Trabajamos en remoto con empresas de toda España. Las reuniones son por videollamada.</p></div>
</div></section>
<script>{{const m=document.getElementById('mail').textContent.trim();document.getElementById('mail-btn').href='mail'+'to:'+m+'?subject=Proyecto%20para%20Trazzo'}}</script>
""", crumbs=[("Inicio", "/"), ("Contacto", "/contacto/")], priority="0.7")

# ---------- Aviso legal
add("/aviso-legal/", "Aviso legal y privacidad | Trazzo",
    "Aviso legal y política de privacidad de la web de Trazzo.",
    f"""<section><div class="wrap"><div class="article">
<h1>Aviso legal y privacidad</h1>
<p><b>Titular:</b> Eva Moreno Castillo, que opera con la marca Trazzo. <b>NIF:</b> [completar]. <b>Correo:</b> {MAIL}.</p>
<h2>Uso de la web</h2><p>Esta web informa sobre los servicios de Trazzo. Los textos, imágenes y diseños son propiedad de Trazzo y no pueden reproducirse sin permiso.</p>
<h2>Datos personales</h2><p>Si nos escribes por correo, usamos tus datos solo para responderte y, si llegamos a trabajar juntos, para gestionar el proyecto. No los cedemos a terceros ni los usamos para enviarte publicidad. Puedes pedir que los borre escribiendo al correo de contacto.</p>
<h2>Cookies</h2><p>Esta web no usa cookies propias de seguimiento ni publicidad. Las tipografías se cargan desde Google Fonts.</p>
</div></div></section>
""", crumbs=[("Inicio", "/"), ("Aviso legal", "/aviso-legal/")], priority="0.2")

# ---------- Blog
POSTS = [
 dict(slug="como-preparar-un-brief-de-marca", title="Cómo preparar un brief de marca (con plantilla)",
  desc="Qué es un brief de marca, qué preguntas debe responder y una plantilla para preparar el tuyo antes de hablar con una diseñadora o agencia.",
  intro="Un buen brief ahorra semanas de idas y vueltas. Es el documento en el que cuentas quién eres, a quién te diriges y qué necesitas, para que quien diseñe tu marca empiece con buen pie.",
  body="""<h2>Qué es un brief de marca</h2>
<p>Es un documento corto, de una o dos páginas, que resume tu negocio y lo que esperas del proyecto. No hace falta que sea perfecto: hace falta que sea sincero y concreto.</p>
<h2>Las preguntas que debe responder</h2>
<h3>1. Tu negocio</h3><p>Qué haces, desde cuándo y qué te diferencia. Si no sabes qué te diferencia, dilo: es una de las cosas que se trabajan en el proyecto.</p>
<h3>2. Tu cliente</h3><p>A quién vendes. Cuanto más concreto, mejor: «familias jóvenes de la zona norte que buscan un dentista de confianza» es más útil que «todo el mundo».</p>
<h3>3. Tu competencia</h3><p>Tres o cuatro empresas con las que te comparan tus clientes, y qué te gusta y qué no de cómo se presentan.</p>
<h3>4. El objetivo del proyecto</h3><p>Por qué ahora: lanzamiento, cambio de público, crecimiento, una imagen que se ha quedado antigua…</p>
<h3>5. Lo que hay que conservar</h3><p>Si ya tienes marca, qué elementos reconocen tus clientes y no quieres perder.</p>
<h3>6. Entregables, plazo y presupuesto</h3><p>Qué necesitas recibir, para cuándo y qué presupuesto tienes previsto. Un rango orientativo basta.</p>
<h2>Plantilla de brief</h2>
<div class="tpl"><p><b>Empresa:</b> qué hacemos y desde cuándo.<br><b>Cliente ideal:</b> quién es, qué busca, qué le preocupa.<br><b>Competencia:</b> 3–4 nombres y qué opinamos de su imagen.<br><b>Objetivo:</b> qué queremos conseguir con este proyecto.<br><b>A conservar:</b> elementos actuales que funcionan.<br><b>Referencias:</b> marcas que nos gustan (de cualquier sector) y por qué.<br><b>Entregables:</b> logotipo, manual, papelería, redes, web…<br><b>Plazo:</b> fecha límite y por qué.<br><b>Presupuesto orientativo:</b> rango.</p></div>
<h2>Errores habituales</h2>
<ul><li>Pedir «algo moderno» sin explicar para quién.</li><li>Copiar a la competencia en vez de diferenciarse.</li><li>No decir qué hay que conservar de la marca actual.</li><li>Callarse el presupuesto: sin él, la propuesta no puede ajustarse a ti.</li></ul>
<p>¿Quieres que lo revisemos juntos? <a href="/contacto/">Escríbenos</a> y lo usamos como punto de partida.</p>"""),
 dict(slug="que-incluye-un-manual-de-marca", title="Qué incluye un manual de marca y por qué lo necesitas",
  desc="Las partes de un manual de marca (logotipo, colores, tipografías, tono y aplicaciones), para qué sirve y cuándo conviene hacerlo.",
  intro="El manual de marca es el documento que explica cómo se usa tu identidad. Sin él, cada persona aplica la marca a su manera y la imagen se va desdibujando.",
  body="""<h2>Para qué sirve</h2>
<p>Sirve para que tu marca se vea igual en una tarjeta, en Instagram, en la fachada o en una presentación, la haga quien la haga: tu equipo, una imprenta o una agencia.</p>
<h2>Las partes de un buen manual</h2>
<h3>Logotipo</h3><p>Versiones (principal, horizontal, símbolo), tamaño mínimo, zona de respeto alrededor y usos incorrectos.</p>
<h3>Colores</h3><p>La paleta con sus códigos para pantalla (RGB y hexadecimal) e impresión (CMYK o Pantone), y en qué proporción se usa cada color.</p>
<h3>Tipografías</h3><p>Qué tipografía va en títulos y cuál en textos, con tamaños y pesos de referencia.</p>
<h3>Tono de comunicación</h3><p>Cómo habla tu marca: tú o usted, frases cortas o largas, palabras que sí y que no.</p>
<h3>Elementos gráficos y fotografía</h3><p>Iconos, formas, texturas y el estilo de las fotos.</p>
<h3>Aplicaciones</h3><p>Ejemplos reales: papelería, redes sociales, firma de correo, presentaciones, señalética. Es la parte más útil para el día a día.</p>
<h2>¿Cuándo lo necesitas?</h2>
<ul><li>Cuando más de una persona crea contenido con tu marca.</li><li>Cuando trabajas con proveedores externos.</li><li>Cuando abres nuevas sedes o franquicias.</li><li>Después de un rediseño, para que el cambio se aplique bien.</li></ul>
<h2>Manual básico o completo</h2>
<p>Un negocio pequeño puede empezar con un manual básico: logotipo, colores, tipografías y unas pocas aplicaciones. Una empresa con varias sedes o franquicias necesita un manual completo con todas las aplicaciones y plantillas.</p>
<p>Si quieres uno para tu empresa, <a href="/branding/">mira cómo trabajamos el diseño de marca</a>.</p>"""),
 dict(slug="estudio-de-mercado-para-abrir-una-clinica", title="Estudio de mercado para abrir una clínica: qué datos mirar",
  desc="Los datos que conviene analizar antes de abrir una clínica dental, de estética o de fisioterapia: población, renta, demanda, competencia y precios.",
  intro="Abrir una clínica es una inversión importante. Antes de firmar un local, conviene comparar varias zonas con los mismos criterios y con datos que se puedan comprobar.",
  body="""<h2>1. Población y su evolución</h2>
<p>Cuánta gente vive en la zona y cómo cambia. El padrón del INE permite ver la población por municipio y su evolución. Importa también la edad: no es lo mismo una clínica de ortodoncia infantil que una de implantes.</p>
<h2>2. Renta de los hogares</h2>
<p>El Atlas de distribución de renta de los hogares del INE da la renta media por municipio y, en muchas ciudades, por sección censal. Es clave para tratamientos de precio alto o que no cubre el seguro.</p>
<h2>3. Demanda del tratamiento</h2>
<p>Las búsquedas en Google indican cuánta gente busca un tratamiento en una zona y si esa búsqueda crece. Herramientas como Google Trends o el Planificador de palabras clave ayudan a estimarlo.</p>
<h2>4. Competencia</h2>
<p>Cuántas clínicas hay ya, qué ofrecen y cómo las valoran sus pacientes. Los registros oficiales de centros sanitarios de cada comunidad autónoma, Google Maps y las reseñas permiten hacer el mapa.</p>
<h2>5. Precios y financiación</h2>
<p>Qué cobra la competencia por los tratamientos principales y qué facilidades de pago ofrece. Aquí el mystery shopping, contactar como un paciente con un guion común, da información que no está en las webs.</p>
<h2>Cómo juntar todo</h2>
<p>Lo más útil es un ranking: cada zona recibe una puntuación en cada criterio y cada criterio tiene un peso acordado antes de empezar. Así la decisión no depende de impresiones y se puede explicar a socios o al banco.</p>
<p>Si estás valorando abrir o lanzar un tratamiento, <a href="/estudios-de-mercado/clinicas/">mira cómo trabajamos los estudios para clínicas</a>.</p>"""),
]
cards = ""
for p in POSTS:
    path = f"/blog/{p['slug']}/"
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
           "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "es",
           "author": {"@type": "Person", "name": "Eva Moreno", "url": BASE + "/agencia/"},
           "publisher": {"@id": BASE + "/#trazzo"}, "mainEntityOfPage": BASE + path, "image": BASE + "/img/og-trazzo.png"}
    add(path, p["title"] + " | Trazzo", p["desc"],
        f"""<section><div class="wrap"><div class="article"><h1>{p['title']}</h1>
<p class="meta">Por Eva Moreno, directora creativa de Trazzo · {datetime.date.fromisoformat(TODAY).strftime('%d/%m/%Y')}</p>
<p class="lead">{p['intro']}</p>{p['body']}</div></div></section>""",
        schema=[art], crumbs=[("Inicio", "/"), ("Blog", "/blog/"), (p["title"], path)], kind="article", priority="0.6")
    cards += f'<div class="card"><h3>{p["title"]}</h3><p>{p["desc"]}</p><a class="more" href="{path}">Leer →</a></div>'
add("/blog/", "Blog de marca, diseño y marketing para pymes | Trazzo",
    "Guías prácticas sobre diseño de marca, manual de marca, marketing digital y estudios de mercado para pymes.",
    f"""<section class="hero"><div class="wrap"><p class="eyebrow">Blog</p><h1>Guías prácticas de marca y marketing</h1>
<p class="lead">Artículos para tomar mejores decisiones sobre tu marca, tu comunicación y tu mercado.</p>
<div class="cards">{cards}</div></div></section>""",
    crumbs=[("Inicio", "/"), ("Blog", "/blog/")], priority="0.7")

NOTFOUND = page("/404.html", "Página no encontrada | Trazzo", "La página que buscas no existe.",
    """<section class="hero"><div class="wrap"><h1>Esta página no existe</h1><p class="lead">Puede que el enlace haya cambiado.</p>
<div class="actions"><a class="btn" href="/">Ir al inicio</a></div></div></section>""").replace('content="index,follow"', 'content="noindex"')

def write(rel, content):
    full = os.path.join(OUT, rel.lstrip("/"))
    if full.endswith("/"): full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

for p in PAGES:
    assert len(p["title"]) <= 70, (p["path"], len(p["title"]))
    assert len(p["desc"]) <= 160, (p["path"], len(p["desc"]))
    write(p["path"], page(p["path"], p["title"], p["desc"], p["body"], p["schema"], p["crumbs"], p["kind"]))
write("/404.html", NOTFOUND)
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{BASE}{p['path']}</loc><lastmod>{p['lastmod']}</lastmod><priority>{p['priority']}</priority></url>\n" for p in PAGES) + "</urlset>\n"
write("/sitemap.xml", sm)
write("/CNAME", BASE.split("//")[1] + "\n")
write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print(f"{len(PAGES)} páginas generadas con dominio {BASE}; correo: {MAIL}")
