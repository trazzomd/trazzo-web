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

ACADEMIA = False  # pon True para publicar la Academia (cursos)
HIDDEN = set() if ACADEMIA else {"/academia/", "/en/academy/"}
LANG = "es"  # idioma de las páginas que se están definiendo (se cambia a "en" más abajo)

NAVS = {
 "es": [("/branding/", "Branding"), ("/diseno-grafico/", "Diseño"),
        ("/marketing-digital/", "Marketing"), ("/estudios-de-mercado/", "Estudios"),
        ("/ia-y-automatizacion/", "IA"), ("/academia/", "Academia"), ("/agencia/", "Agencia"), ("/blog/", "Blog")],
 "en": [("/en/branding/", "Branding"), ("/en/graphic-design/", "Design"),
        ("/en/digital-marketing/", "Marketing"), ("/en/market-research/", "Research"),
        ("/en/ai-automation/", "AI"), ("/en/academy/", "Academy"), ("/en/agency/", "Agency"), ("/en/blog/", "Blog")],
}

# Equivalencias entre páginas en español e inglés (para el selector de idioma y Google)
ALTS = {
 "/": "/en/", "/branding/": "/en/branding/", "/diseno-grafico/": "/en/graphic-design/",
 "/marketing-digital/": "/en/digital-marketing/", "/estudios-de-mercado/": "/en/market-research/",
 "/agencia/": "/en/agency/", "/ia-y-automatizacion/": "/en/ai-automation/", "/academia/": "/en/academy/", "/contacto/": "/en/contact/", "/aviso-legal/": "/en/legal-notice/", "/blog/": "/en/blog/",
 "/blog/como-preparar-un-brief-de-marca/": "/en/blog/how-to-write-a-brand-brief/",
 "/blog/que-incluye-un-manual-de-marca/": "/en/blog/what-brand-guidelines-include/",
 "/blog/estudio-de-mercado-para-abrir-un-negocio/": "/en/blog/market-research-before-opening-a-business/",
 "/blog/cuanto-cuesta-disenar-una-marca/": "/en/blog/how-much-does-brand-design-cost/",
 "/blog/seo-o-google-ads/": "/en/blog/seo-or-google-ads/",
 "/blog/automatizar-redes-sociales-con-ia/": "/en/blog/automate-social-media-with-ai/",
 "/blog/ia-para-administradores-de-fincas/": "/en/blog/ai-for-property-managers/",
 "/blog/filtrar-consultas-empresa-de-reformas/": "/en/blog/qualify-renovation-enquiries-with-ai/",
}
ALTS["/ia-y-automatizacion/ejemplos/"] = "/en/ai-automation/examples/"
import sys; sys.path.insert(0, HERE)
from subpaginas import SUBS, PARENT_NAMES
for _sp in SUBS: ALTS[_sp["path"]] = _sp["alt"]
ALTS.update({v: k for k, v in list(ALTS.items())})

UI = {
 "es": dict(html="es", locale="es_ES", skip="Saltar al contenido", menu="Menú", home="Trazzo, inicio", crumbs="Migas de pan",
            cta_nav="Hablemos", contact="/contacto/", cta_hero="Pedir propuesta", includes="Qué incluye",
            band_h="¿Tienes un proyecto en mente? Hablemos.", band_p="Cuéntanos qué necesitas y te respondemos en un máximo de 48 horas laborables.",
            band_btn="Cuéntanos tu proyecto",
            foot_p="Agencia de diseño, marketing e IA.<br>Diseño con intención y marketing con resultados.",
            foot_svc="Servicios", foot_links=[("/branding/", "Diseño de marca"), ("/diseno-grafico/", "Diseño gráfico"), ("/marketing-digital/", "Marketing digital"), ("/estudios-de-mercado/", "Estudios de mercado"), ("/ia-y-automatizacion/", "IA y automatización"), ("/ia-y-automatizacion/ejemplos/", "Ejemplos de IA"), ("/academia/", "Academia")],
            foot_more=[("/agencia/", "La agencia"), ("/blog/", "Blog"), ("/contacto/", "Contacto"), ("/aviso-legal/", "Aviso legal y privacidad")],
            switch="EN", switch_label="Read in English", faq="Dudas",
            proc_eyebrow="Proceso", proc_title="Así trabajamos contigo", proc_lead="Un método claro, en cinco pasos y sin sorpresas.",
            steps=[("Nos cuentas tu objetivo", "Qué quieres conseguir, para quién y con qué plazo."),
                   ("Revisamos lo que ya tienes", "Tu marca actual, tus datos, tu competencia y lo que ya funciona."),
                   ("Te proponemos un plan", "Alcance, fases y entregables por escrito. No empezamos hasta que lo apruebas."),
                   ("Trabajamos por fases", "Ves avances en cada fase y das tu opinión antes de seguir."),
                   ("Entregamos y explicamos", "Archivos finales listos para usar y una guía para que tu equipo los aplique.")],
            cli_eyebrow="Clientes", cli_title="Han confiado en nosotros", cli_lead="Empresas con las que hemos trabajado en marca, diseño, marketing y estudios de mercado.",
            org_desc="Agencia de branding, diseño gráfico, marketing digital, estudios de mercado y automatización con IA.",
            slogan="Diseño con intención y marketing con resultados",
            offers=["Diseño de identidad de marca", "Diseño gráfico", "Marketing digital", "Estudios de mercado", "Automatización con IA"] + ([] if HIDDEN else ["Cursos de IA"])),
 "en": dict(html="en", locale="en_GB", skip="Skip to content", menu="Menu", home="Trazzo, home", crumbs="Breadcrumb",
            cta_nav="Let's talk", contact="/en/contact/", cta_hero="Request a proposal", includes="What's included",
            band_h="Got a project in mind? Let's talk.", band_p="Tell us what you need and we'll get back to you within two working days.",
            band_btn="Tell us about your project",
            foot_p="Design, marketing and AI agency.<br>Design with intent, marketing with results.",
            foot_svc="Services", foot_links=[("/en/branding/", "Brand design"), ("/en/graphic-design/", "Graphic design"), ("/en/digital-marketing/", "Digital marketing"), ("/en/market-research/", "Market research"), ("/en/ai-automation/", "AI and automation"), ("/en/ai-automation/examples/", "AI examples"), ("/en/academy/", "Academy")],
            foot_more=[("/en/agency/", "The agency"), ("/en/blog/", "Blog"), ("/en/contact/", "Contact"), ("/en/legal-notice/", "Legal notice and privacy")],
            switch="ES", switch_label="Leer en español", faq="FAQ",
            proc_eyebrow="Process", proc_title="How we work with you", proc_lead="A clear method in five steps, with no surprises.",
            steps=[("You tell us your goal", "What you want to achieve, for whom and by when."),
                   ("We review what you have", "Your current brand, your data, your competitors and what already works."),
                   ("We propose a plan", "Scope, phases and deliverables in writing. We don't start until you approve it."),
                   ("We work in phases", "You see progress at every stage and give feedback before we move on."),
                   ("We deliver and explain", "Final files ready to use and a guide so your team can apply them.")],
            cli_eyebrow="Clients", cli_title="They trusted us", cli_lead="Businesses we have worked with on branding, design, marketing and market research.",
            org_desc="Branding, graphic design, digital marketing, market research and AI automation agency.",
            slogan="Design with intent, marketing with results",
            offers=["Brand identity design", "Graphic design", "Digital marketing", "Market research", "AI automation"] + ([] if HIDDEN else ["AI courses"])),
}

def lang_of(path): return "en" if path.startswith("/en/") else "es"

_pf = os.path.join(HERE, "perfiles.txt")
PERFILES = [l.strip() for l in open(_pf, encoding="utf-8") if l.strip().startswith("https://")] if os.path.exists(_pf) else []

def _social_name(u):
    for k, n in (("linkedin.", "LinkedIn"), ("instagram.", "Instagram"), ("behance.", "Behance"), ("sortlist.", "Sortlist"), ("clutch.", "Clutch")):
        if k in u: return n
    return None
SOCIAL = "".join(f'<a href="{u}" rel="me noopener" target="_blank">{_social_name(u)}</a>' for u in PERFILES if _social_name(u) in ("LinkedIn", "Instagram", "Behance"))
SOCIAL = f'<p class="social">{SOCIAL}</p>' if SOCIAL else ""

def _leer(nombre):
    ruta = os.path.join(HERE, nombre)
    return open(ruta, encoding="utf-8").read() if os.path.exists(ruta) else ""

# Chat de WhatsApp: solo aparece si src/whatsapp.txt contiene el número con prefijo (por ejemplo 34600000000)
WHATSAPP = "".join(c for c in _leer("whatsapp.txt") if c.isdigit())
CHAT = {l: _leer(f"chat_{l}.html").replace("__NUM__", WHATSAPP) if WHATSAPP else "" for l in ("es", "en")}
WA_LEGAL = {"es": " Si nos escribes por WhatsApp, la conversación pasa por ese servicio y se aplican también sus condiciones de privacidad." if WHATSAPP else "",
            "en": " If you message us on WhatsApp, the conversation goes through that service and its privacy terms also apply." if WHATSAPP else ""}

def org(lang):
    u = UI[lang]
    return {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": BASE + "/#trazzo",
            "name": "Trazzo", "url": BASE + ("/en/" if lang == "en" else "/"), "email": MAIL, "logo": BASE + "/img/trazzo-logo.png",
            "image": BASE + "/img/og-trazzo.png", "slogan": u["slogan"], "description": u["org_desc"],
            "alternateName": ["Agencia Trazzo", "Trazzo Agencia de diseño y marketing"],
            **({"sameAs": PERFILES} if PERFILES else {}),
            "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in u["offers"]]}

def esc(s): return html.escape(s, quote=True)

# Subrayado de pincel para destacar una palabra del titular
BRUSH = '<svg viewBox="0 0 300 30" preserveAspectRatio="none" aria-hidden="true"><path d="M4 20 C 70 6, 150 4, 296 14" stroke="#FF915F" stroke-width="7" fill="none" stroke-linecap="round" class="draw"/></svg>'
def hl(word): return f'<span class="hl">{word}{BRUSH}</span>'

def page(path, title, desc, body, schema=None, crumbs=None, kind="website"):
    lang = lang_of(path); u = UI[lang]
    url = BASE + path
    nav = "".join(f'<li><a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a></li>' for h, t in NAVS[lang] if h not in HIDDEN)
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
    if path == "/":
        ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": "Trazzo", "alternateName": "Agencia Trazzo", "url": BASE + "/"})
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(crumbs)]})
    if schema: ld += schema
    crumb_html = ""
    if crumbs and len(crumbs) > 1:
        crumb_html = f'<div class="crumbbar"><nav class="crumbs wrap" aria-label="{u["crumbs"]}">' + " › ".join(
            f'<a href="{p}">{n}</a>' if i < len(crumbs) - 1 else n for i, (n, p) in enumerate(crumbs)) + "</nav></div>"
    home = "/en/" if lang == "en" else "/"
    flinks = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in u["foot_links"] if h not in HIDDEN)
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
<p class="mail">{MAIL}</p>{SOCIAL}</div>
<div><h3>{u['foot_svc']}</h3><ul>{flinks}</ul></div>
<div><h3>Trazzo</h3><ul>{fmore}</ul></div>
</div>
<p class="legal">© 2026 Trazzo</p>
</div></footer>
<script>{{const b=document.getElementById('menu-btn'),n=document.getElementById('nav');b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.12}}):null;
document.querySelectorAll('.reveal').forEach(el=>io?io.observe(el):el.classList.add('in'))}}</script>
{CHAT[lang]}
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
            "provider": {"@id": BASE + "/#trazzo"}, "url": BASE + path}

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
    if path in HIDDEN: return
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
 ("/ia-y-automatizacion/", "IA y automatización", "Agentes de IA a medida que miden, vigilan, avisan y te proponen qué hacer cada día."),
]
svc_rows = "".join(f'<li class="reveal"><a href="{u}"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p><span class="go" aria-hidden="true">→</span></a></li>'
                   for i, (u, t, d) in enumerate(SERVICIOS))
marquee_items = "".join(f"<span>{t}</span>" for t in ["Branding", "Identidad visual", "Diseño gráfico", "Packaging", "Redes sociales", "SEO", "Google Ads", "Meta Ads", "Email marketing", "Estudios de mercado", "IA", "Automatización"])

