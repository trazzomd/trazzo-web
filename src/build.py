#!/usr/bin/env python3
"""Genera la web estática de Trazzo en ../docs.

Uso:  python3 src/build.py
- El correo de contacto se lee de src/contacto.txt (o de la variable CONTACT_MAIL).
- Los clientes se leen de src/clientes.json. Si la lista está vacía, la sección no aparece.
- BASE_URL es el dominio final (para canonical, sitemap y datos estructurados).
Cada página es una entrada en PAGES. Para añadir una página o un artículo,
añade una entrada y vuelve a ejecutar el script.
"""
import json, os, datetime, html

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get("BASE_URL", "https://agenciatrazzo.com").rstrip("/")
_MAIL_FILE = os.path.join(HERE, "contacto.txt")
_mail_from_file = open(_MAIL_FILE, encoding="utf-8").read().strip() if os.path.exists(_MAIL_FILE) else ""
MAIL = os.environ.get("CONTACT_MAIL") or _mail_from_file or "correo-pendiente"
_CLI_FILE = os.path.join(HERE, "clientes.json")
CLIENTES = json.load(open(_CLI_FILE, encoding="utf-8")) if os.path.exists(_CLI_FILE) else []
if os.environ.get("PREVIEW_CLIENTES"):  # solo para ver cómo queda la sección en local
    CLIENTES = [{"nombre": n} for n in os.environ["PREVIEW_CLIENTES"].split(",")]
OUT = os.path.join(HERE, "..", "docs")
TODAY = datetime.date(2026, 12, 26).isoformat()

NAV = [("/branding/", "Branding"), ("/diseno-grafico/", "Diseño gráfico"),
       ("/marketing-digital/", "Marketing digital"), ("/estudios-de-mercado/", "Estudios de mercado"),
       ("/agencia/", "La agencia"), ("/blog/", "Blog")]

ORG = {
    "@context": "https://schema.org", "@type": "ProfessionalService", "@id": BASE + "/#trazzo",
    "name": "Trazzo", "url": BASE + "/", "email": MAIL, "logo": BASE + "/img/trazzo-logo.png",
    "image": BASE + "/img/og-trazzo.png",
    "slogan": "Diseño con intención y marketing con resultados",
    "description": "Agencia de branding, diseño gráfico, marketing digital y estudios de mercado para pymes y negocios en crecimiento. Trabajamos en remoto para toda España.",
    "areaServed": {"@type": "Country", "name": "España"}, "knowsLanguage": ["es", "en"],
    "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
                   ["Diseño de identidad de marca", "Diseño gráfico", "Marketing digital", "Estudios de mercado"]],
}

def esc(s): return html.escape(s, quote=True)

# Subrayado de pincel para destacar una palabra del titular
BRUSH = '<svg viewBox="0 0 300 30" preserveAspectRatio="none" aria-hidden="true"><path d="M4 20 C 70 6, 150 4, 296 14" stroke="#FF915F" stroke-width="7" fill="none" stroke-linecap="round" class="draw"/></svg>'
def hl(word): return f'<span class="hl">{word}{BRUSH}</span>'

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
<meta name="theme-color" content="#111111">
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
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
<header class="top"><div class="wrap nav" id="nav">
<a class="logo" href="/" aria-label="Trazzo, inicio"><img src="/img/trazzo-logo-blanco.png" alt="Trazzo" width="600" height="123"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="menu" id="menu-btn">Menú</button>
<ul id="menu">{nav}</ul>
<a class="btn coral cta" href="/contacto/">Hablemos</a>
</div></header>
<main id="main">
{crumb_html}
{body}
</main>
<section class="cta-band"><div class="wrap row">
<h2>¿Tienes un proyecto en mente? Hablemos.</h2>
<div><p style="max-width:34ch;font-size:18px">Cuéntanos qué necesitas y te respondemos en 48 horas con los siguientes pasos.</p>
<a class="btn" href="/contacto/">Cuéntanos tu proyecto</a></div>
</div></section>
<footer><div class="wrap">
<div class="cols">
<div><img src="/img/trazzo-logo-blanco.png" alt="Trazzo" width="600" height="123" loading="lazy">
<p>Agencia de diseño y marketing.<br>Diseño con intención y marketing con resultados.<br>Trabajamos en remoto con empresas de toda España.</p>
<p class="mail">{MAIL}</p></div>
<div><h3>Servicios</h3><ul>
<li><a href="/branding/">Diseño de marca</a></li><li><a href="/diseno-grafico/">Diseño gráfico</a></li>
<li><a href="/marketing-digital/">Marketing digital</a></li><li><a href="/estudios-de-mercado/">Estudios de mercado</a></li></ul></div>
<div><h3>Trazzo</h3><ul>
<li><a href="/agencia/">La agencia</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contacto/">Contacto</a></li>
<li><a href="/aviso-legal/">Aviso legal y privacidad</a></li></ul></div>
</div>
<p class="legal">© 2026 Trazzo</p>
</div></footer>
<script>{{const b=document.getElementById('menu-btn'),n=document.getElementById('nav');b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.12}}):null;
document.querySelectorAll('.reveal').forEach(el=>io?io.observe(el):el.classList.add('in'))}}</script>
</body>
</html>
"""

def faq(items):
    h = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"
    s = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return h, s

def faq_section(title, fh, cls=""):
    return f'<section class="{cls}"><div class="wrap two"><div><p class="eyebrow">Dudas</p><h2>{title}</h2></div><div class="reveal">{fh}</div></div></section>'

def service_schema(name, desc, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "provider": {"@id": BASE + "/#trazzo"}, "areaServed": {"@type": "Country", "name": "España"}, "url": BASE + path}

def page_hero(eyebrow, h1, lead, chips, cta="Pedir propuesta"):
    ch = "".join(f'<span class="chip">{c}</span>' for c in chips)
    return f"""<section class="page-hero"><div class="wrap two">
