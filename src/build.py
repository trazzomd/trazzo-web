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

LANG = "es"  # idioma de las páginas que se están definiendo (se cambia a "en" más abajo)

NAVS = {
 "es": [("/branding/", "Branding"), ("/diseno-grafico/", "Diseño gráfico"),
        ("/marketing-digital/", "Marketing digital"), ("/estudios-de-mercado/", "Estudios de mercado"),
        ("/agencia/", "La agencia"), ("/blog/", "Blog")],
 "en": [("/en/branding/", "Branding"), ("/en/graphic-design/", "Graphic design"),
        ("/en/digital-marketing/", "Digital marketing"), ("/en/market-research/", "Market research"),
        ("/en/agency/", "The agency"), ("/en/blog/", "Blog")],
}

# Equivalencias entre páginas en español e inglés (para el selector de idioma y Google)
ALTS = {
 "/": "/en/", "/branding/": "/en/branding/", "/diseno-grafico/": "/en/graphic-design/",
 "/marketing-digital/": "/en/digital-marketing/", "/estudios-de-mercado/": "/en/market-research/",
 "/agencia/": "/en/agency/", "/contacto/": "/en/contact/", "/aviso-legal/": "/en/legal-notice/", "/blog/": "/en/blog/",
 "/blog/como-preparar-un-brief-de-marca/": "/en/blog/how-to-write-a-brand-brief/",
 "/blog/que-incluye-un-manual-de-marca/": "/en/blog/what-brand-guidelines-include/",
 "/blog/estudio-de-mercado-para-abrir-un-negocio/": "/en/blog/market-research-before-opening-a-business/",
}
ALTS.update({v: k for k, v in list(ALTS.items())})

UI = {
 "es": dict(html="es", locale="es_ES", skip="Saltar al contenido", menu="Menú", home="Trazzo, inicio", crumbs="Migas de pan",
            cta_nav="Hablemos", contact="/contacto/", cta_hero="Pedir propuesta", includes="Qué incluye",
            band_h="¿Tienes un proyecto en mente? Hablemos.", band_p="Cuéntanos qué necesitas y te respondemos en 48 horas con los siguientes pasos.",
            band_btn="Cuéntanos tu proyecto",
            foot_p="Agencia de diseño y marketing.<br>Diseño con intención y marketing con resultados.<br>Trabajamos en remoto con empresas de toda España.",
            foot_svc="Servicios", foot_links=[("/branding/", "Diseño de marca"), ("/diseno-grafico/", "Diseño gráfico"), ("/marketing-digital/", "Marketing digital"), ("/estudios-de-mercado/", "Estudios de mercado")],
            foot_more=[("/agencia/", "La agencia"), ("/blog/", "Blog"), ("/contacto/", "Contacto"), ("/aviso-legal/", "Aviso legal y privacidad")],
            switch="EN", switch_label="Read in English", faq="Dudas",
            proc_eyebrow="Proceso", proc_title="Así trabajamos contigo", proc_lead="Un método claro, con un plan aprobado por escrito antes de empezar. Sin sorpresas.",
            steps=[("Nos cuentas tu objetivo", "Qué quieres conseguir, para quién y con qué plazo."),
                   ("Revisamos lo que ya tienes", "Tu marca actual, tus datos, tu competencia y lo que ya funciona."),
                   ("Te proponemos un plan", "Alcance, fases y entregables por escrito. No empezamos hasta que lo apruebas."),
                   ("Trabajamos por fases", "Ves avances en cada fase y das tu opinión antes de seguir."),
                   ("Entregamos y explicamos", "Archivos finales listos para usar y una guía para que tu equipo los aplique.")],
            cli_eyebrow="Clientes", cli_title="Han confiado en nosotros", cli_lead="Empresas con las que hemos trabajado en marca, diseño, marketing y estudios de mercado.",
            org_desc="Agencia de branding, diseño gráfico, marketing digital y estudios de mercado para pymes y negocios en crecimiento. Trabajamos en remoto para toda España.",
            slogan="Diseño con intención y marketing con resultados",
            offers=["Diseño de identidad de marca", "Diseño gráfico", "Marketing digital", "Estudios de mercado"]),
 "en": dict(html="en", locale="en_GB", skip="Skip to content", menu="Menu", home="Trazzo, home", crumbs="Breadcrumb",
            cta_nav="Let's talk", contact="/en/contact/", cta_hero="Request a proposal", includes="What's included",
            band_h="Got a project in mind? Let's talk.", band_p="Tell us what you need and we'll get back to you within 48 hours with the next steps.",
            band_btn="Tell us about your project",
            foot_p="Design and marketing agency.<br>Design with intent, marketing with results.<br>We work remotely with businesses in Spain and abroad.",
            foot_svc="Services", foot_links=[("/en/branding/", "Brand design"), ("/en/graphic-design/", "Graphic design"), ("/en/digital-marketing/", "Digital marketing"), ("/en/market-research/", "Market research")],
            foot_more=[("/en/agency/", "The agency"), ("/en/blog/", "Blog"), ("/en/contact/", "Contact"), ("/en/legal-notice/", "Legal notice and privacy")],
            switch="ES", switch_label="Leer en español", faq="FAQ",
            proc_eyebrow="Process", proc_title="How we work with you", proc_lead="A clear method, with a written plan you approve before we start. No surprises.",
            steps=[("You tell us your goal", "What you want to achieve, for whom and by when."),
                   ("We review what you have", "Your current brand, your data, your competitors and what already works."),
                   ("We propose a plan", "Scope, phases and deliverables in writing. We don't start until you approve it."),
                   ("We work in phases", "You see progress at every stage and give feedback before we move on."),
                   ("We deliver and explain", "Final files ready to use and a guide so your team can apply them.")],
            cli_eyebrow="Clients", cli_title="They trusted us", cli_lead="Businesses we have worked with on branding, design, marketing and market research.",
            org_desc="Branding, graphic design, digital marketing and market research agency for small and medium-sized businesses. We work remotely.",
            slogan="Design with intent, marketing with results",
            offers=["Brand identity design", "Graphic design", "Digital marketing", "Market research"]),
}

def lang_of(path): return "en" if path.startswith("/en/") else "es"