# ---------- Inicio
add("/", "Trazzo · Branding, marketing e IA",
    "Trazzo es una agencia de diseño de marca, marketing digital, estudios de mercado y automatización con IA. Proyectos a medida, con un plan claro.",
    f"""<section class="hero"><div class="wrap grid">
<div><p class="eyebrow">Agencia de diseño, marketing e IA</p>
<h1>Marcas con intención para empresas que quieren {hl('crecer')}</h1>
<p class="lead">En Trazzo creamos marcas, piezas gráficas y estrategias de marketing que tienen un porqué. Primero entendemos tu mercado; después lo convertimos en una imagen y un plan que funcionan.</p>
<div class="actions"><a class="btn coral" href="/contacto/">Cuéntanos tu proyecto</a><a class="btn ghost" href="#servicios">Ver servicios</a></div>
<p class="note">Para empresas que empiezan, que crecen o que quieren renovarse.</p></div>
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
<div class="pillar reveal">{ICONS['plan']}<h3>Un plan claro</h3><p>Sabes qué vas a recibir, en qué fases y en qué plazo.</p></div>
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
add("/branding/", "Diseño de identidad de marca para empresas | Trazzo",
    "Diseño de logotipo, identidad visual y manual de marca para empresas. Analizamos tu mercado y tu competencia antes de diseñar.",
    page_hero("Diseño de marca", "Diseño de identidad de marca para empresas",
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
add("/diseno-grafico/", "Diseño gráfico para empresas: packaging, papelería y redes | Trazzo",
    "Diseño gráfico para empresas: papelería, packaging, presentaciones, catálogos y plantillas para redes, coherentes con tu marca y listos para imprenta.",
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
    ("¿Qué diferencia hay entre SEO y SEM?", "El SEO trabaja para que tu web aparezca en los resultados gratuitos de Google: tarda unos meses, pero los resultados se mantienen. El SEM son los anuncios de pago en buscadores, como Google Ads: dan visibilidad más rápido, pero solo mientras pagas. Lo habitual es combinarlos."),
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
 ("SEM y Google Ads", "Campañas en buscadores, Display, YouTube y Shopping. Palabras clave, anuncios, pujas y optimización continua para aprovechar mejor tu inversión."),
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
add("/marketing-digital/", "Marketing digital para empresas: SEO, SEM, redes y publicidad | Trazzo",
    "Marketing digital para empresas: estrategia, SEO, SEM y Google Ads, publicidad en redes, gestión de redes, email marketing y analítica. Con objetivos medibles.",
    page_hero("Marketing digital", "Marketing digital para empresas, con un plan y con datos",
              "Publicar sin estrategia cansa y no vende. Te ayudamos a decidir a quién hablar, en qué canales y con qué mensajes, a invertir bien en publicidad y a medir si funciona.",
              ["Estrategia", "SEO", "SEM y Google Ads", "Meta Ads", "LinkedIn y TikTok Ads", "Redes sociales", "Email marketing", "Analítica"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Servicios</p><h2>Todo el marketing digital, en un mismo equipo</h2></div>
<p class="lead">Contrata un canal concreto o un plan completo. Siempre partimos de una estrategia y de objetivos medibles.</p></div>
<div class="cards">{mk_cards}</div></div></section>
<section class="dark"><div class="wrap two">
<div class="reveal"><p class="eyebrow">Orgánico y de pago</p><h2>Visibilidad hoy y crecimiento a largo plazo</h2>
<p class="lead">La publicidad de pago (SEM y redes) te da visibilidad a corto plazo. El SEO, los contenidos y las redes construyen visibilidad que se mantiene sin pagar por cada clic. Combinamos los dos según tu objetivo y tu presupuesto.</p></div>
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
add("/estudios-de-mercado/", "Estudios de mercado a medida para empresas | Trazzo",
    "Estudios de mercado para empresas: competencia, precios, demanda, ubicación y mystery shopping. Informes a medida y cada dato con su fuente.",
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
<div class="sec-head"><div><p class="eyebrow">Metodología</p><h2>Un método para cada estudio, un informe a medida</h2></div>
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

# ---------- IA y automatización
IA_SIDE_ES = ('<div class="reveal"><p class="eyebrow">Aprende a hacerlo</p><h2>¿Prefieres aprender a hacerlo tú?</h2>'
  '<p class="lead">En la Academia Trazzo preparamos cursos cortos y prácticos para que tu equipo use la IA en marketing, redes y estudios de mercado.</p>'
  '<p><a class="btn ghost" href="/academia/">Ver la Academia</a></p></div>') if ACADEMIA else (
  '<div class="reveal"><p class="eyebrow">Dudas</p><h2>Preguntas frecuentes sobre automatización con IA</h2>'
  '<p class="lead">Si tienes un proceso que te quita tiempo, cuéntanoslo y te decimos si se puede automatizar.</p>'
  '<p><a class="btn coral" href="/contacto/">Cuéntanos tu proceso</a></p></div>')
IA_SIDE_EN = ('<div class="reveal"><p class="eyebrow">Learn how</p><h2>Would you rather learn to do it yourself?</h2>'
  '<p class="lead">At Trazzo Academy we prepare short, practical courses so your team can use AI for marketing, social media and market research.</p>'
  '<p><a class="btn ghost" href="/en/academy/">Visit the Academy</a></p></div>') if ACADEMIA else (
  '<div class="reveal"><p class="eyebrow">FAQ</p><h2>AI automation FAQ</h2>'
  '<p class="lead">If a process is eating up your time, tell us about it and we will tell you whether it can be automated.</p>'
  '<p><a class="btn coral" href="/en/contact/">Tell us about your process</a></p></div>')
IA_ICON = '<svg class="ico" viewBox="0 0 56 56" aria-hidden="true"><rect x="10" y="14" width="36" height="28" rx="10" fill="none" stroke="#FFF3EC" stroke-width="4"/><circle cx="22" cy="28" r="4" fill="#FF915F"/><circle cx="34" cy="28" r="4" fill="#FF915F"/><path d="M28 6v8M18 42l-4 8M38 42l4 8" stroke="#FFF3EC" stroke-width="4" stroke-linecap="round"/></svg>'
IA_GROUPS = [
 ("Marketing y redes sociales", [
  ("Agente diario de redes sociales", "Cada mañana mide tus métricas de Instagram, TikTok, LinkedIn o Facebook, te avisa si algo sube o cae, explica qué publicaciones han funcionado y te propone nuevas ideas de contenido."),
  ("Vigilante de campañas de pago", "Revisa a diario Google Ads y Meta Ads y te alerta de anuncios que gastan sin convertir, costes por cliente que se disparan o presupuestos que se agotan, con la acción recomendada en cada caso."),
  ("Informe semanal automático", "Junta en un único resumen los datos de tu web, redes, anuncios y email, con lo más importante explicado en dos minutos de lectura."),
  ("Contenidos con el tono de tu marca", "Borradores de publicaciones, newsletters y artículos SEO entrenados con tu manual de marca, listos para revisar y programar."),
  ("Vigilancia de la competencia", "Te avisa cuando un competidor cambia precios, lanza un producto, publica una campaña o recibe reseñas negativas."),
  ("Escucha de marca", "Detecta menciones de tu marca y de tu sector en redes y medios y te resume el sentimiento y los temas del momento."),
 ]),
 ("Clientes y ventas", [
  ("Respuesta a reseñas", "Lee las nuevas reseñas de Google y prepara respuestas en tu tono; tú solo apruebas. Las negativas te llegan como alerta."),
  ("Asistente para tu web o WhatsApp", "Responde preguntas frecuentes a cualquier hora, recoge los datos de contacto y pasa a tu equipo las conversaciones importantes."),
  ("Clasificación de correos y contactos", "Detecta qué mensajes son clientes potenciales, los puntúa, los guarda en tu CRM y prepara el primer borrador de respuesta."),
  ("Propuestas y presupuestos en minutos", "Genera propuestas a partir de tus plantillas y de los datos del cliente, con el formato y los precios de tu empresa."),
  ("Seguimiento comercial", "Te recuerda a quién contactar, redacta los correos de seguimiento y te avisa de las oportunidades que se están enfriando."),
 ]),
 ("Gestión y operaciones", [
  ("Facturas, tickets y documentos", "Lee facturas, albaranes o formularios, extrae los datos y los pasa a tu hoja de cálculo o programa de gestión."),
  ("Actas de reuniones", "Transcribe la reunión, resume las decisiones y envía a cada persona sus tareas con fecha."),
  ("Asistente con tus documentos", "Un buscador inteligente que responde a tu equipo con tus manuales, procedimientos y archivos internos."),
  ("Informes de dirección", "Cuadro de mando que se actualiza solo con ventas, costes y objetivos, y te explica en lenguaje claro qué ha cambiado."),
  ("Atención y soporte interno", "Respuestas a las dudas habituales del equipo sobre procesos, vacaciones o herramientas."),
 ]),
 ("Datos y mercado", [
  ("Estudio de mercado vivo", "Actualiza cada mes datos públicos de población, demanda y competencia de tus zonas y te avisa de los cambios."),
  ("Seguimiento de precios", "Recoge los precios publicados por tu competencia y te muestra cómo evolucionan frente a los tuyos."),
  ("Análisis de opiniones", "Analiza cientos de reseñas o encuestas y te dice qué valoran tus clientes, qué les molesta y qué piden."),
 ]),
]
def ia_groups_html(groups, eyebrow):
    out = ""
    for title, items in groups:
        cards = "".join(f'<div class="card reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in items)
        out += f'<div class="ia-group"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2><div class="cards">{cards}</div></div>'
    return out
f_items = [
    ("¿Necesito saber de inteligencia artificial?", "No. Nosotros diseñamos, configuramos y mantenemos la automatización. Tú recibes los avisos, informes o borradores en el canal que ya usas: correo, WhatsApp, Slack o una hoja de cálculo."),
    ("¿Qué herramientas utilizáis?", "Elegimos las que mejor encajan en cada caso: modelos de IA como ChatGPT, Claude o Gemini, plataformas de automatización como Make, n8n o Zapier, y las conexiones oficiales de Google, Meta y otras herramientas que ya uses."),
    ("¿Qué pasa con mis datos?", "Diseñamos cada automatización cumpliendo el RGPD: usamos solo los datos necesarios, con servicios que ofrecen garantías de privacidad, y te explicamos por escrito qué datos se usan y dónde se guardan."),
    ("¿Se puede automatizar cualquier proceso?", "Casi cualquier tarea repetitiva que siga unas reglas o se base en datos y textos. En el diagnóstico te decimos qué merece la pena automatizar y qué no, y cuánto tiempo puedes ahorrar."),
    ("¿Tiene costes de mantenimiento?", "Algunas herramientas tienen una cuota mensual o un coste por uso, que pagas directamente al proveedor. En la propuesta te detallamos esos costes antes de empezar."),
    ("¿La IA toma decisiones por mí?", "No, salvo que tú lo quieras. Lo habitual es que la IA prepare, avise y proponga, y que una persona de tu equipo apruebe lo importante."),
]
fh, fs = faq(f_items)
add("/ia-y-automatizacion/", "Automatización con IA para empresas: agentes a medida | Trazzo",
    "Automatización de procesos con inteligencia artificial para empresas: agentes que miden tus redes, vigilan tus campañas, responden y preparan informes.",
    page_hero("IA y automatización", "Automatización con IA, hecha a medida de tu empresa",
              "Diseñamos agentes de inteligencia artificial que trabajan cada día por ti: miden, vigilan, avisan, redactan y te proponen qué hacer. Procesos de cualquier tipo, personalizados para tu forma de trabajar.",
              ["Agentes de IA", "Alertas automáticas", "Informes que se hacen solos", "Redes y campañas", "Ventas y clientes", "Gestión interna"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Qué podemos automatizar</p><h2>Qué puede hacer un agente de IA por ti</h2></div>
<p class="lead">Cada automatización se diseña para tu empresa. Estos son algunos de los procesos que más tiempo ahorran.</p></div>
{ia_groups_html(IA_GROUPS, "Automatizaciones")}
</div></section>
<section class="cream"><div class="wrap two"><div><h2>Míralo con un ejemplo</h2></div>
<div class="reveal"><p class="lead">Hemos preparado una demostración con cuatro empresas ficticias: qué llega, qué deja listo la IA y qué decide una persona.</p><p><a class="btn" href="/ia-y-automatizacion/ejemplos/">Ver los ejemplos</a></p></div></div></section>
<section class="dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Por qué con Trazzo</p><h2>Sabemos de IA y sabemos de marketing</h2></div>
<p class="lead">Una automatización solo es útil si entiende tu negocio. Unimos el conocimiento técnico de la IA con el trabajo en marca, marketing y análisis de datos.</p></div>
<div class="pillars">
<div class="pillar reveal">{IA_ICON}<h3>A medida</h3><p>Nada de plantillas genéricas: diseñamos cada agente para tus datos, tus herramientas y tu forma de trabajar.</p></div>
<div class="pillar reveal">{ICONS['analisis']}<h3>Pensado para decidir</h3><p>No solo recoge datos: te dice qué ha pasado, por qué importa y qué te recomendamos hacer.</p></div>
<div class="pillar reveal">{ICONS['plan']}<h3>Tú tienes el control</h3><p>La IA prepara y avisa; las decisiones importantes las aprueba tu equipo.</p></div>
<div class="pillar reveal">{ICONS['persona']}<h3>Datos protegidos</h3><p>Cumplimos el RGPD y te explicamos por escrito qué datos se usan y dónde.</p></div>
</div></div></section>
<section class="cream"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Cómo trabajamos</p><h2>De la idea al agente funcionando</h2></div>
<p class="lead">Empezamos por un proceso, comprobamos que ahorra tiempo y después ampliamos.</p></div>
{steps_html([("Diagnóstico", "Revisamos tus tareas repetitivas y elegimos las que más tiempo te pueden ahorrar."), ("Propuesta", "Qué hará el agente, con qué herramientas, cuánto cuesta y qué datos usa."), ("Prototipo", "Lo construimos y lo probamos con tus datos reales."), ("Puesta en marcha", "Lo conectamos a tus herramientas y formamos a tu equipo."), ("Seguimiento", "Lo revisamos y mejoramos con el uso.")], key=1)}
</div></section>
<section><div class="wrap two">
{IA_SIDE_ES}
<div class="reveal">{fh}</div>
</div></section>
""", schema=[fs, service_schema("Automatización con inteligencia artificial", "Agentes de IA y automatización de procesos a medida para empresas.", "/ia-y-automatizacion/")],
    crumbs=[("Inicio", "/"), ("IA y automatización", "/ia-y-automatizacion/")])