<div><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="actions"><a class="btn coral" href="/contacto/">{cta}</a></div></div>
<div class="chips" aria-label="Qué incluye">{ch}</div>
</div></section>"""

PROCESS = """<ol class="steps">
<li class="reveal"><h3>Nos cuentas tu objetivo</h3><p>Qué quieres conseguir, para quién y con qué plazo.</p></li>
<li class="reveal"><h3>Revisamos lo que ya tienes</h3><p>Tu marca actual, tus datos, tu competencia y lo que ya funciona.</p></li>
<li class="key reveal"><h3>Te proponemos un plan</h3><p>Alcance, fases y entregables por escrito. No empezamos hasta que lo apruebas.</p></li>
<li class="reveal"><h3>Trabajamos por fases</h3><p>Ves avances en cada fase y das tu opinión antes de seguir.</p></li>
<li class="reveal"><h3>Entregamos y explicamos</h3><p>Archivos finales listos para usar y una guía para que tu equipo los aplique.</p></li>
</ol>"""

def proceso(title="Así trabajamos contigo"):
    return f'''<section class="cream"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Proceso</p><h2>{title}</h2></div>
<p class="lead">Un método claro, con un plan aprobado por escrito antes de empezar. Sin sorpresas.</p></div>
{PROCESS}</div></section>'''

def clientes_section(cls="cream"):
    if not CLIENTES:
        return ""
    items = ""
    for c in CLIENTES:
        inner = (f'<img src="{c["logo"]}" alt="{esc(c["nombre"])}" loading="lazy">' if c.get("logo")
                 else f'<span class="word">{esc(c["nombre"])}</span>')
        items += f'<div class="client reveal">{inner}</div>'
    return f'''<section class="{cls}"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Clientes</p><h2>Han confiado en nosotros</h2></div>
<p class="lead">Empresas con las que hemos trabajado en marca, diseño, marketing y estudios de mercado.</p></div>
<div class="clients">{items}</div></div></section>'''

PAGES = []
def add(path, title, desc, body, schema=None, crumbs=None, kind="website", lastmod=TODAY, priority="0.8"):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, schema=schema, crumbs=crumbs, kind=kind, lastmod=lastmod, priority=priority))

# ---------- Ilustraciones (SVG con la paleta de la marca)
HERO_ART = """<svg class="art" viewBox="0 0 560 560" role="img" aria-label="Ilustración de formas y trazos en coral, crema y blanco">
<defs>
 <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="2.4" fill="#FFF3EC" opacity=".55"/></pattern>
 <linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFB089"/><stop offset="1" stop-color="#FF7F45"/></linearGradient>
</defs>
<rect x="18" y="34" width="176" height="176" fill="url(#dots)"/>
<g class="float-c"><circle cx="322" cy="250" r="196" fill="url(#g1)"/></g>
<g class="float-b"><path d="M120 470 A 200 200 0 0 1 320 270" stroke="#FFF3EC" stroke-width="2.5" fill="none" stroke-dasharray="6 10"/></g>
<g class="float-a">
 <rect x="62" y="300" width="230" height="168" rx="22" fill="#FFF3EC"/>
 <rect x="86" y="326" width="76" height="76" rx="38" fill="#111"/>
 <rect x="178" y="330" width="90" height="12" rx="6" fill="#111"/>
 <rect x="178" y="354" width="70" height="10" rx="5" fill="#FF915F"/>
 <rect x="178" y="374" width="84" height="10" rx="5" fill="#E9D8CD"/>
 <rect x="86" y="420" width="38" height="26" rx="8" fill="#FF915F"/><rect x="132" y="420" width="38" height="26" rx="8" fill="#111"/><rect x="178" y="420" width="38" height="26" rx="8" fill="#E9D8CD"/>
</g>
<g class="float-b">
 <rect x="372" y="64" width="150" height="112" rx="20" fill="#111" stroke="#2b2b2b"/>
 <polyline points="392,150 420,128 446,138 474,104 502,92" fill="none" stroke="#FF915F" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" class="draw"/>
 <circle cx="502" cy="92" r="7" fill="#FFF3EC"/>
 <rect x="392" y="80" width="56" height="8" rx="4" fill="#555"/>