def org(lang):
    u = UI[lang]
    return {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": BASE + "/#trazzo",
            "name": "Trazzo", "url": BASE + ("/en/" if lang == "en" else "/"), "email": MAIL, "logo": BASE + "/img/trazzo-logo.png",
            "image": BASE + "/img/og-trazzo.png", "slogan": u["slogan"], "description": u["org_desc"],
            "areaServed": {"@type": "Country", "name": "España" if lang == "es" else "Spain"}, "knowsLanguage": ["es", "en"],
            "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in u["offers"]]}

def esc(s): return html.escape(s, quote=True)

# Subrayado de pincel para destacar una palabra del titular
BRUSH = '<svg viewBox="0 0 300 30" preserveAspectRatio="none" aria-hidden="true"><path d="M4 20 C 70 6, 150 4, 296 14" stroke="#FF915F" stroke-width="7" fill="none" stroke-linecap="round" class="draw"/></svg>'
def hl(word): return f'<span class="hl">{word}{BRUSH}</span>'

def page(path, title, desc, body, schema=None, crumbs=None, kind="website"):
    lang = lang_of(path); u = UI[lang]
    url = BASE + path
    nav = "".join(f'<li><a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a></li>' for h, t in NAVS[lang])
    alt = ALTS.get(path)
    hreflang = ""
    if alt:
        es_p, en_p = (path, alt) if lang == "es" else (alt, path)
        hreflang = (f'<link rel="alternate" hreflang="es" href="{BASE}{es_p}">\n<link rel="alternate" hreflang="en" href="{BASE}{en_p}">\n'
                    f'<link rel="alternate" hreflang="x-default" href="{BASE}{es_p}">\n')
    other = "en" if lang == "es" else "es"
    switch = (f'<a class="lang" href="{alt}" hreflang="{other}" lang="{other}" aria-label="{u["switch_label"]}">'
              f'<b>{lang.upper()}</b><span>/</span>{u["switch"]}</a>') if alt else ""
    ld = [org(lang)]
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(crumbs)]})
    if schema: ld += schema
    crumb_html = ""
    if crumbs and len(crumbs) > 1:
        crumb_html = f'<div class="crumbbar"><nav class="crumbs wrap" aria-label="{u["crumbs"]}">' + " › ".join(
            f'<a href="{p}">{n}</a>' if i < len(crumbs) - 1 else n for i, (n, p) in enumerate(crumbs)) + "</nav></div>"
    home = "/en/" if lang == "en" else "/"
    flinks = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in u["foot_links"])
    fmore = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in u["foot_more"])
    return f"""<!DOCTYPE html>
<html lang="{u['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{hreflang}<meta name="robots" content="index,follow">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Trazzo">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/img/og-trazzo.png">
<meta property="og:locale" content="{u['locale']}">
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
<a class="skip" href="#main">{u['skip']}</a>
<header class="top"><div class="wrap nav" id="nav">
<a class="logo" href="{home}" aria-label="{u['home']}"><img src="/img/trazzo-logo-blanco.png" alt="Trazzo" width="600" height="123"></a>
<ul id="menu">{nav}</ul>
{switch}
<a class="btn coral cta" href="{u['contact']}">{u['cta_nav']}</a>
<button class="menu-btn" aria-expanded="false" aria-controls="menu" id="menu-btn">{u['menu']}</button>
</div></header>
<main id="main">
{crumb_html}
{body}
</main>
<section class="cta-band"><div class="wrap row">
<h2>{u['band_h']}</h2>
<div><p style="max-width:34ch;font-size:18px">{u['band_p']}</p>
<a class="btn" href="{u['contact']}">{u['band_btn']}</a></div>
</div></section>
<footer><div class="wrap">
<div class="cols">
<div><img src="/img/trazzo-logo-blanco.png" alt="Trazzo" width="600" height="123" loading="lazy">
<p>{u['foot_p']}</p>
<p class="mail">{MAIL}</p></div>
<div><h3>{u['foot_svc']}</h3><ul>{flinks}</ul></div>
<div><h3>Trazzo</h3><ul>{fmore}</ul></div>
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
    return f'<section class="{cls}"><div class="wrap two"><div><p class="eyebrow">{UI[LANG]["faq"]}</p><h2>{title}</h2></div><div class="reveal">{fh}</div></div></section>'

def service_schema(name, desc, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "provider": {"@id": BASE + "/#trazzo"}, "areaServed": {"@type": "Country", "name": "España" if LANG == "es" else "Spain"}, "url": BASE + path}

def page_hero(eyebrow, h1, lead, chips, cta=None):
    u = UI[LANG]
    ch = "".join(f'<span class="chip">{c}</span>' for c in chips)
    return f"""<section class="page-hero"><div class="wrap two">