# ---------- Academia
CURSOS = [
 ("Estudio de mercado en una tarde con IA", "Cómo encontrar datos de población, demanda y competencia, y convertirlos en conclusiones claras con ayuda de la IA."),
 ("Un mes de contenido para redes con IA", "Planifica el calendario, escribe los textos con el tono de tu marca y prepara las piezas en pocas horas."),
 ("Analiza a tu competencia con IA", "Un método paso a paso para comparar precios, mensajes, reseñas y presencia online de tus competidores."),
 ("Textos y SEO de tu web con IA", "Investiga palabras clave, escribe páginas de servicio y artículos que posicionan, sin perder tu tono."),
 ("Campañas de Google Ads y Meta Ads con IA", "Crea anuncios, públicos y variaciones, y aprende a leer los resultados con la IA como copiloto."),
 ("Tu primer agente de IA", "Monta, sin programar, un agente que cada semana te envía tus métricas y te avisa de lo importante."),
 ("Responde reseñas y mensajes con IA", "Plantillas y procesos para contestar rápido y bien a clientes en Google, redes y correo."),
 ("Tu marca con IA: del brief al manual", "Usa la IA para preparar el brief, explorar conceptos y ordenar tu identidad de marca."),
]
curso_cards = "".join(f'<div class="card reveal"><span class="soon">Próximamente</span><h3>{t}</h3><p>{d}</p></div>' for t, d in CURSOS)
add("/academia/", "Academia Trazzo: cursos de IA para marketing y empresas",
    "Cursos cortos y prácticos para usar la inteligencia artificial en marketing, redes sociales, SEO y estudios de mercado. Vídeo, guía en PDF y plantillas.",
    page_hero("Academia Trazzo", "Cursos de IA prácticos para empresas",
              "Aprende a usar la inteligencia artificial en tu día a día con cursos cortos: un proceso concreto en cada curso, explicado paso a paso, con plantillas listas para usar.",
              ["Vídeos cortos", "Guía en PDF", "Plantillas", "Paso a paso", "A tu ritmo"], cta="Apuntarme a la lista de espera")
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Cursos</p><h2>Un proceso en cada curso</h2></div>
<p class="lead">Estamos preparando los primeros cursos. Apúntate a la lista de espera y te avisamos en cuanto estén disponibles.</p></div>
<div class="cards">{curso_cards}</div></div></section>
<section class="dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Formato</p><h2>Qué incluye cada curso</h2></div></div>
<div class="pillars">
<div class="pillar reveal">{IA_ICON}<h3>Vídeos cortos</h3><p>Lecciones breves que van al grano, para verlas cuando quieras.</p></div>
<div class="pillar reveal">{ICONS['plan']}<h3>Guía en PDF</h3><p>El proceso completo por escrito, para tenerlo a mano mientras lo aplicas.</p></div>
<div class="pillar reveal">{ICONS['entrega']}<h3>Plantillas e instrucciones</h3><p>Instrucciones para la IA, hojas de cálculo y plantillas listas para copiar.</p></div>
<div class="pillar reveal">{ICONS['analisis']}<h3>Casos prácticos</h3><p>Ejemplos aplicados a empresas, para que lo pongas en marcha el mismo día.</p></div>
</div></div></section>
<section class="cream"><div class="wrap two">
<div><p class="eyebrow">Lista de espera</p><h2>Sé de los primeros en saberlo</h2>
<p class="lead">Escríbenos con el asunto «Lista de espera Academia» y dinos qué curso te interesa más. Te avisaremos cuando se publique.</p>
<p><a class="btn coral" id="wait-btn" href="/contacto/">Apuntarme por correo</a></p></div>
<div><h2>¿Formación para tu equipo?</h2><p>También preparamos sesiones de formación en IA a medida para equipos, sobre vuestras propias herramientas y procesos.</p>
<p><a class="btn ghost" href="/contacto/">Pedir información</a></p></div>
</div></section>
<script>{{document.getElementById('wait-btn').href='mail'+'to:'+'{MAIL}'+'?subject=Lista%20de%20espera%20Academia%20Trazzo'}}</script>
""", crumbs=[("Inicio", "/"), ("Academia", "/academia/")], priority="0.7")

# ---------- La agencia
add("/agencia/", "La agencia: quiénes somos y cómo trabajamos | Trazzo",
    "Trazzo es una agencia de branding, marketing e IA que une diseño y análisis del mercado. Conoce cómo trabajamos.",
    page_hero("La agencia", "Diseño y análisis, en la misma agencia",
              "Trazzo nació para unir dos cosas que suelen ir por separado: el diseño y el análisis del mercado. Nos gusta que una marca sea bonita, pero sobre todo que funcione.",
              ["Diseño de marca", "Diseño gráfico", "Marketing digital", "Estudios de mercado"], cta="Cuéntanos tu proyecto")
    + """<section><div class="wrap two">
<div class="reveal"><p class="eyebrow">Cómo somos</p><h2>Un equipo cercano, con un método claro</h2></div>
<div class="reveal"><p class="lead">Trabajamos con empresas que se lanzan, que están creciendo o que quieren renovar su imagen. Escuchamos, analizamos tu mercado, te proponemos un plan y nos ponemos manos a la obra.</p>
<p>Cada proyecto tiene una dirección creativa que es tu persona de referencia de principio a fin. Según lo que necesites, coordina a especialistas en SEO, desarrollo web o producción.</p></div>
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
    "Cuéntanos tu proyecto de marca, diseño, marketing, estudio de mercado o IA y te respondemos en un máximo de 48 horas laborables.",
    f"""<section class="page-hero"><div class="wrap two">
<div><p class="eyebrow">Contacto</p><h1>Cuéntanos tu proyecto</h1>
<p class="lead">Escríbenos y te respondemos en un máximo de 48 horas laborables. Si nos cuentas estos puntos, la primera respuesta ya será útil:</p>
<ul class="list"><li>Qué hace tu empresa y a quién vende.</li><li>Qué necesitas: marca, diseño, marketing, un estudio de mercado o automatizar un proceso con IA.</li><li>Para cuándo lo necesitas.</li><li>Si ya tienes marca, web o datos de partida.</li></ul></div>
<div class="card" style="color:#111"><h2 style="font-size:clamp(28px,3vw,40px)">Escríbenos</h2>
<p class="mail" id="mail" style="font-size:20px">{MAIL}</p>
<p><a class="btn coral" id="mail-btn" href="#mail">Escribir un correo</a></p></div>
</div></section>
<script>{{const m=document.getElementById('mail').textContent.trim();document.getElementById('mail-btn').href='mail'+'to:'+m+'?subject=Proyecto%20para%20Trazzo'}}</script>
""", crumbs=[("Inicio", "/"), ("Contacto", "/contacto/")], priority="0.7")

# ---------- Aviso legal (la ley obliga a identificar a la persona titular de la web)
add("/aviso-legal/", "Aviso legal y privacidad | Trazzo",
    "Aviso legal y política de privacidad de la web de Trazzo.",
    f"""<section><div class="wrap"><div class="article">
<h1>Aviso legal y privacidad</h1>
<p><b>Titular:</b> Eva Moreno Castillo, que opera con la marca Trazzo. <b>NIF:</b> 47581108L. <b>Correo:</b> {MAIL}.</p>
<h2>Uso de la web</h2><p>Esta web informa sobre los servicios de Trazzo. Los textos, imágenes y diseños son propiedad de Trazzo y no pueden reproducirse sin permiso.</p>
<h2>Datos personales</h2><p>Si nos escribes por correo, usamos tus datos solo para responderte y, si llegamos a trabajar juntos, para gestionar el proyecto. No los cedemos a terceros ni los usamos para enviarte publicidad. Puedes pedir que los borremos escribiendo al correo de contacto.{WA_LEGAL["es"]}</p>
<h2>Cookies</h2><p>Esta web no usa cookies propias de seguimiento ni publicidad. Las tipografías se cargan desde Google Fonts.</p>
</div></div></section>
""", crumbs=[("Inicio", "/"), ("Aviso legal", "/aviso-legal/")], priority="0.2")