</g>
<path d="M300 520 C 360 430, 460 470, 520 380" stroke="#111" stroke-width="16" fill="none" stroke-linecap="round" class="draw"/>
<g class="float-a">
 <line x1="300" y1="520" x2="246" y2="470" stroke="#FFF3EC" stroke-width="2"/><line x1="520" y1="380" x2="548" y2="318" stroke="#FFF3EC" stroke-width="2"/>
 <rect x="239" y="463" width="14" height="14" fill="#111" stroke="#FFF3EC" stroke-width="2"/><rect x="541" y="311" width="14" height="14" fill="#111" stroke="#FFF3EC" stroke-width="2"/>
 <circle cx="300" cy="520" r="9" fill="#FF915F" stroke="#FFF3EC" stroke-width="2"/><circle cx="520" cy="380" r="9" fill="#FF915F" stroke="#FFF3EC" stroke-width="2"/>
</g>
<g class="float-c"><path d="M470 232 l10 26 26 10 -26 10 -10 26 -10 -26 -26 -10 26 -10z" fill="#FFF3EC"/></g>
<g class="float-a"><path d="M86 230 l6 16 16 6 -16 6 -6 16 -6 -16 -16 -6 16 -6z" fill="#FF915F"/></g>
</svg>"""

ICONS = {
 "analisis": '<svg class="ico" viewBox="0 0 56 56" aria-hidden="true"><circle cx="24" cy="24" r="15" fill="none" stroke="#FF915F" stroke-width="4"/><line x1="35" y1="35" x2="48" y2="48" stroke="#FFF3EC" stroke-width="5" stroke-linecap="round"/></svg>',
 "plan": '<svg class="ico" viewBox="0 0 56 56" aria-hidden="true"><rect x="8" y="6" width="40" height="44" rx="8" fill="none" stroke="#FFF3EC" stroke-width="4"/><path d="M17 29l7 7 14-15" fill="none" stroke="#FF915F" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "persona": '<svg class="ico" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="19" r="10" fill="#FF915F"/><path d="M9 50c2-11 10-17 19-17s17 6 19 17" fill="none" stroke="#FFF3EC" stroke-width="4" stroke-linecap="round"/></svg>',
 "entrega": '<svg class="ico" viewBox="0 0 56 56" aria-hidden="true"><path d="M28 6l20 11v22L28 50 8 39V17z" fill="none" stroke="#FFF3EC" stroke-width="4" stroke-linejoin="round"/><path d="M8 17l20 11 20-11M28 28v22" fill="none" stroke="#FF915F" stroke-width="4" stroke-linejoin="round"/></svg>',
}

SERVICIOS = [
 ("/branding/", "Diseño de marca", "Logotipo, paleta, tipografías, tono y manual. Una identidad coherente que tu equipo sabe aplicar."),
 ("/diseno-grafico/", "Diseño gráfico", "Papelería, packaging, presentaciones, catálogos y plantillas para redes con tu identidad."),
 ("/marketing-digital/", "Marketing digital", "Estrategia, redes sociales, contenidos y SEO para que te encuentren los clientes que buscas."),
 ("/estudios-de-mercado/", "Estudios de mercado", "Competencia, precios, demanda y mystery shopping antes de lanzar, abrir o cambiar."),
]
svc_rows = "".join(f'<li class="reveal"><a href="{u}"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p><span class="go" aria-hidden="true">→</span></a></li>'
                   for i, (u, t, d) in enumerate(SERVICIOS))
marquee_items = "".join(f"<span>{t}</span>" for t in ["Branding", "Identidad visual", "Diseño gráfico", "Packaging", "Redes sociales", "SEO", "Estrategia", "Estudios de mercado"])

# ---------- Inicio
add("/", "Trazzo · Agencia de branding y marketing para pymes",
    "Agencia de branding y marketing para pymes: diseño de marca, diseño gráfico, marketing digital y estudios de mercado. Proyectos a medida en toda España.",
    f"""<section class="hero"><div class="wrap grid">