<div><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="actions"><a class="btn coral" href="{u['contact']}">{cta or u['cta_hero']}</a></div></div>
<div class="chips" aria-label="{u['includes']}">{ch}</div>
</div></section>"""

def steps_html(steps, key=2):
    return '<ol class="steps">' + "".join(
        f'<li class="{"key " if i == key else ""}reveal"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(steps)) + "</ol>"

def proceso(title=None):
    u = UI[LANG]
    return f'''<section class="cream"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">{u['proc_eyebrow']}</p><h2>{title or u['proc_title']}</h2></div>
<p class="lead">{u['proc_lead']}</p></div>
{steps_html(u['steps'])}</div></section>'''

def clientes_section(cls="cream"):
    if not CLIENTES:
        return ""
    u = UI[LANG]
    items = ""
    for c in CLIENTES:
        inner = (f'<img src="{c["logo"]}" alt="{esc(c["nombre"])}" loading="lazy">' if c.get("logo")
                 else f'<span class="word">{esc(c["nombre"])}</span>')
        items += f'<div class="client reveal">{inner}</div>'
    return f'''<section class="{cls}"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">{u['cli_eyebrow']}</p><h2>{u['cli_title']}</h2></div>
<p class="lead">{u['cli_lead']}</p></div>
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
 ("/marketing-digital/", "Marketing digital", "Estrategia, SEO, Google Ads, publicidad y gestión de redes, email marketing y analítica para conseguir clientes."),
 ("/estudios-de-mercado/", "Estudios de mercado", "Competencia, precios, demanda y mystery shopping antes de lanzar, abrir o cambiar."),
]
svc_rows = "".join(f'<li class="reveal"><a href="{u}"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p><span class="go" aria-hidden="true">→</span></a></li>'
                   for i, (u, t, d) in enumerate(SERVICIOS))
marquee_items = "".join(f"<span>{t}</span>" for t in ["Branding", "Identidad visual", "Diseño gráfico", "Packaging", "Redes sociales", "SEO", "Google Ads", "Meta Ads", "Email marketing", "Estudios de mercado"])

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
    ("¿Qué diferencia hay entre SEO y SEM?", "El SEO trabaja para que tu web aparezca en los resultados gratuitos de Google: tarda unos meses, pero los resultados se mantienen. El SEM son los anuncios de pago en buscadores, como Google Ads: dan visibilidad desde el primer día, pero solo mientras pagas. Lo habitual es combinarlos."),
    ("¿El presupuesto de los anuncios está incluido en vuestros honorarios?", "No. Nuestros honorarios cubren la estrategia, la creación de anuncios, la gestión y los informes. La inversión en anuncios la pagas tú directamente a Google, Meta o LinkedIn, en tu propia cuenta, para que siempre tengas el control y veas cada euro."),
    ("¿Cuánto hay que invertir en publicidad para empezar?", "Depende del sector, de la competencia y del objetivo. Se puede empezar con presupuestos pequeños para probar qué anuncios y públicos funcionan, y subir la inversión en lo que da resultados. En el plan te proponemos una cifra de partida y cómo escalarla."),
    ("¿En qué redes conviene anunciarse?", "En las que usa tu cliente. Instagram y Facebook (Meta Ads) suelen funcionar para producto y público general, LinkedIn Ads para vender a otras empresas y TikTok para públicos jóvenes. Lo decidimos con datos, no por moda."),
    ("¿Os encargáis de las redes sociales cada mes?", "Sí. Podemos llevar la gestión completa (calendario, diseño, textos, publicación y respuesta a comentarios) o preparar la estrategia y las plantillas para que tu equipo publique."),
    ("¿Cómo sé si el marketing está funcionando?", "Antes de empezar fijamos objetivos y cómo medirlos: contactos, ventas, coste por cliente, visitas. Configuramos la analítica y te enviamos un informe periódico con los resultados y lo que vamos a mejorar."),
]
fh, fs = faq(f_items)
MK_SERVICES = [
 ("Estrategia y plan de marketing", "Objetivos, público, mensajes, canales y presupuesto, en un plan por escrito con calendario y métricas."),
 ("SEO", "Posicionamiento orgánico en Google: estudio de palabras clave, SEO técnico y on-page, contenidos y SEO local con tu ficha de Google Business."),
 ("SEM y Google Ads", "Campañas en buscadores, Display, YouTube y Shopping. Palabras clave, anuncios, pujas y optimización continua para conseguir clientes al menor coste."),
 ("Publicidad en redes sociales", "Campañas en Meta Ads (Instagram y Facebook), LinkedIn Ads y TikTok Ads, con segmentación, creatividades, pruebas A/B y remarketing."),
 ("Gestión de redes sociales", "Estrategia, calendario editorial, diseño de publicaciones, stories y reels, publicación y gestión de la comunidad."),
 ("Marketing de contenidos", "Artículos de blog, guías, newsletters y piezas que atraen visitas, generan confianza y posicionan tu web."),
 ("Email marketing y automatización", "Newsletters, campañas y secuencias automáticas para captar, convertir y fidelizar clientes, conectadas con tu CRM."),
 ("Landing pages y conversión (CRO)", "Páginas de aterrizaje para tus campañas y mejoras en tu web para que más visitas se conviertan en contactos y ventas."),
 ("Analítica y medición", "Configuración de Google Analytics 4, Tag Manager, píxeles y conversiones, con informes claros de resultados."),
 ("Reputación online", "Gestión de reseñas, ficha de Google Business y respuesta a opiniones para que tu marca transmita confianza."),
 ("Influencers y colaboraciones", "Búsqueda de perfiles afines a tu marca, propuesta de colaboración y medición de resultados."),
 ("Campañas de lanzamiento", "Planificación de lanzamientos de producto, servicio o marca combinando todos los canales."),
]
mk_cards = "".join(f'<div class="card reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in MK_SERVICES)
add("/marketing-digital/", "Marketing digital para pymes: SEO, SEM, redes y publicidad | Trazzo",
    "Marketing digital para pymes: estrategia, SEO, SEM y Google Ads, publicidad en redes, gestión de redes, email marketing y analítica. Con objetivos medibles.",
    page_hero("Marketing digital", "Marketing digital para pymes, con un plan y con datos",
              "Publicar sin estrategia cansa y no vende. Te ayudamos a decidir a quién hablar, en qué canales y con qué mensajes, a invertir bien en publicidad y a medir si funciona.",
              ["Estrategia", "SEO", "SEM y Google Ads", "Meta Ads", "LinkedIn y TikTok Ads", "Redes sociales", "Email marketing", "Analítica"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Servicios</p><h2>Todo el marketing digital, en un mismo equipo</h2></div>
<p class="lead">Contrata un canal concreto o un plan completo. Siempre partimos de una estrategia y de objetivos medibles.</p></div>
<div class="cards">{mk_cards}</div></div></section>
<section class="dark"><div class="wrap two">
<div class="reveal"><p class="eyebrow">Orgánico y de pago</p><h2>Visibilidad hoy y crecimiento a largo plazo</h2>
<p class="lead">La publicidad de pago (SEM y redes) trae clientes desde el primer día. El SEO, los contenidos y las redes construyen visibilidad que se mantiene sin pagar por cada clic. Combinamos los dos según tu objetivo y tu presupuesto.</p></div>
<ul class="list reveal">
<li><b>Tu cuenta, tu control.</b> Las campañas se crean en tus cuentas de Google, Meta o LinkedIn y pagas los anuncios directamente.</li>
<li><b>Pruebas antes de invertir más.</b> Empezamos con presupuestos pequeños, medimos y escalamos lo que funciona.</li>
<li><b>Informes que se entienden.</b> Cuánto has invertido, cuántos contactos o ventas has conseguido y a qué coste.</li>
<li><b>Diseño propio.</b> Creamos las piezas de tus anuncios y publicaciones con tu identidad de marca.</li>
</ul></div></section>
<section><div class="wrap two">
<div class="reveal"><h2>Primero la estrategia, después los canales</h2>
<p>Empezamos por entender a tu cliente: qué busca, dónde está y qué le convence. Con eso, y con lo que hace tu competencia, definimos los canales que tienen sentido para ti y los que no.</p></div>
<div class="reveal"><h2>Contenido que trabaja para ti</h2>
<p>Un buen artículo o una buena página de servicio sigue trayendo visitas meses después. Por eso cuidamos que tu web responda a lo que tus clientes buscan en Google.</p>
<p><a class="btn ghost" href="/blog/como-preparar-un-brief-de-marca/">Cómo preparar un brief</a></p></div>
</div></section>
{proceso()}
{faq_section("Preguntas frecuentes sobre marketing digital", fh)}
""", schema=[fs, service_schema("Marketing digital", "Estrategia, SEO, SEM y Google Ads, publicidad en redes sociales, gestión de redes, email marketing y analítica.", "/marketing-digital/")],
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