# ---------- Blog
POSTS = [
 dict(slug="ia-para-administradores-de-fincas", title="IA para administradores de fincas: qué puede automatizar",
  desc="Qué tareas de una administración de fincas puede preparar la inteligencia artificial, cuáles debe decidir una persona y cómo empezar sin cambiar de programa.",
  intro="Un aviso de humedades por correo, una duda sobre un recibo por WhatsApp y una llamada por el ascensor, todo en la misma mañana. La inteligencia artificial no puede llevar una comunidad, pero sí puede ordenar lo que entra y dejar preparada una parte del trabajo.",
  body="""<h2>El problema no es solo la cantidad</h2>
<p>En una <a href="https://xpertix.com/datos-administradores-fincas-la-zorrera-2026/" rel="nofollow noopener" target="_blank">encuesta a 54 despachos</a> hecha en una jornada del sector en septiembre de 2026, la mediana era de 100 entradas al día, y 43 despachos las recibían por cuatro canales o más. La publica un consultor y no representa a todo el sector, pero describe bien la situación: antes de resolver nada, alguien tiene que averiguar de qué comunidad se trata, si es urgente y a quién le toca.</p>
<h2>Qué puede preparar la IA</h2>
<h3>1. Ordenar el correo</h3><p>Un asistente puede leer cada mensaje, proponer la comunidad, el tema y la urgencia, y señalar los que no entiende para que los revise una persona.</p>
<h3>2. Redactar borradores de respuesta</h3><p>Acuses de recibo, peticiones de datos que faltan o respuestas a dudas repetidas. El borrador queda listo y alguien del despacho lo aprueba antes de enviarlo.</p>
<h3>3. Preparar los partes de incidencias</h3><p>A partir del mensaje del vecino, puede rellenar una ficha con la dirección, la descripción, las fotos recibidas y lo que falta por preguntar.</p>
<h3>4. Hacer un primer borrador de actas y circulares</h3><p>Con tus notas y tu plantilla, puede dejar un texto inicial. Los acuerdos, las votaciones y los nombres hay que comprobarlos siempre.</p>
<h3>5. Resumir lo pendiente</h3><p>Un <a href="/ia-y-automatizacion/informes-automaticos/">informe automático</a> cada lunes con las incidencias abiertas ayuda a que ninguna se quede olvidada.</p>
<h2>Qué debe seguir decidiendo una persona</h2>
<ul><li><b>Las urgencias:</b> una fuga, un ascensor parado o un riesgo para alguien necesitan un canal directo, no una bandeja automática.</li>
<li><b>Los conflictos entre vecinos</b> y las reclamaciones.</li>
<li><b>Las cuestiones legales y económicas:</b> interpretar un estatuto, reclamar una deuda o autorizar un gasto.</li>
<li><b>El envío final,</b> al menos hasta comprobar durante un tiempo que las propuestas son fiables.</li></ul>
<h2>Los datos de los vecinos</h2>
<p>Los mensajes contienen nombres, direcciones, teléfonos y, a veces, información delicada. Antes de usar una herramienta conviene saber qué datos recibe, dónde los guarda, durante cuánto tiempo y si los utiliza para entrenar sus modelos. También hay que revisar con tu asesor de protección de datos qué contratos hacen falta con cada proveedor. Para las primeras pruebas basta con mensajes inventados.</p>
<h2>Cómo empezar sin cambiar de programa</h2>
<ol><li><b>Escribe quién se encarga de cada tipo de incidencia.</b> Si no está claro para tu equipo, tampoco lo estará para la IA.</li>
<li><b>Elige una sola tarea y un solo buzón.</b> Clasificar el correo suele ser un buen comienzo.</li>
<li><b>Prueba con 20 mensajes ficticios</b> que se parezcan a los de una semana normal.</li>
<li><b>Mide dos cosas:</b> cuántas propuestas eran correctas y cuánto tiempo ha costado revisarlas.</li>
<li><b>Amplía solo si compensa.</b> Si revisar lleva lo mismo que hacerlo a mano, hay que ajustar o parar.</li></ol>
<p>Mira antes lo que ya incluye tu programa de gestión. Si resuelve bien esa tarea, no necesitas pagar otra herramienta.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿La IA puede contestar sola a los vecinos?</h3><p>Técnicamente sí, pero no es la mejor forma de empezar. Es más prudente que prepare borradores y que una persona los apruebe.</p>
<h3>¿Hace falta un despacho grande?</h3><p>No. Lo importante es que haya una tarea repetida con frecuencia y unas reglas claras para resolverla.</p>
<p>¿Quieres ver cómo funcionaría en tu despacho? <a href="/ia-y-automatizacion/">Mira cómo trabajamos la automatización con IA</a> o <a href="/contacto/">cuéntanos qué tarea te quita más tiempo</a>.</p>"""),
 dict(slug="filtrar-consultas-empresa-de-reformas", title="Cómo filtrar consultas en una empresa de reformas con IA",
  desc="Qué preguntar antes de visitar una obra, cómo ordenar las consultas de reformas y qué puede preparar la IA. Incluye una plantilla para tu formulario.",
  intro="«Hola, quería presupuesto para una reforma». Con ese mensaje no se puede saber si es un baño o un piso entero, si corre prisa o si encaja con lo que haces. Un buen filtro consigue esa información antes de la primera llamada.",
  body="""<h2>Filtrar no es poner barreras</h2>
<p>El objetivo no es atender a menos gente, sino llegar a cada conversación con lo necesario para ser útil. También le sirve al cliente: ordena sus ideas y sabe antes si eres la empresa adecuada.</p>
<h2>Las preguntas que ahorran una visita</h2>
<ul><li><b>Dónde está la obra.</b> Municipio o zona; la dirección exacta puede esperar.</li>
<li><b>Qué quiere reformar.</b> Baño, cocina, vivienda completa, local u otro espacio.</li>
<li><b>Cuántos metros tiene,</b> aunque sean aproximados.</li>
<li><b>En qué estado está.</b> Aquí ayudan mucho tres o cuatro fotos.</li>
<li><b>Para cuándo la necesita</b> y si el inmueble estará ocupado durante la obra.</li>
<li><b>Qué presupuesto ha previsto.</b> Mejor con intervalos y con la opción «todavía no lo sé».</li></ul>
<h2>Plantilla para tu formulario</h2>
<div class="tpl"><p><b>¿Qué quieres reformar?</b> Baño / cocina / vivienda completa / local / otro.<br><b>¿Dónde está?</b> Municipio o zona.<br><b>Superficie aproximada:</b> metros cuadrados.<br><b>¿Cuándo te gustaría empezar?</b> Lo antes posible / en 3 meses / en 6 meses / sin fecha.<br><b>Presupuesto previsto:</b> intervalos, o «todavía no lo sé».<br><b>¿Tienes proyecto o planos?</b> Sí / no.<br><b>Fotos:</b> hasta cinco.<br><b>Cuéntanos qué te gustaría cambiar:</b> texto libre.<br><b>Nombre y forma de contacto.</b></p></div>
<p>Deja como obligatorias solo las preguntas imprescindibles. Un formulario demasiado largo también puede hacerte perder buenas consultas.</p>
<h2>Qué puede hacer la IA con esas respuestas</h2>
<h3>1. Resumir la consulta</h3><p>Convierte el texto, los datos y la lista de fotos en una ficha que se lee en un minuto.</p>
<h3>2. Detectar lo que falta</h3><p>Si no hay metros o fecha, prepara la pregunta para que no tengas que escribirla tú.</p>
<h3>3. Compararla con tus criterios</h3><p>Tú decides las zonas, los tipos de obra y los plazos que aceptas. La IA señala qué encaja y qué conviene revisar.</p>
<h3>4. Preparar la respuesta</h3><p>Deja un borrador distinto para proponer una llamada, pedir información o explicar con amabilidad que no es un trabajo que hagáis.</p>
<h2>Lo que no debería hacer</h2>
<ul><li><b>Dar un precio cerrado.</b> Una foto no enseña el estado de las instalaciones ni todo lo que puede aparecer al abrir una pared.</li>
<li><b>Rechazar clientes sin que nadie lo revise.</b> Una consulta mal explicada puede ser una buena obra.</li>
<li><b>Sustituir la visita.</b> El filtro sirve para decidir cuáles merecen la pena y llegar preparado.</li></ul>
<h2>Empieza sin tecnología</h2>
<p>Revisa tus últimas 20 consultas y apunta qué tuviste que preguntar después en cada una. Lo que más se repita debe estar en el formulario. Cuando funcione, tendrá sentido automatizar el resumen y las respuestas. Si recibes pocas consultas al mes, puede que el formulario sea suficiente.</p>
<p>Recuerda explicar para qué usarás los datos y las fotos, y pedir solo lo que necesites.</p>
<h2>Preguntas frecuentes</h2>
<h3>¿Funciona también con WhatsApp?</h3><p>Sí. Lo más sencillo es responder con un enlace al formulario. También se pueden hacer las preguntas dentro del chat, aunque requiere más configuración.</p>
<h3>¿Preguntar el presupuesto espanta a los clientes?</h3><p>Puede incomodar si parece un examen. Explica que sirve para proponer soluciones realistas y permite responder «todavía no lo sé».</p>
<p>Si quieres un filtro adaptado a tus obras, <a href="/ia-y-automatizacion/">mira cómo trabajamos la automatización con IA</a> o <a href="/contacto/">cuéntanos cómo recibes ahora las consultas</a>.</p>"""),
 dict(slug="automatizar-redes-sociales-con-ia", title="Cómo automatizar las redes sociales de tu empresa con IA",
  desc="Qué partes de las redes sociales se pueden automatizar con inteligencia artificial, qué herramientas usar y qué conviene seguir haciendo a mano.",
  intro="Gestionar las redes de una empresa lleva horas cada semana: pensar ideas, escribir textos, diseñar, publicar, responder y revisar los datos. La inteligencia artificial puede encargarse de buena parte de ese trabajo, siempre que sepas qué automatizar y qué no.",
  body="""<h2>Qué se puede automatizar</h2>
<h3>1. Las ideas de contenido</h3><p>Una IA puede analizar qué publicaciones te han funcionado mejor, qué temas preocupan a tus clientes y qué publica tu competencia, y proponerte cada semana una lista de ideas. Tú eliges cuáles se hacen.</p>
<h3>2. Los primeros borradores de texto</h3><p>Con una buena guía de tono de marca, herramientas como ChatGPT, Claude o Gemini escriben borradores de publicaciones, guiones de reels y variaciones para anuncios. La clave es darles ejemplos de cómo habla tu marca.</p>
<h3>3. La adaptación a cada red</h3><p>Un mismo contenido puede convertirse automáticamente en un carrusel para Instagram, un texto más largo para LinkedIn y un guion corto para TikTok.</p>
<h3>4. La programación</h3><p>Las herramientas de programación de Meta, LinkedIn o plataformas como Metricool o Buffer publican a la hora adecuada sin que tengas que estar pendiente.</p>
<h3>5. Las respuestas frecuentes</h3><p>Los mensajes repetidos, como horarios, precios orientativos o cómo pedir cita, se pueden responder con respuestas sugeridas por IA que una persona revisa.</p>
<h3>6. La medición</h3><p>Es la parte que más tiempo ahorra. Un <a href="/ia-y-automatizacion/agente-ia-redes-sociales/">agente de IA</a> puede recoger cada día tus métricas, avisarte de cambios y escribirte un resumen con lo que ha funcionado y lo que conviene cambiar.</p>
<h2>Qué no conviene automatizar</h2>
<ul><li><b>La estrategia:</b> qué quieres conseguir y con quién quieres hablar lo decides tú.</li>
<li><b>La revisión final:</b> nada debería publicarse sin que una persona lo lea.</li>
<li><b>Las conversaciones delicadas:</b> quejas, crisis o mensajes personales necesitan a una persona.</li>
<li><b>Tu voz:</b> la IA ayuda a escribir, pero el contenido que conecta suele tener experiencias y opiniones reales de tu empresa.</li></ul>
<h2>Un flujo sencillo para empezar</h2>
<ol><li>Escribe una guía de tono de marca de una página, con ejemplos de publicaciones que te gusten.</li>
<li>Pide cada lunes a la IA diez ideas a partir de esa guía y de tus mejores publicaciones del mes.</li>
<li>Elige tres, genera los borradores y edítalos.</li>
<li>Diseña con plantillas de tu marca y programa las publicaciones.</li>
<li>Cada viernes, revisa un resumen automático de resultados y ajusta.</li></ol>
<h2>Herramientas habituales</h2>
<ul><li><b>Asistentes de IA:</b> ChatGPT, Claude o Gemini, para ideas y textos.</li>
<li><b>Diseño:</b> Canva, con sus funciones de IA y tus plantillas de marca.</li>
<li><b>Programación y métricas:</b> Meta Business Suite, Metricool o Buffer.</li>
<li><b>Automatización:</b> Make, Zapier o n8n, para conectar todo lo anterior y crear <a href="/ia-y-automatizacion/informes-automaticos/">informes automáticos</a>.</li></ul>
<h2>Cuidado con los datos</h2>
<p>Si conectas herramientas de IA a tus cuentas o a datos de clientes, comprueba qué información compartes, usa accesos oficiales y nunca contraseñas, y revisa que cumples el RGPD.</p>
<p>Si prefieres que lo montemos por ti, mira nuestra página de <a href="/ia-y-automatizacion/">IA y automatización</a> o la de <a href="/marketing-digital/gestion-de-redes-sociales/">gestión de redes sociales</a>, o <a href="/contacto/">escríbenos</a>.</p>"""),
 dict(slug="seo-o-google-ads", title="SEO o Google Ads: qué le conviene a tu empresa",
  desc="Diferencias entre SEO y Google Ads: coste, plazos y resultados. Cuándo conviene cada uno y cómo combinarlos para conseguir clientes desde Google.",
  intro="Las dos formas de aparecer en Google son el SEO, que posiciona tu web en los resultados gratuitos, y Google Ads, que te muestra en los anuncios. No compiten entre sí: resuelven necesidades distintas. Te explicamos cómo elegir.",
  body="""<h2>La diferencia en una frase</h2>
<p>Con <b>Google Ads</b> pagas por cada clic y puedes aparecer en poco tiempo; cuando dejas de pagar, desapareces. Con el <b>SEO</b> inviertes en mejorar tu web y tus contenidos; tarda más en dar resultados, pero las visitas no se cortan cuando dejas de invertir.</p>
<h2>Comparativa rápida</h2>
<ul><li><b>Velocidad:</b> Google Ads puede dar visitas en poco tiempo. El SEO suele necesitar entre 3 y 6 meses para empezar a moverse.</li>
<li><b>Coste:</b> en Google Ads pagas cada clic, además de la gestión. En SEO pagas el trabajo, no las visitas.</li>
<li><b>Duración:</b> los anuncios paran cuando se acaba el presupuesto. Una página bien posicionada puede atraer visitas durante años.</li>
<li><b>Control:</b> en Google Ads eliges palabras clave, textos y presupuesto al momento. En SEO, la posición la decide Google.</li>
<li><b>Confianza:</b> muchas personas confían más en los resultados que no son anuncios.</li></ul>
<h2>Cuándo conviene Google Ads</h2>
<ul><li>Necesitas clientes ya, por ejemplo al abrir un negocio o lanzar un servicio.</li>
<li>Tienes una promoción o una campaña con fecha.</li>
<li>Quieres probar rápido qué búsquedas y qué mensajes atraen clientes.</li>
<li>Tu sector es tan competido que posicionarte de forma orgánica llevaría mucho tiempo.</li></ul>
<p>Más información en nuestra página de <a href="/marketing-digital/google-ads/">gestión de Google Ads</a>.</p>
<h2>Cuándo conviene el SEO</h2>
<ul><li>Quieres reducir lo que dependes de la publicidad a medio plazo.</li>
<li>Tus clientes buscan información antes de comprar y puedes responder a sus preguntas con contenidos.</li>
<li>Tu negocio tiene una visión de largo plazo y puedes esperar unos meses.</li></ul>
<p>Más información en nuestra página de <a href="/marketing-digital/seo-para-pymes/">SEO para empresas</a>.</p>
<h2>La mejor opción suele ser combinarlos</h2>
<p>Para la mayoría de empresas, la estrategia más sensata es empezar con <b>Google Ads</b> para ganar visibilidad pronto y, a la vez, trabajar el <b>SEO</b>. Los anuncios además te dicen qué búsquedas convierten mejor, y esas son las que conviene posicionar de forma orgánica. Con el tiempo, a medida que el SEO funciona, puedes reducir la inversión en anuncios.</p>
<h2>Antes de invertir en cualquiera de los dos</h2>
<ul><li><b>Mide:</b> configura Google Analytics 4 y Search Console para saber de dónde llegan tus clientes.</li>
<li><b>Revisa tu web:</b> si la página no convence, ni el SEO ni los anuncios darán resultado.</li>
<li><b>Define tu objetivo:</b> llamadas, formularios o ventas. Sin un objetivo claro no se puede saber si funciona.</li></ul>
<p>Si no sabes por dónde empezar, <a href="/contacto/">cuéntanos tu caso</a> y te proponemos un plan de <a href="/marketing-digital/">marketing digital</a> a tu medida.</p>"""),
 dict(slug="cuanto-cuesta-disenar-una-marca", title="Cuánto cuesta diseñar una marca para tu empresa",
  desc="Precios orientativos de un logotipo y de una identidad de marca completa en España, qué incluye cada opción y qué hace subir o bajar el presupuesto.",
  intro="Es una de las primeras preguntas de cualquier empresa que quiere renovar su imagen. La respuesta corta es «depende», pero hay rangos orientativos y factores claros que explican por qué dos presupuestos pueden ser tan distintos.",
  body="""<h2>Rangos orientativos de precio</h2>
<p>Según los comparadores de precios de servicios profesionales en España, estos son los rangos habituales. Son cifras de mercado orientativas, no nuestras tarifas:</p>
<ul><li><b>Solo logotipo:</b> entre unos 300 y 1.200 €. En la parte baja suelen estar los servicios «low cost», con pocas propuestas y sin aplicaciones.</li>
<li><b>Identidad completa con freelance junior:</b> entre unos 800 y 1.500 €.</li>
<li><b>Identidad completa con freelance senior:</b> entre unos 2.000 y 5.000 €.</li>
<li><b>Identidad completa con agencia:</b> entre unos 3.000 y 15.000 €, según el alcance.</li></ul>
<h2>Qué incluye cada opción</h2>
<p>Un logotipo es solo una pieza. Una <b>identidad de marca completa</b> suele incluir el logotipo y sus versiones, la paleta de colores, las tipografías, la papelería básica, las aplicaciones digitales y el <a href="/branding/manual-de-marca/">manual de marca</a>. Cuando compares presupuestos, comprueba qué entra en cada uno: a veces el más barato no incluye el manual ni las aplicaciones.</p>
<h2>Qué hace subir o bajar el precio</h2>
<h3>El análisis previo</h3><p>Estudiar tu mercado, tu competencia y a tu cliente lleva tiempo, pero es lo que hace que la marca te diferencie en lugar de parecerse a todas.</p>
<h3>El número de aplicaciones</h3><p>No es lo mismo diseñar el logotipo y una tarjeta que preparar papelería, plantillas para redes, presentaciones, señalética y packaging.</p>
<h3>Las propuestas y revisiones</h3><p>Cuantas más propuestas iniciales y rondas de cambios incluya el proyecto, más horas de trabajo supone.</p>
<h3>Si es una marca nueva o un rediseño</h3><p>Un <a href="/branding/rebranding/">rebranding</a> exige revisar lo que ya existe y planificar la transición; una marca nueva parte de cero.</p>
<h3>Los derechos y los archivos</h3><p>Comprueba que recibes los archivos en todos los formatos y que la cesión de derechos del logotipo final está incluida.</p>
<h2>Cómo pedir presupuestos comparables</h2>
<ul><li>Envía el mismo <a href="/blog/como-preparar-un-brief-de-marca/">brief</a> a todas las agencias o profesionales.</li>
<li>Pide que detallen entregables, número de propuestas, revisiones y plazos.</li>
<li>Pregunta si el precio incluye el manual de marca y la cesión de derechos.</li>
<li>Pide ver un ejemplo de cómo trabajan, no solo el resultado final.</li></ul>
<h2>Una marca es una inversión</h2>
<p>Una buena identidad te acompaña durante años y se aplica en todo lo que hace tu empresa. Más que buscar el precio más bajo, compara qué recibes y si el proyecto empieza por entender tu mercado.</p>
<p>Si quieres una propuesta a medida para tu empresa, <a href="/branding/">mira cómo trabajamos el diseño de marca</a> o <a href="/contacto/">escríbenos</a>.</p>"""),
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
<p>Un negocio que empieza puede tener suficiente con un manual básico: logotipo, colores, tipografías y unas pocas aplicaciones. Una empresa con varios equipos o sedes necesita un manual completo con todas las aplicaciones y plantillas.</p>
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
add("/blog/", "Blog de marca, diseño, marketing e IA | Trazzo",
    "Guías prácticas sobre diseño de marca, marketing digital, estudios de mercado e inteligencia artificial para empresas.",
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
 ("/en/ai-automation/", "AI and automation", "Custom AI agents that measure, monitor, alert and suggest what to do every day."),
]
svc_rows_en = "".join(f'<li class="reveal"><a href="{u}"><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p><span class="go" aria-hidden="true">→</span></a></li>'
                      for i, (u, t, d) in enumerate(SERVICES_EN))
marquee_en = "".join(f"<span>{t}</span>" for t in ["Branding", "Visual identity", "Graphic design", "Packaging", "Social media", "SEO", "Google Ads", "Meta Ads", "Email marketing", "Market research", "AI", "Automation"])

# ---------- Home
add("/en/", "Trazzo · Branding, marketing and AI",
    "Trazzo is a brand design, digital marketing, market research and AI automation agency. Tailored projects with a clear plan.",
    f"""<section class="hero"><div class="wrap grid">
<div><p class="eyebrow">Design, marketing and AI agency</p>
<h1>Brands with intent for businesses ready to {hl('grow')}</h1>
<p class="lead">At Trazzo we create brands, graphic design and marketing strategies with a reason behind them. First we understand your market; then we turn it into an image and a plan that work.</p>
<div class="actions"><a class="btn coral" href="/en/contact/">Tell us about your project</a><a class="btn ghost" href="#services">Our services</a></div>
<p class="note">For businesses starting out, growing or ready for a fresh look.</p></div>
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
<div class="pillar reveal">{ICONS['plan']}<h3>A clear plan</h3><p>You know what you will get, in which phases and by when.</p></div>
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
add("/en/branding/", "Brand identity design for businesses | Trazzo",
    "Logo design, visual identity and brand guidelines for businesses. We research your market and competitors before designing.",
    page_hero("Brand design", "Brand identity design for businesses",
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
add("/en/graphic-design/", "Graphic design for businesses | Trazzo",
    "Graphic design for businesses: stationery, packaging, presentations, catalogues and social media templates, consistent with your brand.",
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
    ("What's the difference between SEO and SEM?", "SEO works to get your website into Google's free results: it takes a few months, but the results last. SEM is paid search advertising, such as Google Ads: it gives you visibility sooner, but only while you pay. Most businesses combine both."),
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
 ("SEM and Google Ads", "Search, Display, YouTube and Shopping campaigns. Keywords, ads, bidding and ongoing optimisation to make better use of your budget."),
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
add("/en/digital-marketing/", "Digital marketing for businesses: SEO, SEM and ads | Trazzo",
    "Digital marketing for businesses: strategy, SEO, SEM and Google Ads, paid social, social media management, email marketing and analytics.",
    page_hero("Digital marketing", "Digital marketing for businesses, with a plan and with data",
              "Posting without a strategy is exhausting and doesn't sell. We help you decide who to talk to, on which channels and with which messages, invest wisely in advertising and measure whether it works.",
              ["Strategy", "SEO", "SEM and Google Ads", "Meta Ads", "LinkedIn and TikTok Ads", "Social media", "Email marketing", "Analytics"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Services</p><h2>All of digital marketing, in one team</h2></div>
<p class="lead">Hire a single channel or a complete plan. We always start from a strategy and measurable goals.</p></div>
<div class="cards">{mk_cards_en}</div></div></section>
<section class="dark"><div class="wrap two">
<div class="reveal"><p class="eyebrow">Organic and paid</p><h2>Visibility today, growth in the long run</h2>
<p class="lead">Paid advertising (search and social) gives you visibility in the short term. SEO, content and social media build visibility that lasts without paying per click. We combine both to fit your goal and budget.</p></div>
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
add("/en/market-research/", "Bespoke market research for businesses | Trazzo",
    "Market research for businesses: competitors, pricing, demand, location and mystery shopping. Bespoke reports with every figure sourced.",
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
<div class="sec-head"><div><p class="eyebrow">Methodology</p><h2>A method for each study, a bespoke report</h2></div>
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

# ---------- AI and automation
IA_GROUPS_EN = [
 ("Marketing and social media", [
  ("Daily social media agent", "Every morning it measures your Instagram, TikTok, LinkedIn or Facebook metrics, alerts you if something rises or drops, explains which posts worked and suggests new content ideas."),
  ("Paid campaign watchdog", "Checks Google Ads and Meta Ads daily and alerts you to ads spending without converting, rising cost per customer or budgets running out, with a recommended action for each."),
  ("Automatic weekly report", "Brings your website, social, ads and email data into one summary, with what matters explained in a two-minute read."),
  ("Content in your brand voice", "Draft posts, newsletters and SEO articles trained on your brand guidelines, ready to review and schedule."),
  ("Competitor monitoring", "Alerts you when a competitor changes prices, launches a product, runs a campaign or gets negative reviews."),
  ("Brand listening", "Spots mentions of your brand and industry across social media and the press, and sums up sentiment and trending topics."),
 ]),
 ("Customers and sales", [
  ("Review replies", "Reads new Google reviews and drafts replies in your tone; you just approve. Negative reviews reach you as alerts."),
  ("Assistant for your website or WhatsApp", "Answers common questions around the clock, collects contact details and passes important conversations to your team."),
  ("Email and lead sorting", "Spots which messages are potential customers, scores them, saves them to your CRM and drafts the first reply."),
  ("Proposals and quotes in minutes", "Generates proposals from your templates and the client's details, in your company's format and pricing."),
  ("Sales follow-up", "Reminds you who to contact, drafts follow-up emails and flags opportunities that are going cold."),
 ]),
 ("Management and operations", [
  ("Invoices, receipts and documents", "Reads invoices, delivery notes or forms, extracts the data and sends it to your spreadsheet or management software."),
  ("Meeting notes", "Transcribes the meeting, summarises decisions and sends each person their tasks and deadlines."),
  ("Assistant for your documents", "A smart search that answers your team using your manuals, procedures and internal files."),
  ("Management reports", "A dashboard that updates itself with sales, costs and targets, and explains in plain language what has changed."),
  ("Internal support", "Answers your team's everyday questions about processes, holidays or tools."),
 ]),
 ("Data and market", [
  ("Living market study", "Updates public population, demand and competitor data for your areas every month and alerts you to changes."),
  ("Price tracking", "Collects your competitors' published prices and shows how they move compared with yours."),
  ("Review and survey analysis", "Analyses hundreds of reviews or survey answers and tells you what customers value, what bothers them and what they ask for."),
 ]),
]
f_items = [
    ("Do I need to know about artificial intelligence?", "No. We design, set up and maintain the automation. You receive the alerts, reports or drafts in the channel you already use: email, WhatsApp, Slack or a spreadsheet."),
    ("Which tools do you use?", "Whichever fits best: AI models such as ChatGPT, Claude or Gemini, automation platforms such as Make, n8n or Zapier, and official integrations with Google, Meta and the other tools you already use."),
    ("What about my data?", "We design every automation to comply with the GDPR: we only use the data needed, with services that offer privacy guarantees, and we explain in writing which data is used and where it is stored."),
    ("Can any process be automated?", "Almost any repetitive task that follows rules or relies on data and text. In the review we tell you what's worth automating, what isn't and how much time you can save."),
    ("Are there running costs?", "Some tools have a monthly fee or a usage cost, which you pay directly to the provider. The proposal lists those costs before we start."),
    ("Does the AI make decisions for me?", "Not unless you want it to. Usually the AI prepares, alerts and suggests, and someone on your team approves what matters."),
]
fh, fs = faq(f_items)
add("/en/ai-automation/", "AI automation for businesses: custom AI agents | Trazzo",
    "AI process automation for businesses: agents that measure your social media, watch your campaigns, reply to customers and prepare reports.",
    page_hero("AI and automation", "AI automation, tailored to your business",
              "We design artificial intelligence agents that work for you every day: they measure, monitor, alert, write and suggest what to do next. Any kind of process, customised to the way you work.",
              ["AI agents", "Automatic alerts", "Self-updating reports", "Social and campaigns", "Sales and customers", "Operations"])
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">What we can automate</p><h2>What an AI agent can do for you</h2></div>
<p class="lead">Every automation is designed for your business. These are some of the processes that save the most time.</p></div>
{ia_groups_html(IA_GROUPS_EN, "Automations")}
</div></section>
<section class="cream"><div class="wrap two"><div><h2>See it with an example</h2></div>
<div class="reveal"><p class="lead">We have prepared a demonstration with four fictional businesses: what comes in, what the AI gets ready and what a person decides.</p><p><a class="btn" href="/en/ai-automation/examples/">See the examples</a></p></div></div></section>
<section class="dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Why Trazzo</p><h2>We know AI and we know marketing</h2></div>
<p class="lead">An automation is only useful if it understands your business. We combine technical AI know-how with hands-on experience in branding, marketing and data analysis.</p></div>
<div class="pillars">
<div class="pillar reveal">{IA_ICON}<h3>Tailor-made</h3><p>No generic templates: every agent is built around your data, your tools and the way you work.</p></div>
<div class="pillar reveal">{ICONS['analisis']}<h3>Built for decisions</h3><p>It doesn't just collect data: it tells you what happened, why it matters and what we recommend.</p></div>
<div class="pillar reveal">{ICONS['plan']}<h3>You stay in control</h3><p>The AI prepares and alerts; your team approves the important decisions.</p></div>
<div class="pillar reveal">{ICONS['persona']}<h3>Protected data</h3><p>We comply with the GDPR and explain in writing which data is used and where.</p></div>
</div></div></section>
<section class="cream"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">How we work</p><h2>From idea to a working agent</h2></div>
<p class="lead">We start with one process, check that it saves time and then expand.</p></div>
{steps_html([("Review", "We look at your repetitive tasks and pick the ones that can save you the most time."), ("Proposal", "What the agent will do, which tools, how much it costs and which data it uses."), ("Prototype", "We build it and test it with your real data."), ("Launch", "We connect it to your tools and train your team."), ("Follow-up", "We review and improve it as you use it.")], key=1)}
</div></section>
<section><div class="wrap two">
{IA_SIDE_EN}
<div class="reveal">{fh}</div>
</div></section>
""", schema=[fs, service_schema("AI automation", "Custom AI agents and process automation for businesses.", "/en/ai-automation/")],
    crumbs=[("Home", "/en/"), ("AI and automation", "/en/ai-automation/")])

# ---------- Academy
COURSES = [
 ("Market research in an afternoon with AI", "How to find population, demand and competitor data and turn it into clear conclusions with the help of AI."),
 ("A month of social media content with AI", "Plan the calendar, write copy in your brand voice and prepare your posts in a few hours."),
 ("Analyse your competitors with AI", "A step-by-step method to compare competitors' prices, messages, reviews and online presence."),
 ("Website copy and SEO with AI", "Research keywords and write service pages and articles that rank, without losing your voice."),
 ("Google Ads and Meta Ads campaigns with AI", "Create ads, audiences and variations, and learn to read results with AI as your co-pilot."),
 ("Your first AI agent", "Build, without coding, an agent that sends you your metrics every week and flags what matters."),
 ("Reply to reviews and messages with AI", "Templates and processes to answer customers quickly and well on Google, social media and email."),
 ("Your brand with AI: from brief to guidelines", "Use AI to prepare your brief, explore concepts and organise your brand identity."),
]
course_cards = "".join(f'<div class="card reveal"><span class="soon">Coming soon</span><h3>{t}</h3><p>{d}</p></div>' for t, d in COURSES)
add("/en/academy/", "Trazzo Academy: AI courses for marketing and business",
    "Short, practical courses on using artificial intelligence for marketing, social media, SEO and market research. Video, PDF guide and templates.",
    page_hero("Trazzo Academy", "Practical AI courses for businesses",
              "Learn to use artificial intelligence in your day-to-day work with short courses: one specific process per course, explained step by step, with ready-to-use templates.",
              ["Short videos", "PDF guide", "Templates", "Step by step", "At your own pace"], cta="Join the waiting list")
    + f"""<section><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Courses</p><h2>One process per course</h2></div>
<p class="lead">We're preparing the first courses. Join the waiting list and we'll let you know as soon as they're available.</p></div>
<div class="cards">{course_cards}</div></div></section>
<section class="dark"><div class="wrap">
<div class="sec-head"><div><p class="eyebrow">Format</p><h2>What each course includes</h2></div></div>
<div class="pillars">
<div class="pillar reveal">{IA_ICON}<h3>Short videos</h3><p>Brief lessons that get to the point, to watch whenever you like.</p></div>
<div class="pillar reveal">{ICONS['plan']}<h3>PDF guide</h3><p>The whole process in writing, to keep at hand while you apply it.</p></div>
<div class="pillar reveal">{ICONS['entrega']}<h3>Templates and prompts</h3><p>AI prompts, spreadsheets and templates ready to copy.</p></div>
<div class="pillar reveal">{ICONS['analisis']}<h3>Practical cases</h3><p>Examples for businesses, so you can put it to work the same day.</p></div>
</div></div></section>
<section class="cream"><div class="wrap two">
<div><p class="eyebrow">Waiting list</p><h2>Be the first to know</h2>
<p class="lead">Email us with the subject "Academy waiting list" and tell us which course interests you most. We'll let you know when it's published.</p>
<p><a class="btn coral" id="wait-btn" href="/en/contact/">Join by email</a></p></div>
<div><h2>Training for your team?</h2><p>We also run tailored AI training sessions for teams, based on your own tools and processes.</p>
<p><a class="btn ghost" href="/en/contact/">Ask for details</a></p></div>
</div></section>
<script>{{document.getElementById('wait-btn').href='mail'+'to:'+'{MAIL}'+'?subject=Trazzo%20Academy%20waiting%20list'}}</script>
""", crumbs=[("Home", "/en/"), ("Academy", "/en/academy/")], priority="0.6")

# ---------- The agency
add("/en/agency/", "The agency: who we are and how we work | Trazzo",
    "Trazzo is a branding, marketing and AI agency that brings design and market research together. See how we work.",
    page_hero("The agency", "Design and research, in one agency",
              "Trazzo was created to bring together two things that usually live apart: design and market research. We like brands to look good, but above all to work.",
              ["Brand design", "Graphic design", "Digital marketing", "Market research"], cta="Tell us about your project")
    + """<section><div class="wrap two">
<div class="reveal"><p class="eyebrow">Who we are</p><h2>A close-knit team with a clear method</h2></div>
<div class="reveal"><p class="lead">We work with businesses that are launching, growing or refreshing their image. We listen, research your market, suggest a plan and get to work.</p>
<p>Every project has a creative lead who is your point of contact from start to finish and, depending on what you need, coordinates specialists in SEO, web development or production.</p></div>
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
    "Tell us about your branding, design, marketing, market research or AI project and we will reply within two working days.",
    f"""<section class="page-hero"><div class="wrap two">
<div><p class="eyebrow">Contact</p><h1>Tell us about your project</h1>
<p class="lead">Write to us and we'll reply within two working days. If you include these points, our first reply will already be useful:</p>
<ul class="list"><li>What your business does and who it sells to.</li><li>What you need: branding, design, marketing, market research or automating a process with AI.</li><li>When you need it by.</li><li>Whether you already have a brand, website or data.</li></ul></div>
<div class="card" style="color:#111"><h2 style="font-size:clamp(28px,3vw,40px)">Write to us</h2>
<p class="mail" id="mail" style="font-size:20px">{MAIL}</p>
<p><a class="btn coral" id="mail-btn" href="#mail">Send an email</a></p></div>
</div></section>
<script>{{const m=document.getElementById('mail').textContent.trim();document.getElementById('mail-btn').href='mail'+'to:'+m+'?subject=Project%20for%20Trazzo'}}</script>
""", crumbs=[("Home", "/en/"), ("Contact", "/en/contact/")], priority="0.6")

# ---------- Legal notice
add("/en/legal-notice/", "Legal notice and privacy | Trazzo",
    "Legal notice and privacy policy for the Trazzo website.",
    f"""<section><div class="wrap"><div class="article">
<h1>Legal notice and privacy</h1>
<p><b>Owner:</b> Eva Moreno Castillo, trading as Trazzo. <b>Tax ID (NIF):</b> 47581108L. <b>Email:</b> {MAIL}.</p>
<h2>Use of this website</h2><p>This website provides information about Trazzo's services. Its text, images and designs belong to Trazzo and may not be reproduced without permission.</p>
<h2>Personal data</h2><p>If you email us, we use your details only to reply and, if we end up working together, to manage the project. We don't share them with third parties or use them to send you advertising. You can ask us to delete them by writing to the contact email.{WA_LEGAL["en"]}</p>
<h2>Cookies</h2><p>This website does not use its own tracking or advertising cookies. Fonts are loaded from Google Fonts.</p>
<p>The Spanish version of this notice is the legally binding one.</p>
</div></div></section>
""", crumbs=[("Home", "/en/"), ("Legal notice", "/en/legal-notice/")], priority="0.2")

# ---------- Blog
POSTS_EN = [
 dict(slug="ai-for-property-managers", title="AI for property managers: what you can automate",
  desc="Which property management tasks artificial intelligence can prepare, which ones a person should decide and how to start without changing your software.",
  intro="An email about damp, a WhatsApp message about a bill and a call about the lift, all in one morning. Artificial intelligence can't run a residential building, but it can organise what comes in and prepare part of the work.",
  body="""<h2>Volume is only part of the problem</h2>
<p>In a <a href="https://xpertix.com/datos-administradores-fincas-la-zorrera-2026/" rel="nofollow noopener" target="_blank">survey of 54 Spanish property management offices</a> (in Spanish), taken at an industry event in September 2026, the median was 100 incoming messages a day, and 43 offices received them through four or more channels. It was published by a consultant and doesn't represent the whole sector, but it describes the situation well: before solving anything, someone has to work out which building it concerns, whether it's urgent and who should handle it.</p>
<h2>What AI can prepare</h2>
<h3>1. Sorting email</h3><p>An assistant can read each message, suggest the building, topic and urgency, and flag anything it doesn't understand for a person to review.</p>
<h3>2. Drafting replies</h3><p>Acknowledgements, requests for missing details or answers to common questions. The draft is ready and someone in the office approves it before it goes out.</p>
<h3>3. Preparing maintenance requests</h3><p>From a resident's message, it can fill in a form with the address, description, photos received and any questions still to ask.</p>
<h3>4. First drafts of minutes and notices</h3><p>With your notes and template, it can produce a first version. Decisions, votes and names always need checking.</p>
<h3>5. Summarising what's pending</h3><p>An <a href="/en/ai-automation/automated-reports/">automated report</a> every Monday with open issues helps make sure none are forgotten.</p>
<h2>What a person should still decide</h2>
<ul><li><b>Emergencies:</b> a leak, a stuck lift or a risk to someone needs a direct channel, not an automated inbox.</li>
<li><b>Disputes between neighbours</b> and complaints.</li>
<li><b>Legal and financial matters:</b> interpreting building rules, chasing a debt or authorising spending.</li>
<li><b>Final sending,</b> at least until you've seen over time that the suggestions are reliable.</li></ul>
<h2>Residents' data</h2>
<p>Messages contain names, addresses, phone numbers and sometimes sensitive information. Before using a tool, find out what data it receives, where it's stored, for how long and whether it's used to train models. Check with your data protection adviser which agreements you need with each provider. For the first tests, made-up messages are enough.</p>
<h2>How to start without changing your software</h2>
<ol><li><b>Write down who handles each type of issue.</b> If it isn't clear to your team, it won't be clear to AI either.</li>
<li><b>Choose one task and one inbox.</b> Sorting email is often a good start.</li>
<li><b>Test it with 20 fictional messages</b> that resemble a normal week.</li>
<li><b>Measure two things:</b> how many suggestions were right and how long it took to review them.</li>
<li><b>Expand only if it pays off.</b> If reviewing takes as long as doing it by hand, adjust it or stop.</li></ol>
<p>First, check what your management software already includes. If it handles that task well, you don't need to pay for another tool.</p>
<h2>Frequently asked questions</h2>
<h3>Can AI reply to residents on its own?</h3><p>Technically yes, but it isn't the best way to start. It's safer for it to prepare drafts and for a person to approve them.</p>
<h3>Do you need to be a large office?</h3><p>No. What matters is having a task that comes up often and clear rules for handling it.</p>
<p>Want to see how it could work in your office? <a href="/en/ai-automation/">See how we approach AI automation</a> or <a href="/en/contact/">tell us which task takes up most of your time</a>.</p>"""),
 dict(slug="qualify-renovation-enquiries-with-ai", title="How to qualify renovation enquiries with AI",
  desc="What to ask before a site visit, how to organise renovation enquiries and what AI can prepare for you. Includes a template for your contact form.",
  intro="\"Hi, I'd like a quote for a renovation.\" That message doesn't tell you whether it's a bathroom or a whole flat, whether it's urgent or whether it suits what you do. A good filter gets you that information before the first call.",
  body="""<h2>Filtering isn't about putting up barriers</h2>
<p>The goal isn't to help fewer people, but to start each conversation with what you need to be useful. It helps the customer too: they organise their ideas and find out sooner whether you're the right company.</p>
<h2>The questions that save a visit</h2>
<ul><li><b>Where the property is.</b> Town or area; the exact address can wait.</li>
<li><b>What they want to renovate.</b> Bathroom, kitchen, whole home, commercial space or something else.</li>
<li><b>How big it is,</b> even roughly.</li>
<li><b>What condition it's in.</b> Three or four photos help a lot here.</li>
<li><b>When they need it</b> and whether the property will be occupied during the work.</li>
<li><b>What budget they have in mind.</b> Ranges work best, with an "I don't know yet" option.</li></ul>
<h2>A template for your form</h2>
<div class="tpl"><p><b>What would you like to renovate?</b> Bathroom / kitchen / whole home / commercial space / other.<br><b>Where is it?</b> Town or area.<br><b>Approximate size:</b> square metres.<br><b>When would you like to start?</b> As soon as possible / within 3 months / within 6 months / no date.<br><b>Planned budget:</b> ranges, or "I don't know yet".<br><b>Do you have a design or plans?</b> Yes / no.<br><b>Photos:</b> up to five.<br><b>Tell us what you'd like to change:</b> free text.<br><b>Name and contact details.</b></p></div>
<p>Make only the essential questions compulsory. A form that's too long can also cost you good enquiries.</p>
<h2>What AI can do with the answers</h2>
<h3>1. Summarise the enquiry</h3><p>It turns the text, details and list of photos into a summary you can read in a minute.</p>
<h3>2. Spot what's missing</h3><p>If there's no size or date, it prepares the question so you don't have to write it.</p>
<h3>3. Compare it with your criteria</h3><p>You decide which areas, types of work and timings you accept. AI points out what fits and what needs a closer look.</p>
<h3>4. Prepare the reply</h3><p>It drafts a different message to suggest a call, ask for information or politely explain that it isn't work you do.</p>
<h2>What it shouldn't do</h2>
<ul><li><b>Give a fixed price.</b> A photo doesn't show the state of the wiring and plumbing, or everything that may appear when a wall is opened.</li>
<li><b>Turn customers away without anyone checking.</b> A poorly explained enquiry can be a good project.</li>
<li><b>Replace the visit.</b> The filter helps you decide which visits are worthwhile and arrive prepared.</li></ul>
<h2>Start without technology</h2>
<p>Go through your last 20 enquiries and note what you had to ask afterwards in each one. Whatever comes up most belongs in the form. Once that works, it makes sense to automate summaries and replies. If you only get a few enquiries a month, the form may be enough.</p>
<p>Remember to explain how you'll use the data and photos, and ask only for what you need.</p>
<h2>Frequently asked questions</h2>
<h3>Does it work with WhatsApp too?</h3><p>Yes. The simplest option is to reply with a link to the form. You can also ask the questions in the chat, although that takes more setting up.</p>
<h3>Does asking about budget put customers off?</h3><p>It can feel awkward if it seems like a test. Explain that it helps you suggest realistic options, and let people answer "I don't know yet".</p>
<p>If you'd like a filter tailored to your projects, <a href="/en/ai-automation/">see how we approach AI automation</a> or <a href="/en/contact/">tell us how you receive enquiries today</a>.</p>"""),
 dict(slug="automate-social-media-with-ai", title="How to automate your business's social media with AI",
  desc="Which parts of social media you can automate with artificial intelligence, which tools to use and what you should still do by hand.",
  intro="Running a business's social media takes hours every week: coming up with ideas, writing, designing, publishing, replying and reviewing data. Artificial intelligence can handle a good part of that work, as long as you know what to automate and what not to.",
  body="""<h2>What you can automate</h2>
<h3>1. Content ideas</h3><p>AI can analyse which posts performed best, what topics your customers care about and what competitors publish, and suggest a list of ideas every week. You choose which ones get made.</p>
<h3>2. First drafts</h3><p>With a good brand voice guide, tools like ChatGPT, Claude or Gemini write draft posts, reel scripts and ad variations. The key is to give them examples of how your brand speaks.</p>
<h3>3. Adapting to each network</h3><p>One piece of content can automatically become an Instagram carousel, a longer LinkedIn post and a short TikTok script.</p>
<h3>4. Scheduling</h3><p>Scheduling tools from Meta and LinkedIn, or platforms like Metricool or Buffer, publish at the right time without you having to be there.</p>
<h3>5. Frequent replies</h3><p>Repeated messages, such as opening hours, indicative prices or how to book, can be answered with AI-suggested replies that a person reviews.</p>
<h3>6. Measurement</h3><p>This saves the most time. An <a href="/en/ai-automation/social-media-ai-agent/">AI agent</a> can collect your metrics every day, alert you to changes and write a summary of what worked and what to change.</p>
<h2>What you shouldn't automate</h2>
<ul><li><b>Strategy:</b> what you want to achieve and who you're talking to is your call.</li>
<li><b>Final review:</b> nothing should be published without a person reading it.</li>
<li><b>Sensitive conversations:</b> complaints, crises or personal messages need a human.</li>
<li><b>Your voice:</b> AI helps you write, but content that connects usually includes your business's real experiences and opinions.</li></ul>
<h2>A simple workflow to start</h2>
<ol><li>Write a one-page brand voice guide with examples of posts you like.</li>
<li>Every Monday, ask AI for ten ideas based on that guide and your best posts of the month.</li>
<li>Pick three, generate drafts and edit them.</li>
<li>Design with your brand templates and schedule the posts.</li>
<li>Every Friday, review an automatic results summary and adjust.</li></ol>
<h2>Common tools</h2>
<ul><li><b>AI assistants:</b> ChatGPT, Claude or Gemini, for ideas and copy.</li>
<li><b>Design:</b> Canva, with its AI features and your brand templates.</li>
<li><b>Scheduling and metrics:</b> Meta Business Suite, Metricool or Buffer.</li>
<li><b>Automation:</b> Make, Zapier or n8n, to connect everything and build <a href="/en/ai-automation/automated-reports/">automated reports</a>.</li></ul>
<h2>Be careful with data</h2>
<p>If you connect AI tools to your accounts or customer data, check what information you share, use official access rather than passwords, and make sure you comply with the GDPR.</p>
<p>If you'd rather we set it up for you, see our <a href="/en/ai-automation/">AI and automation</a> or <a href="/en/digital-marketing/social-media-management/">social media management</a> pages, or <a href="/en/contact/">write to us</a>.</p>"""),
 dict(slug="seo-or-google-ads", title="SEO or Google Ads: which is right for your business?",
  desc="SEO vs Google Ads: cost, timing and results. When each makes sense and how to combine them to win customers from Google.",
  intro="There are two ways to show up on Google: SEO, which ranks your website in the free results, and Google Ads, which shows you in the ads. They don't compete: they solve different needs. Here's how to choose.",
  body="""<h2>The difference in one sentence</h2>
<p>With <b>Google Ads</b> you pay for every click and can appear quickly; when you stop paying, you disappear. With <b>SEO</b> you invest in improving your website and content; it takes longer to work, but traffic doesn't stop when you stop investing.</p>
<h2>Quick comparison</h2>
<ul><li><b>Speed:</b> Google Ads can bring traffic quickly. SEO usually needs 3 to 6 months to start moving.</li>
<li><b>Cost:</b> with Google Ads you pay for each click, plus management. With SEO you pay for the work, not the visits.</li>
<li><b>Lifespan:</b> ads stop when the budget runs out. A page that ranks well can bring visitors for years.</li>
<li><b>Control:</b> in Google Ads you choose keywords, copy and budget instantly. In SEO, Google decides your position.</li>
<li><b>Trust:</b> many people trust non-ad results more.</li></ul>
<h2>When Google Ads makes sense</h2>
<ul><li>You need customers now, for example when opening a business or launching a service.</li>
<li>You have a time-limited offer or campaign.</li>
<li>You want to quickly test which searches and messages bring customers.</li>
<li>Your sector is so competitive that ranking organically would take a long time.</li></ul>
<p>Learn more on our <a href="/en/digital-marketing/google-ads/">Google Ads management</a> page.</p>
<h2>When SEO makes sense</h2>
<ul><li>You want to depend less on advertising in the medium term.</li>
<li>Your customers research before buying and you can answer their questions with content.</li>
<li>Your business has a long-term view and can wait a few months.</li></ul>
<p>Learn more on our <a href="/en/digital-marketing/seo-for-small-businesses/">SEO for businesses</a> page.</p>
<h2>The best option is usually to combine them</h2>
<p>For most businesses, the sensible strategy is to start with <b>Google Ads</b> to gain visibility early while working on <b>SEO</b> at the same time. Ads also show you which searches convert best, and those are the ones worth ranking for organically. Over time, as SEO kicks in, you can reduce ad spend.</p>
<h2>Before investing in either</h2>
<ul><li><b>Measure:</b> set up Google Analytics 4 and Search Console to know where your customers come from.</li>
<li><b>Review your website:</b> if the page doesn't convince, neither SEO nor ads will work.</li>
<li><b>Define your goal:</b> calls, forms or sales. Without a clear goal you can't tell whether it's working.</li></ul>
<p>If you're not sure where to start, <a href="/en/contact/">tell us about your business</a> and we'll suggest a <a href="/en/digital-marketing/">digital marketing</a> plan tailored to you.</p>"""),
 dict(slug="how-much-does-brand-design-cost", title="How much does brand design cost for your business?",
  desc="Indicative prices for a logo and a full brand identity, what each option includes and what makes the budget go up or down.",
  intro="It's one of the first questions any business asks when refreshing its image. The short answer is “it depends”, but there are indicative ranges and clear factors that explain why two quotes can be so different.",
  body="""<h2>Indicative price ranges</h2>
<p>According to price comparison sites for professional services in Spain, these are the usual ranges. They are indicative market figures, not our rates:</p>
<ul><li><b>Logo only:</b> roughly €300 to €1,200. The lower end tends to be "low-cost" services with few proposals and no applications.</li>
<li><b>Full identity with a junior freelancer:</b> roughly €800 to €1,500.</li>
<li><b>Full identity with a senior freelancer:</b> roughly €2,000 to €5,000.</li>
<li><b>Full identity with an agency:</b> roughly €3,000 to €15,000, depending on scope.</li></ul>
<p>Prices vary by country and market, so use these figures as a reference rather than a rule.</p>
<h2>What each option includes</h2>
<p>A logo is just one piece. A <b>full brand identity</b> usually includes the logo and its versions, colour palette, typography, basic stationery, digital applications and <a href="/en/branding/brand-guidelines/">brand guidelines</a>. When comparing quotes, check what's included: the cheapest sometimes leaves out the guidelines and applications.</p>
<h2>What makes the price go up or down</h2>
<h3>Upfront research</h3><p>Studying your market, competitors and customers takes time, but it's what makes your brand stand out instead of looking like everyone else's.</p>
<h3>Number of applications</h3><p>Designing a logo and a business card is not the same as preparing stationery, social templates, presentations, signage and packaging.</p>
<h3>Proposals and revisions</h3><p>The more initial proposals and revision rounds a project includes, the more hours it takes.</p>
<h3>New brand or redesign</h3><p>A <a href="/en/branding/rebranding/">rebrand</a> requires reviewing what exists and planning the transition; a new brand starts from scratch.</p>
<h3>Rights and files</h3><p>Check that you receive files in every format and that the transfer of rights to the final logo is included.</p>
<h2>How to get comparable quotes</h2>
<ul><li>Send the same <a href="/en/blog/how-to-write-a-brand-brief/">brief</a> to every agency or freelancer.</li>
<li>Ask them to detail deliverables, number of proposals, revisions and timing.</li>
<li>Ask whether the price includes brand guidelines and transfer of rights.</li>
<li>Ask to see how they work, not just the final result.</li></ul>
<h2>A brand is an investment</h2>
<p>A good identity stays with you for years and shows up in everything your business does. Rather than looking for the lowest price, compare what you get and whether the project starts by understanding your market.</p>
<p>If you'd like a tailored proposal, <a href="/en/branding/">see how we approach brand design</a> or <a href="/en/contact/">write to us</a>.</p>"""),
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
<p>A business that is just starting out can begin with basic guidelines: logo, colours, typography and a few applications. A company with several teams or locations needs complete guidelines with every application and template.</p>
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
add("/en/blog/", "Branding, design, marketing and AI blog | Trazzo",
    "Practical guides on brand design, digital marketing, market research and artificial intelligence for businesses.",
    page_hero("Blog", "Practical guides to branding and marketing",
              "Articles to help you make better decisions about your brand, your communication and your market.",
              ["Branding", "Design", "Marketing", "Market research"], cta="Tell us about your project")
    + f"""<section><div class="wrap"><div class="cards">{cards_en}</div></div></section>""",
    crumbs=[("Home", "/en/"), ("Blog", "/en/blog/")], priority="0.6")

LANG = "es"


# =====================================================================
# PÁGINAS DE SERVICIO CONCRETAS (definidas en src/subpaginas.py)
# =====================================================================
def sub_body(sp, lang):
    c = sp[lang]
    parent_es = sp["parent"]; pname_es, parent_en, pname_en = PARENT_NAMES[parent_es]
    parent, pname = (parent_es, pname_es) if lang == "es" else (parent_en, pname_en)
    me = sp["path"] if lang == "es" else sp["alt"]
    inc = "".join(f"<li>{x}</li>" for x in c["inc"])
    why = "".join(f"<li>{x}</li>" for x in c["why"])
    fh, fs = faq(c["faq"])
    sib = [x for x in SUBS if x["parent"] == parent_es and x is not sp][:3]
    sib_cards = "".join(f'<div class="card reveal"><h3>{x[lang]["eyebrow"]}</h3><p>{x[lang]["desc"]}</p><a class="more" href="{x["path"] if lang == "es" else x["alt"]}">{"Ver servicio" if lang == "es" else "View service"}</a></div>' for x in sib)
    t = ("Otros servicios de " + pname.lower(), "Volver a " + pname.lower(), "Preguntas frecuentes") if lang == "es" else ("Other " + pname.lower() + " services", "Back to " + pname.lower(), "Frequently asked questions")
    body = page_hero(c["eyebrow"], c["h1"], c["lead"], c["chips"]) + f"""<section><div class="wrap two">
<div class="reveal"><h2>{c['inc_t']}</h2><ul class="list">{inc}</ul></div>
<div class="reveal"><h2>{c['why_t']}</h2><ul class="list">{why}</ul></div>
</div></section>
{proceso()}
{faq_section(t[2], fh)}
<section class="cream"><div class="wrap">
<div class="sec-head"><div><h2>{t[0]}</h2></div><p><a class="btn ghost" href="{parent}">{t[1]}</a></p></div>
<div class="cards">{sib_cards}</div></div></section>"""
    home = ("Inicio", "/") if lang == "es" else ("Home", "/en/")
    return me, body, [fs, service_schema(c["eyebrow"], c["desc"], me)], [home, (pname, parent), (c["eyebrow"], me)]

for _lang in ("es", "en"):
    LANG = _lang
    for sp in SUBS:
        me, body, schema, crumbs = sub_body(sp, _lang)
        add(me, sp[_lang]["title"], sp[_lang]["desc"], body, schema=schema, crumbs=crumbs, priority="0.7")
LANG = "es"

# ---------- Ejemplos de IA (textos en src/ejemplos_es.html y src/ejemplos_en.html)
add("/ia-y-automatizacion/ejemplos/", "Ejemplos de agentes de IA para empresas | Trazzo",
    "Cuatro ejemplos con empresas ficticias: ordenar mensajes, preparar consultas, responder a tiempo y entender los datos con ayuda de la IA.",
    _leer("ejemplos_es.html"), crumbs=[("Inicio", "/"), ("IA y automatización", "/ia-y-automatizacion/"), ("Ejemplos de IA", "/ia-y-automatizacion/ejemplos/")], lastmod="2026-12-27", priority="0.7")
add("/en/ai-automation/examples/", "Examples of AI agents for businesses | Trazzo",
    "Four examples with fictional businesses: sorting messages, preparing enquiries, replying in time and making sense of data with the help of AI.",
    _leer("ejemplos_en.html"), crumbs=[("Home", "/en/"), ("AI and automation", "/en/ai-automation/"), ("AI examples", "/en/ai-automation/examples/")], lastmod="2026-12-27", priority="0.6")

# ---------- Enlaces entre servicios y artículos (servicio: artículos relacionados, en español; el inglés sale de ALTS)
_IA, _B = "/ia-y-automatizacion/", "/blog/"
RELACION = {
 _IA: ["ia-para-administradores-de-fincas", "filtrar-consultas-empresa-de-reformas", "automatizar-redes-sociales-con-ia"],
 _IA + "ejemplos/": ["ia-para-administradores-de-fincas", "filtrar-consultas-empresa-de-reformas"],
 _IA + "informes-automaticos/": ["ia-para-administradores-de-fincas"],
 _IA + "agente-ia-redes-sociales/": ["automatizar-redes-sociales-con-ia"],
 "/marketing-digital/": ["seo-o-google-ads", "automatizar-redes-sociales-con-ia"],
 "/marketing-digital/google-ads/": ["seo-o-google-ads"],
 "/marketing-digital/seo-para-pymes/": ["seo-o-google-ads"],
 "/branding/": ["como-preparar-un-brief-de-marca", "que-incluye-un-manual-de-marca", "cuanto-cuesta-disenar-una-marca"],
 "/branding/diseno-de-logotipo/": ["cuanto-cuesta-disenar-una-marca", "como-preparar-un-brief-de-marca"],
 "/branding/manual-de-marca/": ["que-incluye-un-manual-de-marca"],
 "/estudios-de-mercado/": ["estudio-de-mercado-para-abrir-un-negocio"],
}
def related_section(path):
    lang = lang_of(path)
    es_path = path if lang == "es" else ALTS.get(path)
    if es_path in RELACION:
        destinos = [_B + s + "/" for s in RELACION[es_path]]
        titulo, boton = ("Para saber más", "Leer") if lang == "es" else ("Learn more", "Read")
    elif es_path and es_path.startswith(_B) and es_path != _B:
        slug = es_path[len(_B):-1]
        destinos = [k for k, v in RELACION.items() if slug in v][:3]
        titulo, boton = ("Cómo podemos ayudarte", "Ver más") if lang == "es" else ("How we can help", "See more")
    else:
        return ""
    if not destinos: return ""
    if lang == "en": destinos = [ALTS[d] for d in destinos]
    por_ruta = {p["path"]: p for p in PAGES}
    cards = "".join(f'<div class="card reveal"><h3>{por_ruta[d]["crumbs"][-1][0]}</h3><p>{por_ruta[d]["desc"]}</p><a class="more" href="{d}">{boton}</a></div>' for d in destinos)
    return f'<section class="cream"><div class="wrap"><div class="sec-head"><h2>{titulo}</h2></div><div class="cards">{cards}</div></div></section>'

def subs_section(path):
    lang = lang_of(path)
    parent_es = path if lang == "es" else next((k for k, v in PARENT_NAMES.items() if v[1] == path), None)
    kids = [x for x in SUBS if x["parent"] == parent_es]
    if not kids: return ""
    cards = "".join(f'<div class="card reveal"><h3>{x[lang]["eyebrow"]}</h3><p>{x[lang]["desc"]}</p><a class="more" href="{x["path"] if lang == "es" else x["alt"]}">{"Ver servicio" if lang == "es" else "View service"}</a></div>' for x in kids)
    h = ("Servicios específicos", "Elige el servicio concreto que necesitas o combínalos en un plan.", "Elige lo que necesitas") if lang == "es" else ("Specific services", "Pick the specific service you need or combine them into a plan.", "Choose what you need")
    return f'<section class="cream"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">{h[0]}</p><h2>{h[2]}</h2></div><p class="lead">{h[1]}</p></div><div class="cards">{cards}</div></div></section>'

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
    body = p["body"]
    extra = subs_section(p["path"])
    if extra:
        k = body.index("</section>") + len("</section>")
        body = body[:k] + extra + body[k:]
    rel = related_section(p["path"])
    if rel:
        body += rel
        p["lastmod"] = "2026-12-27"
    write(p["path"], page(p["path"], p["title"], p["desc"], body, p["schema"], p["crumbs"], p["kind"]))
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