<div><p class="eyebrow">Agencia de diseño y marketing</p>
<h1>Marcas con intención para pymes que quieren {hl('crecer')}</h1>
<p class="lead">En Trazzo creamos marcas, piezas gráficas y estrategias de marketing que tienen un porqué. Primero entendemos tu mercado; después lo convertimos en una imagen y un plan que funcionan.</p>
<div class="actions"><a class="btn coral" href="/contacto/">Cuéntanos tu proyecto</a><a class="btn ghost" href="#servicios">Ver servicios</a></div>
<p class="note">Para pymes, negocios que se lanzan y marcas en crecimiento. En remoto, para toda España.</p></div>
{HERO_ART}
</div></section>
<div class="marquee" aria-hidden="true"><div class="track">{marquee_items}{marquee_items}</div></div>
<section id="servicios"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Servicios</p><h2>Todo lo que necesita tu marca</h2></div>
<p class="lead">Del análisis al lanzamiento, en un mismo equipo. Contrata un servicio o el proyecto completo.</p></div>
<ul class="svc">{svc_rows}</ul></div></section>
<section class="dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Por qué Trazzo</p><h2>Diseño con intención: cada decisión tiene un motivo</h2></div>
<p class="lead">Muchas marcas se diseñan solo por gusto. En Trazzo cada color, mensaje y canal sale de entender a tu cliente y a tu competencia.</p></div>
<div class="pillars">
<div class="pillar reveal">{ICONS['analisis']}<h3>Análisis antes de diseñar</h3><p>Estudiamos tu mercado, tu competencia y a tu cliente antes de proponer nada.</p></div>
<div class="pillar reveal">{ICONS['plan']}<h3>Plan aprobado por escrito</h3><p>Sabes qué vas a recibir, en qué fases y en qué plazo.</p></div>
<div class="pillar reveal">{ICONS['persona']}<h3>Una persona de referencia</h3><p>Un único interlocutor de principio a fin, que coordina a los especialistas de cada proyecto.</p></div>
<div class="pillar reveal">{ICONS['entrega']}<h3>Listo para usar</h3><p>Archivos finales, plantillas y una guía para que tu equipo lo aplique.</p></div>
</div></div></section>
{clientes_section("")}
{proceso()}
""", crumbs=None, priority="1.0")

# ---------- Branding
f_items = [
    ("¿Qué incluye un proyecto de identidad de marca?", "Normalmente: análisis de tu mercado y competencia, concepto de marca, logotipo y sus versiones, paleta de colores, tipografías, tono de comunicación y un manual de marca con ejemplos de aplicación. El alcance exacto lo cerramos en la propuesta."),
    ("¿Cuánto tarda un proyecto de branding?", "Depende del alcance. Un logotipo con su sistema básico suele llevar unas semanas; una identidad completa con manual, algo más. En la propuesta te damos un calendario por fases."),
    ("¿Se puede renovar una marca sin empezar de cero?", "Sí. Un rediseño puede conservar lo que tus clientes ya reconocen, como un color o un símbolo, y modernizar el resto. Lo decidimos juntos después de revisar tu marca actual."),
    ("¿Qué archivos recibo al final?", "El logotipo en todos los formatos (vectorial, PNG, versiones en color, blanco y negro), la paleta con sus códigos, las tipografías y el manual de marca en PDF."),
]
fh, fs = faq(f_items)
add("/branding/", "Diseño de identidad de marca para pymes | Trazzo",
    "Diseño de logotipo, identidad visual y manual de marca para pymes. Analizamos tu mercado antes de diseñar y trabajamos con un plan aprobado.",
    page_hero("Diseño de marca", "Diseño de identidad de marca para pymes",
              "Una marca no es solo un logotipo: es cómo te reconocen, qué transmites y cómo lo aplica tu equipo cada día. Diseñamos identidades coherentes, basadas en tu mercado y fáciles de usar.",
              ["Análisis de mercado", "Concepto y posicionamiento", "Logotipo y versiones", "Paleta y tipografías", "Tono de comunicación", "Manual de marca"])
    + f"""<section><div class="wrap two">
<div class="reveal"><h2>¿Cuándo necesitas trabajar tu marca?</h2>
<p>Cuando vas a lanzar un negocio, cuando tu imagen ya no refleja lo que haces, cuando creces y cada equipo aplica la marca a su manera, o cuando quieres llegar a un público nuevo.</p>
<p>En todos los casos empezamos igual: entender a quién te diriges y cómo se presenta tu competencia. Así la marca no solo es bonita, también te diferencia.</p></div>
<div class="reveal"><h2>Un manual para que tu imagen sea siempre la misma</h2>
<p>El manual recoge cómo usar el logotipo, los colores, las tipografías y el tono, con ejemplos reales: redes, papelería, documentos, señalética. Es la herramienta que evita que cada persona improvise.</p>
<p><a class="btn ghost" href="/blog/que-incluye-un-manual-de-marca/">Qué incluye un manual de marca</a></p></div>
</div></section>
{proceso("Cómo diseñamos tu marca")}
{faq_section("Preguntas frecuentes sobre diseño de marca", fh)}
""", schema=[fs, service_schema("Diseño de identidad de marca", "Logotipo, identidad visual y manual de marca.", "/branding/")],
    crumbs=[("Inicio", "/"), ("Diseño de marca", "/branding/")])

# ---------- Diseño gráfico
f_items = [
    ("¿Diseñáis piezas si ya tengo marca?", "Sí. Trabajamos con tu manual de marca, o con tu logotipo y colores si no tienes manual, y adaptamos cada pieza para que sea coherente con el resto."),
    ("¿Preparáis los archivos para imprenta?", "Sí. Entregamos los archivos con el perfil de color, las sangrías y el formato que pida la imprenta, además de una versión digital."),
    ("¿Diseñáis plantillas que pueda editar yo?", "Sí. Preparamos plantillas editables para redes, presentaciones o documentos, para que tu equipo cree contenido nuevo sin perder la imagen."),
]
fh, fs = faq(f_items)
add("/diseno-grafico/", "Diseño gráfico para pymes: packaging, papelería y redes | Trazzo",
    "Diseño gráfico para pymes: papelería, packaging, presentaciones, catálogos y plantillas para redes, coherentes con tu marca y listos para imprenta.",
    page_hero("Diseño gráfico", "Diseño gráfico que cuida cada detalle",
              "Cada pieza que ve tu cliente habla de tu marca. Diseñamos materiales coherentes, claros y preparados para imprimir o publicar.",
              ["Papelería", "Packaging y etiquetas", "Presentaciones", "Catálogos y folletos", "Cartelería", "Plantillas para redes"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Qué diseñamos</p><h2>Piezas pensadas para su uso real</h2></div></div>
<div class="cards">
<div class="card reveal"><h3>Packaging y etiquetas</h3><p>Diseño pensado para el punto de venta: qué ve el cliente primero, qué información necesita y cómo destacar frente a la competencia.</p></div>
<div class="card reveal"><h3>Presentaciones</h3><p>Presentaciones comerciales y de empresa que se entienden sin nadie delante, en plantilla editable.</p></div>
<div class="card reveal"><h3>Redes sociales</h3><p>Plantillas y piezas que mantienen la identidad aunque las publique cualquier persona del equipo.</p></div>
<div class="card reveal"><h3>Material impreso</h3><p>Catálogos, folletos, cartelería y papelería con archivos listos para la imprenta.</p></div>
</div></div></section>
{proceso()}
{faq_section("Preguntas frecuentes sobre diseño gráfico", fh)}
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
    page_hero("Marketing digital", "Marketing digital para pymes, con un plan y con datos",
              "Publicar sin estrategia cansa y no vende. Te ayudamos a decidir a quién hablar, en qué canales y con qué mensajes, y a medir si funciona.",
              ["Plan de marketing", "Estrategia de redes", "Creación de contenidos", "SEO", "Campañas de lanzamiento", "Medición y mejora"])
    + f"""<section><div class="wrap two">