# =====================================================================
# VERSIÓN EN INGLÉS (/en/)
# =====================================================================
LANG = "en"
SERVICES_EN = [
 ("/en/branding/", "Brand design", "Logo, palette, typography, tone of voice and guidelines. A consistent identity your team knows how to use."),
 ("/en/graphic-design/", "Graphic design", "Stationery, packaging, presentations, catalogues and social media templates in your identity."),
 ("/en/digital-marketing/", "Digital marketing", "Strategy, SEO, Google Ads, paid and organic social, email marketing and analytics to win customers."),
 ("/en/market-research/", "Market research", "Competitors, pricing, demand and mystery shopping before you launch, open or change."),
]
svc_rows_en = "".join(f'<li class="reveal"><a href="{u}"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p><span class="go" aria-hidden="true">→</span></a></li>'
                      for i, (u, t, d) in enumerate(SERVICES_EN))
marquee_en = "".join(f"<span>{t}</span>" for t in ["Branding", "Visual identity", "Graphic design", "Packaging", "Social media", "SEO", "Google Ads", "Meta Ads", "Email marketing", "Market research"])

# ---------- Home
add("/en/", "Trazzo · Branding and marketing agency for small businesses",
    "Branding and marketing agency for small and medium-sized businesses: brand design, graphic design, digital marketing and market research.",
    f"""<section class="hero"><div class="wrap grid">
<div><p class="eyebrow">Design and marketing agency</p>
<h1>Brands with intent for businesses ready to {hl('grow')}</h1>
<p class="lead">At Trazzo we create brands, graphic design and marketing strategies with a reason behind them. First we understand your market; then we turn it into an image and a plan that work.</p>
<div class="actions"><a class="btn coral" href="/en/contact/">Tell us about your project</a><a class="btn ghost" href="#services">Our services</a></div>
<p class="note">For small businesses, start-ups and growing brands. Fully remote.</p></div>
{HERO_ART}
</div></section>
<div class="marquee" aria-hidden="true"><div class="track">{marquee_en}{marquee_en}</div></div>
<section id="services"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Services</p><h2>Everything your brand needs</h2></div>
<p class="lead">From research to launch, in one team. Hire a single service or the whole project.</p></div>
<ul class="svc">{svc_rows_en}</ul></div></section>
<section class="dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Why Trazzo</p><h2>Design with intent: every decision has a reason</h2></div>
<p class="lead">Many brands are designed on taste alone. At Trazzo every colour, message and channel comes from understanding your customers and your competitors.</p></div>
<div class="pillars">
<div class="pillar reveal">{ICONS['analisis']}<h3>Research before design</h3><p>We study your market, your competitors and your customers before proposing anything.</p></div>
<div class="pillar reveal">{ICONS['plan']}<h3>A written, approved plan</h3><p>You know what you will get, in which phases and by when.</p></div>
<div class="pillar reveal">{ICONS['persona']}<h3>One point of contact</h3><p>A single contact from start to finish, who coordinates the specialists on each project.</p></div>
<div class="pillar reveal">{ICONS['entrega']}<h3>Ready to use</h3><p>Final files, templates and a guide so your team can put it all to work.</p></div>
</div></div></section>
{clientes_section("")}
{proceso()}
""", crumbs=None, priority="0.9")

# ---------- Branding
f_items = [
    ("What does a brand identity project include?", "Usually: market and competitor research, brand concept, logo and its versions, colour palette, typography, tone of voice and brand guidelines with application examples. We agree the exact scope in the proposal."),
    ("How long does a branding project take?", "It depends on the scope. A logo with its basic system usually takes a few weeks; a full identity with guidelines takes a little longer. The proposal includes a phased timeline."),
    ("Can a brand be refreshed without starting from scratch?", "Yes. A redesign can keep what your customers already recognise, such as a colour or a symbol, and modernise the rest. We decide together after reviewing your current brand."),
    ("Which files do I get at the end?", "Your logo in every format (vector, PNG, colour and black-and-white versions), the palette with its codes, the typefaces and the brand guidelines as a PDF."),
]
fh, fs = faq(f_items)
add("/en/branding/", "Brand identity design for small businesses | Trazzo",
    "Logo design, visual identity and brand guidelines for small businesses. We research your market before designing and work to an approved plan.",
    page_hero("Brand design", "Brand identity design for small businesses",
              "A brand is more than a logo: it's how people recognise you, what you stand for and how your team applies it every day. We design consistent identities, grounded in your market and easy to use.",
              ["Market research", "Concept and positioning", "Logo and versions", "Palette and typography", "Tone of voice", "Brand guidelines"])
    + f"""<section><div class="wrap two">
<div class="reveal"><h2>When should you work on your brand?</h2>
<p>When you're launching a business, when your image no longer reflects what you do, when you grow and every team applies the brand differently, or when you want to reach a new audience.</p>
<p>We always start the same way: understanding who you're talking to and how your competitors present themselves. That way your brand isn't just beautiful, it sets you apart.</p></div>
<div class="reveal"><h2>Guidelines that keep your image consistent</h2>
<p>Brand guidelines explain how to use the logo, colours, typography and tone, with real examples: social media, stationery, documents, signage. They stop everyone from improvising.</p>
<p><a class="btn ghost" href="/en/blog/what-brand-guidelines-include/">What brand guidelines include</a></p></div>
</div></section>
{proceso("How we design your brand")}
{faq_section("Brand design FAQ", fh)}
""", schema=[fs, service_schema("Brand identity design", "Logo, visual identity and brand guidelines.", "/en/branding/")],
    crumbs=[("Home", "/en/"), ("Brand design", "/en/branding/")])