<div class="reveal"><h2>Primero la estrategia, después los canales</h2>
<p>Empezamos por entender a tu cliente: qué busca, dónde está y qué le convence. Con eso, y con lo que hace tu competencia, definimos los canales que tienen sentido para ti y los que no.</p></div>
<div class="reveal"><h2>Contenido que trabaja para ti</h2>
<p>Un buen artículo o una buena página de servicio sigue trayendo visitas meses después. Por eso cuidamos que tu web responda a lo que tus clientes buscan en Google.</p>
<p><a class="btn ghost" href="/blog/como-preparar-un-brief-de-marca/">Cómo preparar un brief</a></p></div>
</div></section>
{proceso()}
{faq_section("Preguntas frecuentes sobre marketing digital", fh)}
""", schema=[fs, service_schema("Marketing digital", "Plan de marketing, redes sociales, contenidos y SEO.", "/marketing-digital/")],
    crumbs=[("Inicio", "/"), ("Marketing digital", "/marketing-digital/")])

# ---------- Estudios de mercado
f_items = [
    ("¿Qué es un estudio de mercado a medida?", "Es un análisis diseñado para una decisión concreta: dónde abrir, qué precio poner, si un producto o servicio tiene demanda o cómo se compara tu marca con la competencia. Partimos de tu objetivo y de la información que ya tienes."),
    ("¿Qué fuentes utilizáis?", "Fuentes públicas oficiales (como el INE), datos de búsquedas en Google, información pública de la competencia, reseñas y, cuando hace falta, mystery shopping. Cada dato del informe lleva su fuente."),
    ("¿Qué recibo al final?", "Un Excel con todos los datos y sus fuentes, para que puedas comprobarlos y actualizarlos, y un informe en PDF con las conclusiones y recomendaciones."),
    ("¿Qué es el mystery shopping?", "Es contactar con la competencia como lo haría un cliente real, para conocer su precio, su atención y su proceso de venta. Se hace con un guion igual para todos y se registran los resultados."),
]
fh, fs = faq(f_items)
add("/estudios-de-mercado/", "Estudios de mercado a medida para pymes | Trazzo",
    "Estudios de mercado para pymes: competencia, precios, demanda, ubicación y mystery shopping. Metodología aprobada antes de empezar y cada dato con su fuente.",
    page_hero("Estudios de mercado", "Estudios de mercado para decidir antes de invertir",
              "Antes de abrir un local, lanzar un producto o cambiar tus precios, conviene saber qué hay ahí fuera. Preparamos estudios con datos comprobables, pensados para una decisión concreta.",
              ["Competencia", "Precios", "Demanda y tendencias", "Ubicación", "Mystery shopping", "Benchmark de marca"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Tipos de estudio</p><h2>Una pregunta, un estudio</h2></div>
<p class="lead">Cada estudio responde a una decisión concreta de tu empresa.</p></div>
<div class="cards">
<div class="card reveal"><h3>Dónde abrir</h3><p>Comparamos zonas con los mismos criterios: población, renta, demanda y competencia, y las ordenamos en un ranking.</p></div>
<div class="card reveal"><h3>Viabilidad de un producto o servicio</h3><p>Demanda, oferta existente y precio de salida antes de lanzar algo nuevo.</p></div>
<div class="card reveal"><h3>Diagnóstico de captación</h3><p>Por qué no llegan clientes: visibilidad, reseñas y cómo es el primer contacto con tu empresa.</p></div>
<div class="card reveal"><h3>Precios y mystery shopping</h3><p>Precios, condiciones y atención de la competencia, con un guion común para todos.</p></div>
<div class="card reveal"><h3>Benchmark y previsión</h3><p>Cómo estás frente a tu competencia y qué volumen de clientes puedes esperar.</p></div>
</div></div></section>
<section class="cream"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Metodología</p><h2>Metodologías probadas, informes a medida</h2></div>
<p class="lead">Tenemos metodologías ya diseñadas para cada tipo de estudio, pero ningún informe es igual a otro.</p></div>
<ol class="steps">
<li class="reveal"><h3>Tu objetivo</h3><p>Qué decisión tienes que tomar.</p></li>
<li class="reveal"><h3>Tu información</h3><p>Qué datos tienes ya, para no repetir trabajo.</p></li>
<li class="reveal"><h3>Tus preguntas</h3><p>Qué quieres saber o comparar.</p></li>
<li class="key reveal"><h3>Metodología para aprobar</h3><p>Te proponemos fuentes, métodos y entregables. No empezamos sin tu visto bueno.</p></li>
<li class="reveal"><h3>El informe</h3><p>Excel con fuentes y PDF con conclusiones.</p></li>
</ol></div></section>
<section class="dark"><div class="wrap two">
<div><p class="eyebrow">Rigor</p><h2>Cómo tratamos los datos</h2></div>
<ul class="list reveal"><li>Cada dato lleva su fuente.</li><li>Separamos los datos de las opiniones.</li><li>Indicamos cuándo un dato es una estimación.</li><li>Los datos de tu empresa no se usan para ningún otro cliente.</li></ul>
</div></section>
{faq_section("Preguntas frecuentes sobre estudios de mercado", fh)}
""", schema=[fs, service_schema("Estudios de mercado", "Análisis de competencia, precios, demanda, ubicación y mystery shopping.", "/estudios-de-mercado/")],
    crumbs=[("Inicio", "/"), ("Estudios de mercado", "/estudios-de-mercado/")])

# ---------- La agencia
add("/agencia/", "La agencia: quiénes somos y cómo trabajamos | Trazzo",
    "Trazzo es una agencia de branding y marketing para pymes que une diseño y análisis del mercado. Trabajamos en remoto para toda España.",
    page_hero("La agencia", "Diseño y análisis, en la misma agencia",
              "Trazzo nació para unir dos cosas que suelen ir por separado: el diseño y el análisis del mercado. Nos gusta que una marca sea bonita, pero sobre todo que funcione.",
              ["Diseño de marca", "Diseño gráfico", "Marketing digital", "Estudios de mercado"], cta="Cuéntanos tu proyecto")
    + """<section><div class="wrap two">
<div class="reveal"><p class="eyebrow">Cómo somos</p><h2>Un equipo cercano, con un método claro</h2></div>
<div class="reveal"><p class="lead">Trabajamos con pymes y negocios que se lanzan, que están creciendo o que quieren renovar su imagen. Escuchamos, analizamos tu mercado, te proponemos un plan por escrito y, cuando lo apruebas, nos ponemos manos a la obra.</p>
<p>Cada proyecto tiene una dirección creativa que es tu persona de referencia de principio a fin. Según lo que necesites, coordina a especialistas en SEO, desarrollo web o producción.</p>
<p>Trabajamos en remoto con empresas de toda España, por videollamada y correo.</p></div>
</div></section>
<section class="dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Valores</p><h2>Lo que nos importa en cada proyecto</h2></div></div>
<div class="pillars">
<div class="pillar reveal">""" + ICONS['analisis'] + """<h3>Intención</h3><p>Cada decisión de diseño tiene un motivo que te podemos explicar.</p></div>
<div class="pillar reveal">""" + ICONS['plan'] + """<h3>Claridad</h3><p>Sabes desde el principio qué vas a recibir y cuándo.</p></div>
<div class="pillar reveal">""" + ICONS['entrega'] + """<h3>Datos con fuente</h3><p>Lo que afirmamos en un estudio se puede comprobar.</p></div>
<div class="pillar reveal">""" + ICONS['persona'] + """<h3>Confidencialidad</h3><p>La información de tu empresa se queda en tu proyecto.</p></div>
</div></div></section>
""" + clientes_section("cream"),
    crumbs=[("Inicio", "/"), ("La agencia", "/agencia/")], priority="0.6")