# ---------- Graphic design
f_items = [
    ("Can you design materials if I already have a brand?", "Yes. We work from your brand guidelines, or from your logo and colours if you don't have guidelines, and adapt every piece so it's consistent with the rest."),
    ("Do you prepare print-ready files?", "Yes. We deliver files with the colour profile, bleed and format your printer asks for, plus a digital version."),
    ("Can you design templates I can edit myself?", "Yes. We prepare editable templates for social media, presentations or documents, so your team can create new content without losing the look."),
]
fh, fs = faq(f_items)
add("/en/graphic-design/", "Graphic design for small businesses | Trazzo",
    "Graphic design for small businesses: stationery, packaging, presentations, catalogues and social media templates, consistent with your brand.",
    page_hero("Graphic design", "Graphic design that gets the details right",
              "Every piece your customers see speaks for your brand. We design clear, consistent materials ready for print or online.",
              ["Stationery", "Packaging and labels", "Presentations", "Catalogues and brochures", "Signage", "Social media templates"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">What we design</p><h2>Designed for real-world use</h2></div></div>
<div class="cards">
<div class="card reveal"><h3>Packaging and labels</h3><p>Designed for the point of sale: what customers see first, what information they need and how to stand out from competitors.</p></div>
<div class="card reveal"><h3>Presentations</h3><p>Sales and company presentations that make sense without anyone presenting them, as editable templates.</p></div>
<div class="card reveal"><h3>Social media</h3><p>Templates and assets that keep your identity intact, whoever on the team posts them.</p></div>
<div class="card reveal"><h3>Print</h3><p>Catalogues, brochures, signage and stationery with print-ready files.</p></div>
</div></div></section>
{proceso()}
{faq_section("Graphic design FAQ", fh)}
""", schema=[fs, service_schema("Graphic design", "Stationery, packaging, presentations, catalogues and social media templates.", "/en/graphic-design/")],
    crumbs=[("Home", "/en/"), ("Graphic design", "/en/graphic-design/")])

# ---------- Digital marketing
f_items = [
    ("What's the difference between SEO and SEM?", "SEO works to get your website into Google's free results: it takes a few months, but the results last. SEM is paid search advertising, such as Google Ads: it gives you visibility from day one, but only while you pay. Most businesses combine both."),
    ("Is the ad budget included in your fees?", "No. Our fees cover strategy, ad creation, management and reporting. You pay the ad spend directly to Google, Meta or LinkedIn from your own account, so you're always in control and can see every euro."),
    ("How much do I need to spend on ads to start?", "It depends on your sector, competition and goal. You can start with small budgets to test which ads and audiences work, then increase spend on what delivers results. The plan includes a starting figure and how to scale it."),
    ("Which social networks should I advertise on?", "The ones your customers use. Instagram and Facebook (Meta Ads) usually work for products and general audiences, LinkedIn Ads for selling to other businesses and TikTok for younger audiences. We decide with data, not trends."),
    ("Can you manage our social media every month?", "Yes. We can handle everything (calendar, design, copy, posting and replying to comments) or prepare the strategy and templates so your team can post."),
    ("How will I know if marketing is working?", "Before we start we set goals and how to measure them: leads, sales, cost per customer, visits. We set up analytics and send you regular reports with results and what we'll improve next."),
]
fh, fs = faq(f_items)
MK_SERVICES_EN = [
 ("Strategy and marketing plan", "Goals, audience, messages, channels and budget, in a written plan with a calendar and metrics."),
 ("SEO", "Organic Google rankings: keyword research, technical and on-page SEO, content and local SEO with your Google Business Profile."),
 ("SEM and Google Ads", "Search, Display, YouTube and Shopping campaigns. Keywords, ads, bidding and ongoing optimisation to win customers at the lowest cost."),
 ("Paid social advertising", "Campaigns on Meta Ads (Instagram and Facebook), LinkedIn Ads and TikTok Ads, with targeting, creatives, A/B tests and remarketing."),
 ("Social media management", "Strategy, content calendar, post, story and reel design, publishing and community management."),
 ("Content marketing", "Blog articles, guides, newsletters and assets that attract visitors, build trust and help your website rank."),
 ("Email marketing and automation", "Newsletters, campaigns and automated sequences to attract, convert and retain customers, connected to your CRM."),
 ("Landing pages and conversion (CRO)", "Landing pages for your campaigns and website improvements so more visitors become leads and sales."),
 ("Analytics and measurement", "Set-up of Google Analytics 4, Tag Manager, pixels and conversions, with clear performance reports."),
 ("Online reputation", "Review management, Google Business Profile and replies to reviews so your brand inspires trust."),
 ("Influencers and partnerships", "Finding profiles that fit your brand, proposing collaborations and measuring results."),
 ("Launch campaigns", "Planning product, service or brand launches across every channel."),
]
mk_cards_en = "".join(f'<div class="card reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in MK_SERVICES_EN)
add("/en/digital-marketing/", "Digital marketing for small businesses: SEO, SEM and ads | Trazzo",
    "Digital marketing for small businesses: strategy, SEO, SEM and Google Ads, paid social, social media management, email marketing and analytics.",
    page_hero("Digital marketing", "Digital marketing for small businesses, with a plan and with data",
              "Posting without a strategy is exhausting and doesn't sell. We help you decide who to talk to, on which channels and with which messages, invest wisely in advertising and measure whether it works.",
              ["Strategy", "SEO", "SEM and Google Ads", "Meta Ads", "LinkedIn and TikTok Ads", "Social media", "Email marketing", "Analytics"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Services</p><h2>All of digital marketing, in one team</h2></div>
<p class="lead">Hire a single channel or a complete plan. We always start from a strategy and measurable goals.</p></div>
<div class="cards">{mk_cards_en}</div></div></section>
<section class="dark"><div class="wrap two">
<div class="reveal"><p class="eyebrow">Organic and paid</p><h2>Visibility today, growth in the long run</h2>
<p class="lead">Paid advertising (search and social) brings customers from day one. SEO, content and social media build visibility that lasts without paying per click. We combine both to fit your goal and budget.</p></div>
<ul class="list reveal">
<li><b>Your account, your control.</b> Campaigns run in your own Google, Meta or LinkedIn accounts and you pay for ads directly.</li>
<li><b>Test before spending more.</b> We start with small budgets, measure and scale what works.</li>
<li><b>Reports you can understand.</b> How much you spent, how many leads or sales you got and at what cost.</li>
<li><b>In-house design.</b> We create your ad and post creatives in your brand identity.</li>
</ul></div></section>
<section><div class="wrap two">
<div class="reveal"><h2>Strategy first, channels second</h2>
<p>We start by understanding your customers: what they look for, where they are and what convinces them. With that, and with what your competitors do, we choose the channels that make sense for you and the ones that don't.</p></div>
<div class="reveal"><h2>Content that works for you</h2>
<p>A good article or service page keeps bringing visitors for months. That's why we make sure your website answers what your customers search for on Google.</p>
<p><a class="btn ghost" href="/en/blog/how-to-write-a-brand-brief/">How to write a brief</a></p></div>
</div></section>
{proceso()}
{faq_section("Digital marketing FAQ", fh)}
""", schema=[fs, service_schema("Digital marketing", "Strategy, SEO, SEM and Google Ads, paid social, social media management, email marketing and analytics.", "/en/digital-marketing/")],
    crumbs=[("Home", "/en/"), ("Digital marketing", "/en/digital-marketing/")])

# ---------- Market research
f_items = [
    ("What is a bespoke market research study?", "It's an analysis designed around a specific decision: where to open, what price to set, whether a product or service has demand, or how your brand compares with competitors. We start from your goal and the information you already have."),
    ("Which sources do you use?", "Official public sources such as national statistics offices, Google search data, public competitor information, reviews and, when needed, mystery shopping. Every figure in the report is sourced."),
    ("What do I get at the end?", "A spreadsheet with all the data and its sources, so you can check and update it, and a PDF report with conclusions and recommendations."),
    ("What is mystery shopping?", "Contacting competitors the way a real customer would, to learn about their pricing, service and sales process. It follows the same script for everyone and the results are recorded."),
]
fh, fs = faq(f_items)
add("/en/market-research/", "Bespoke market research for small businesses | Trazzo",
    "Market research for small businesses: competitors, pricing, demand, location and mystery shopping. Methodology approved before we start, every figure sourced.",
    page_hero("Market research", "Market research to decide before you invest",
              "Before opening a new location, launching a product or changing your prices, it pays to know what's out there. We prepare studies with verifiable data, built around a specific decision.",
              ["Competitors", "Pricing", "Demand and trends", "Location", "Mystery shopping", "Brand benchmark"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Types of study</p><h2>One question, one study</h2></div>
<p class="lead">Each study answers a specific decision your business needs to make.</p></div>
<div class="cards">
<div class="card reveal"><h3>Where to open</h3><p>We compare areas on the same criteria: population, income, demand and competition, and rank them.</p></div>
<div class="card reveal"><h3>Product or service viability</h3><p>Demand, existing supply and launch price before you bring something new to market.</p></div>
<div class="card reveal"><h3>Customer acquisition review</h3><p>Why customers aren't coming in: visibility, reviews and what the first contact with your business is like.</p></div>
<div class="card reveal"><h3>Pricing and mystery shopping</h3><p>Competitors' prices, terms and service, using the same script for all of them.</p></div>
<div class="card reveal"><h3>Benchmark and forecast</h3><p>How you compare with competitors and what volume of customers you can expect.</p></div>
</div></div></section>
<section class="cream"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Methodology</p><h2>Proven methods, bespoke reports</h2></div>
<p class="lead">We have ready-made methodologies for each type of study, but no two reports are the same.</p></div>
{steps_html([("Your goal", "The decision you need to make."), ("Your information", "The data you already have, so nothing is duplicated."), ("Your questions", "What you want to know or compare."), ("Methodology for approval", "We propose sources, methods and deliverables. We don't start without your go-ahead."), ("The report", "Spreadsheet with sources and PDF with conclusions.")], key=3)}
</div></section>
<section class="dark"><div class="wrap two">
<div><p class="eyebrow">Rigour</p><h2>How we handle data</h2></div>
<ul class="list reveal"><li>Every figure has a source.</li><li>We keep data separate from opinion.</li><li>We flag when a figure is an estimate.</li><li>Your company's data is never used for another client.</li></ul>
</div></section>
{faq_section("Market research FAQ", fh)}
""", schema=[fs, service_schema("Market research", "Competitor, pricing, demand and location analysis and mystery shopping.", "/en/market-research/")],
    crumbs=[("Home", "/en/"), ("Market research", "/en/market-research/")])

# ---------- The agency
add("/en/agency/", "The agency: who we are and how we work | Trazzo",
    "Trazzo is a branding and marketing agency for small businesses that brings design and market research together. We work remotely.",
    page_hero("The agency", "Design and research, in one agency",
              "Trazzo was created to bring together two things that usually live apart: design and market research. We like brands to look good, but above all to work.",
              ["Brand design", "Graphic design", "Digital marketing", "Market research"], cta="Tell us about your project")
    + """<section><div class="wrap two">
<div class="reveal"><p class="eyebrow">Who we are</p><h2>A close-knit team with a clear method</h2></div>
<div class="reveal"><p class="lead">We work with small businesses that are launching, growing or refreshing their image. We listen, research your market, send you a written plan and, once you approve it, get to work.</p>
<p>Every project has a creative lead who is your point of contact from start to finish and, depending on what you need, coordinates specialists in SEO, web development or production.</p>
<p>We work remotely, by video call and email, in Spanish and English.</p></div>
</div></section>
<section class="dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Values</p><h2>What matters to us on every project</h2></div></div>
<div class="pillars">
<div class="pillar reveal">""" + ICONS['analisis'] + """<h3>Intent</h3><p>Every design decision has a reason we can explain.</p></div>
<div class="pillar reveal">""" + ICONS['plan'] + """<h3>Clarity</h3><p>From day one you know what you'll get and when.</p></div>
<div class="pillar reveal">""" + ICONS['entrega'] + """<h3>Sourced data</h3><p>Anything we state in a study can be checked.</p></div>
<div class="pillar reveal">""" + ICONS['persona'] + """<h3>Confidentiality</h3><p>Your company's information stays within your project.</p></div>
</div></div></section>
""" + clientes_section("cream"),
    crumbs=[("Home", "/en/"), ("The agency", "/en/agency/")], priority="0.5")

# ---------- Contact
add("/en/contact/", "Contact: request a proposal | Trazzo",
    "Tell us about your branding, design, marketing or market research project and we'll reply within 48 hours with the next steps.",
    f"""<section class="page-hero"><div class="wrap two">
<div><p class="eyebrow">Contact</p><h1>Tell us about your project</h1>
<p class="lead">Write to us and we'll reply within 48 working hours. If you include these points, our first reply will already be useful:</p>
<ul class="list"><li>What your business does and who it sells to.</li><li>What you need: branding, design, marketing or a study.</li><li>When you need it by.</li><li>Whether you already have a brand, website or data.</li></ul></div>
<div class="card" style="color:#111"><h2 style="font-size:clamp(28px,3vw,40px)">Write to us</h2>
<p>Email:</p><p class="mail" id="mail" style="font-size:20px">{MAIL}</p>
<p><a class="btn coral" id="mail-btn" href="#mail">Send an email</a></p>
<p class="meta">We work remotely, in Spanish and English. Meetings are held by video call.</p></div>
</div></section>
<script>{{const m=document.getElementById('mail').textContent.trim();document.getElementById('mail-btn').href='mail'+'to:'+m+'?subject=Project%20for%20Trazzo'}}</script>
""", crumbs=[("Home", "/en/"), ("Contact", "/en/contact/")], priority="0.6")

# ---------- Legal notice
add("/en/legal-notice/", "Legal notice and privacy | Trazzo",
    "Legal notice and privacy policy for the Trazzo website.",
    f"""<section><div class="wrap"><div class="article">
<h1>Legal notice and privacy</h1>
<p><b>Owner:</b> Eva Moreno Castillo, trading as Trazzo. <b>Tax ID (NIF):</b> [completar]. <b>Email:</b> {MAIL}.</p>
<h2>Use of this website</h2><p>This website provides information about Trazzo's services. Its text, images and designs belong to Trazzo and may not be reproduced without permission.</p>
<h2>Personal data</h2><p>If you email us, we use your details only to reply and, if we end up working together, to manage the project. We don't share them with third parties or use them to send you advertising. You can ask us to delete them by writing to the contact email.</p>
<h2>Cookies</h2><p>This website does not use its own tracking or advertising cookies. Fonts are loaded from Google Fonts.</p>
<p>The Spanish version of this notice is the legally binding one.</p>
</div></div></section>
""", crumbs=[("Home", "/en/"), ("Legal notice", "/en/legal-notice/")], priority="0.2")

# ---------- Blog
POSTS_EN = [
 dict(slug="how-to-write-a-brand-brief", title="How to write a brand brief (with template)",
  desc="What a brand brief is, the questions it should answer and a template to prepare yours before talking to an agency.",
  intro="A good brief saves weeks of back and forth. It's the document where you explain who you are, who you're talking to and what you need, so whoever designs your brand starts on the right foot.",
  body="""<h2>What is a brand brief?</h2>
<p>It's a short document, one or two pages, that sums up your business and what you expect from the project. It doesn't need to be perfect: it needs to be honest and specific.</p>
<h2>The questions it should answer</h2>
<h3>1. Your business</h3><p>What you do, since when and what makes you different. If you don't know what makes you different, say so: it's one of the things the project will work on.</p>
<h3>2. Your customer</h3><p>Who you sell to. The more specific, the better: "young families in the north of town looking for a service they can trust" is more useful than "everyone".</p>
<h3>3. Your competitors</h3><p>Three or four businesses your customers compare you with, and what you like and dislike about how they present themselves.</p>
<h3>4. The project goal</h3><p>Why now: a launch, a new audience, growth, an image that has aged…</p>
<h3>5. What to keep</h3><p>If you already have a brand, which elements your customers recognise and you don't want to lose.</p>
<h3>6. Deliverables, timing and budget</h3><p>What you need to receive, by when and what budget you have in mind. A rough range is enough.</p>
<h2>Brief template</h2>
<div class="tpl"><p><b>Company:</b> what we do and since when.<br><b>Ideal customer:</b> who they are, what they want, what worries them.<br><b>Competitors:</b> 3–4 names and what we think of their image.<br><b>Goal:</b> what we want to achieve with this project.<br><b>To keep:</b> current elements that work.<br><b>References:</b> brands we like (from any sector) and why.<br><b>Deliverables:</b> logo, guidelines, stationery, social media, website…<br><b>Timing:</b> deadline and why.<br><b>Budget:</b> rough range.</p></div>
<h2>Common mistakes</h2>
<ul><li>Asking for "something modern" without saying who it's for.</li><li>Copying competitors instead of standing out.</li><li>Not saying what to keep from the current brand.</li><li>Keeping the budget secret: without it, the proposal can't be tailored to you.</li></ul>
<p>Want to go through it together? <a href="/en/contact/">Write to us</a> and we'll use it as a starting point.</p>"""),
 dict(slug="what-brand-guidelines-include", title="What brand guidelines include and why you need them",
  desc="The parts of a brand guidelines document (logo, colours, typography, tone of voice and applications), what it's for and when to create one.",
  intro="Brand guidelines explain how your identity should be used. Without them, everyone applies the brand their own way and your image slowly blurs.",
  body="""<h2>What they're for</h2>
<p>They make sure your brand looks the same on a business card, on Instagram, in a shop window or in a presentation, whoever makes it: your team, a printer or an agency.</p>
<h2>The parts of good brand guidelines</h2>
<h3>Logo</h3><p>Versions (primary, horizontal, symbol), minimum size, clear space and incorrect uses.</p>
<h3>Colours</h3><p>The palette with its codes for screen (RGB and hex) and print (CMYK or Pantone), and how much of each colour to use.</p>
<h3>Typography</h3><p>Which typeface goes in headings and which in body text, with reference sizes and weights.</p>
<h3>Tone of voice</h3><p>How your brand speaks: formal or informal, short or long sentences, words to use and to avoid.</p>
<h3>Graphic elements and photography</h3><p>Icons, shapes, textures and photo style.</p>
<h3>Applications</h3><p>Real examples: stationery, social media, email signature, presentations, signage. It's the most useful part day to day.</p>
<h2>When do you need them?</h2>
<ul><li>When more than one person creates content with your brand.</li><li>When you work with external suppliers.</li><li>When you open new locations or points of sale.</li><li>After a redesign, so the change is applied properly.</li></ul>
<h2>Basic or complete</h2>
<p>A small business can start with basic guidelines: logo, colours, typography and a few applications. A company with several teams or locations needs complete guidelines with every application and template.</p>
<p>If you'd like guidelines for your business, <a href="/en/branding/">see how we approach brand design</a>.</p>"""),
 dict(slug="market-research-before-opening-a-business", title="Market research before opening a business: what to look at",
  desc="The data worth analysing before opening a business or a new location: population, income, demand, competition and pricing.",
  intro="Opening a business or a new location is a big investment. Before you sign, compare several areas on the same criteria, using data you can check.",
  body="""<h2>1. Population and how it's changing</h2>
<p>How many people live in the area and how that's changing. National statistics offices (in Spain, the INE) publish population figures by town and their evolution. Age matters too: a business for families doesn't target the same people as one for older adults.</p>
<h2>2. Household income</h2>
<p>Official income statistics give average household income by town and often by neighbourhood. This is key for higher-priced products and services.</p>
<h2>3. Demand</h2>
<p>Google searches show how many people look for what you offer in an area and whether that's growing. Tools such as Google Trends and the Keyword Planner help estimate it.</p>
<h2>4. Competition</h2>
<p>How many similar businesses already exist, what they offer and how their customers rate them. Google Maps, reviews and each sector's public registers let you map them.</p>
<h2>5. Prices and terms</h2>
<p>What competitors charge for their main products or services and what payment options they offer. Mystery shopping, contacting them as a customer with a common script, reveals information you won't find on their websites.</p>
<h2>Putting it all together</h2>
<p>The most useful output is a ranking: each area gets a score on each criterion, and each criterion has a weight agreed before you start. That way the decision doesn't rest on impressions and you can explain it to partners or the bank.</p>
<p>If you're thinking of opening or launching something new, <a href="/en/market-research/">see how we approach market research</a>.</p>"""),
]
cards_en = ""
for p in POSTS_EN:
    path = f"/en/blog/{p['slug']}/"
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
           "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "en",
           "author": {"@type": "Organization", "name": "Trazzo", "url": BASE + "/en/agency/"},
           "publisher": {"@id": BASE + "/#trazzo"}, "mainEntityOfPage": BASE + path, "image": BASE + "/img/og-trazzo.png"}
    add(path, p["title"] + " | Trazzo", p["desc"],
        f"""<section><div class="wrap"><div class="article"><p class="eyebrow">Blog</p><h1>{p['title']}</h1>
<p class="meta">Trazzo team · {datetime.date.fromisoformat(TODAY).strftime('%d/%m/%Y')}</p>
<p class="lead">{p['intro']}</p>{p['body']}</div></div></section>""",
        schema=[art], crumbs=[("Home", "/en/"), ("Blog", "/en/blog/"), (p["title"], path)], kind="article", priority="0.5")
    cards_en += f'<div class="card reveal"><h3>{p["title"]}</h3><p>{p["desc"]}</p><a class="more" href="{path}">Read</a></div>'
add("/en/blog/", "Branding, design and marketing blog for small businesses | Trazzo",
    "Practical guides on brand design, brand guidelines, digital marketing and market research for small businesses.",
    page_hero("Blog", "Practical guides to branding and marketing",
              "Articles to help you make better decisions about your brand, your communication and your market.",
              ["Branding", "Design", "Marketing", "Market research"], cta="Tell us about your project")
    + f"""<section><div class="wrap"><div class="cards">{cards_en}</div></div></section>""",
    crumbs=[("Home", "/en/"), ("Blog", "/en/blog/")], priority="0.6")

LANG = "es"

NOTFOUND = page("/404.html", "Página no encontrada | Trazzo", "La página que buscas no existe.",
    """<section class="page-hero"><div class="wrap"><h1>Esta página no existe</h1><p class="lead">Puede que el enlace haya cambiado.</p>
<div class="actions"><a class="btn coral" href="/">Ir al inicio</a></div>
<p class="lead" lang="en" style="margin-top:40px">This page doesn't exist. <a href="/en/">Go to the English home page</a>.</p></div></section>""").replace('content="index,follow"', 'content="noindex"')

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
def sm_alt(path):
    alt = ALTS.get(path)
    if not alt: return ""
    es_p, en_p = (path, alt) if lang_of(path) == "es" else (alt, path)
    return (f'<xhtml:link rel="alternate" hreflang="es" href="{BASE}{es_p}"/>'
            f'<xhtml:link rel="alternate" hreflang="en" href="{BASE}{en_p}"/>')
sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(
    f"  <url><loc>{BASE}{p['path']}</loc>{sm_alt(p['path'])}<lastmod>{p['lastmod']}</lastmod><priority>{p['priority']}</priority></url>\n" for p in PAGES) + "</urlset>\n")
missing = [p["path"] for p in PAGES if p["path"] not in ALTS]
assert not missing, missing
write("/sitemap.xml", sm)
write("/CNAME", BASE.split("//")[1] + "\n")
write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print(f"{len(PAGES)} páginas generadas con dominio {BASE}; clientes: {len(CLIENTES)}")