# ---------- Contacto (el enlace de correo se arma en el navegador)
add("/contacto/", "Contacto: pide tu propuesta | Trazzo",
    "Cuéntanos tu proyecto de marca, diseño, marketing o estudio de mercado y te respondemos en 48 horas con los siguientes pasos.",
    f"""<section class="page-hero"><div class="wrap two">
<div><p class="eyebrow">Contacto</p><h1>Cuéntanos tu proyecto</h1>
<p class="lead">Escríbenos y te respondemos en un máximo de 48 horas laborables. Si nos cuentas estos puntos, la primera respuesta ya será útil:</p>
<ul class="list"><li>Qué hace tu empresa y a quién vende.</li><li>Qué necesitas: marca, diseño, marketing o un estudio.</li><li>Para cuándo lo necesitas.</li><li>Si ya tienes marca, web o datos de partida.</li></ul></div>
<div class="card" style="color:#111"><h2 style="font-size:clamp(28px,3vw,40px)">Escríbenos</h2>
<p>Correo electrónico:</p><p class="mail" id="mail" style="font-size:20px">{MAIL}</p>
<p><a class="btn coral" id="mail-btn" href="#mail">Escribir un correo</a></p>
<p class="meta">Trabajamos en remoto con empresas de toda España. Las reuniones son por videollamada.</p></div>
</div></section>
<script>{{const m=document.getElementById('mail').textContent.trim();document.getElementById('mail-btn').href='mail'+'to:'+m+'?subject=Proyecto%20para%20Trazzo'}}</script>
""", crumbs=[("Inicio", "/"), ("Contacto", "/contacto/")], priority="0.7")

# ---------- Aviso legal (la ley obliga a identificar a la persona titular de la web)
add("/aviso-legal/", "Aviso legal y privacidad | Trazzo",
    "Aviso legal y política de privacidad de la web de Trazzo.",
    f"""<section><div class="wrap"><div class="article">
<h1>Aviso legal y privacidad</h1>
<p><b>Titular:</b> Eva Moreno Castillo, que opera con la marca Trazzo. <b>NIF:</b> [completar]. <b>Correo:</b> {MAIL}.</p>
<h2>Uso de la web</h2><p>Esta web informa sobre los servicios de Trazzo. Los textos, imágenes y diseños son propiedad de Trazzo y no pueden reproducirse sin permiso.</p>
<h2>Datos personales</h2><p>Si nos escribes por correo, usamos tus datos solo para responderte y, si llegamos a trabajar juntos, para gestionar el proyecto. No los cedemos a terceros ni los usamos para enviarte publicidad. Puedes pedir que los borremos escribiendo al correo de contacto.</p>
<h2>Cookies</h2><p>Esta web no usa cookies propias de seguimiento ni publicidad. Las tipografías se cargan desde Google Fonts.</p>
</div></div></section>
""", crumbs=[("Inicio", "/"), ("Aviso legal", "/aviso-legal/")], priority="0.2")

# ---------- Blog
POSTS = [
 dict(slug="como-preparar-un-brief-de-marca", title="Cómo preparar un brief de marca (con plantilla)",
  desc="Qué es un brief de marca, qué preguntas debe responder y una plantilla para preparar el tuyo antes de hablar con una agencia.",
  intro="Un buen brief ahorra semanas de idas y vueltas. Es el documento en el que cuentas quién eres, a quién te diriges y qué necesitas, para que quien diseñe tu marca empiece con buen pie.",
  body="""<h2>Qué es un brief de marca</h2>
<p>Es un documento corto, de una o dos páginas, que resume tu negocio y lo que esperas del proyecto. No hace falta que sea perfecto: hace falta que sea sincero y concreto.</p>
<h2>Las preguntas que debe responder</h2>
<h3>1. Tu negocio</h3><p>Qué haces, desde cuándo y qué te diferencia. Si no sabes qué te diferencia, dilo: es una de las cosas que se trabajan en el proyecto.</p>
<h3>2. Tu cliente</h3><p>A quién vendes. Cuanto más concreto, mejor: «familias jóvenes de la zona norte que buscan un servicio de confianza» es más útil que «todo el mundo».</p>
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
<p>Sirve para que tu marca se vea igual en una tarjeta, en Instagram, en un escaparate o en una presentación, la haga quien la haga: tu equipo, una imprenta o una agencia.</p>
<h2>Las partes de un buen manual</h2>
<h3>Logotipo</h3><p>Versiones (principal, horizontal, símbolo), tamaño mínimo, zona de respeto alrededor y usos incorrectos.</p>
<h3>Colores</h3><p>La paleta con sus códigos para pantalla (RGB y hexadecimal) e impresión (CMYK o Pantone), y en qué proporción se usa cada color.</p>
<h3>Tipografías</h3><p>Qué tipografía va en títulos y cuál en textos, con tamaños y pesos de referencia.</p>
<h3>Tono de comunicación</h3><p>Cómo habla tu marca: tú o usted, frases cortas o largas, palabras que sí y que no.</p>
<h3>Elementos gráficos y fotografía</h3><p>Iconos, formas, texturas y el estilo de las fotos.</p>
<h3>Aplicaciones</h3><p>Ejemplos reales: papelería, redes sociales, firma de correo, presentaciones, señalética. Es la parte más útil para el día a día.</p>
<h2>¿Cuándo lo necesitas?</h2>
<ul><li>Cuando más de una persona crea contenido con tu marca.</li><li>Cuando trabajas con proveedores externos.</li><li>Cuando abres nuevas sedes o puntos de venta.</li><li>Después de un rediseño, para que el cambio se aplique bien.</li></ul>
<h2>Manual básico o completo</h2>
<p>Un negocio pequeño puede empezar con un manual básico: logotipo, colores, tipografías y unas pocas aplicaciones. Una empresa con varios equipos o sedes necesita un manual completo con todas las aplicaciones y plantillas.</p>
<p>Si quieres uno para tu empresa, <a href="/branding/">mira cómo trabajamos el diseño de marca</a>.</p>"""),
 dict(slug="estudio-de-mercado-para-abrir-un-negocio", title="Estudio de mercado para abrir un negocio: qué datos mirar",
  desc="Los datos que conviene analizar antes de abrir un negocio o un nuevo local: población, renta, demanda, competencia y precios.",
  intro="Abrir un negocio o un nuevo local es una inversión importante. Antes de firmar, conviene comparar varias zonas con los mismos criterios y con datos que se puedan comprobar.",
  body="""<h2>1. Población y su evolución</h2>
<p>Cuánta gente vive en la zona y cómo cambia. El padrón del INE permite ver la población por municipio y su evolución. Importa también la edad: no se dirige al mismo público un negocio para familias que uno para personas mayores.</p>
<h2>2. Renta de los hogares</h2>
<p>El Atlas de distribución de renta de los hogares del INE da la renta media por municipio y, en muchas ciudades, por sección censal. Es clave para productos o servicios de precio alto.</p>
<h2>3. Demanda</h2>
<p>Las búsquedas en Google indican cuánta gente busca lo que ofreces en una zona y si esa búsqueda crece. Herramientas como Google Trends o el Planificador de palabras clave ayudan a estimarlo.</p>
<h2>4. Competencia</h2>
<p>Cuántos negocios parecidos hay ya, qué ofrecen y cómo los valoran sus clientes. Google Maps, las reseñas y los registros públicos de cada sector permiten hacer el mapa.</p>
<h2>5. Precios y condiciones</h2>
<p>Qué cobra la competencia por sus productos o servicios principales y qué facilidades de pago ofrece. Aquí el mystery shopping, contactar como un cliente con un guion común, da información que no está en las webs.</p>
<h2>Cómo juntar todo</h2>
<p>Lo más útil es un ranking: cada zona recibe una puntuación en cada criterio y cada criterio tiene un peso acordado antes de empezar. Así la decisión no depende de impresiones y se puede explicar a socios o al banco.</p>
<p>Si estás valorando abrir o lanzar algo nuevo, <a href="/estudios-de-mercado/">mira cómo trabajamos los estudios de mercado</a>.</p>"""),
]
cards = ""
for p in POSTS:
    path = f"/blog/{p['slug']}/"
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
           "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "es",
           "author": {"@type": "Organization", "name": "Trazzo", "url": BASE + "/agencia/"},
           "publisher": {"@id": BASE + "/#trazzo"}, "mainEntityOfPage": BASE + path, "image": BASE + "/img/og-trazzo.png"}
    add(path, p["title"] + " | Trazzo", p["desc"],
        f"""<section><div class="wrap"><div class="article"><p class="eyebrow">Blog</p><h1>{p['title']}</h1>
<p class="meta">Equipo de Trazzo · {datetime.date.fromisoformat(TODAY).strftime('%d/%m/%Y')}</p>
<p class="lead">{p['intro']}</p>{p['body']}</div></div></section>""",
        schema=[art], crumbs=[("Inicio", "/"), ("Blog", "/blog/"), (p["title"], path)], kind="article", priority="0.6")
    cards += f'<div class="card reveal"><h3>{p["title"]}</h3><p>{p["desc"]}</p><a class="more" href="{path}">Leer</a></div>'
add("/blog/", "Blog de marca, diseño y marketing para pymes | Trazzo",
    "Guías prácticas sobre diseño de marca, manual de marca, marketing digital y estudios de mercado para pymes.",
    page_hero("Blog", "Guías prácticas de marca y marketing",
              "Artículos para tomar mejores decisiones sobre tu marca, tu comunicación y tu mercado.",
              ["Branding", "Diseño", "Marketing", "Estudios de mercado"], cta="Cuéntanos tu proyecto")
    + f"""<section><div class="wrap"><div class="cards">{cards}</div></div></section>""",
    crumbs=[("Inicio", "/"), ("Blog", "/blog/")], priority="0.7")

NOTFOUND = page("/404.html", "Página no encontrada | Trazzo", "La página que buscas no existe.",
    """<section class="page-hero"><div class="wrap"><h1>Esta página no existe</h1><p class="lead">Puede que el enlace haya cambiado.</p>
<div class="actions"><a class="btn coral" href="/">Ir al inicio</a></div></div></section>""").replace('content="index,follow"', 'content="noindex"')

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
print(f"{len(PAGES)} páginas generadas con dominio {BASE}; clientes: {len(CLIENTES)}")
