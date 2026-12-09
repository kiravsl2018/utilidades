"""Genera las páginas de herramientas, la portada, el sitemap y el manifest.
Uso: python _build/build.py   (desde la raíz del repo)
"""
import json, pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from tools_productividad import TOOLS as T1
from tools_dinero import TOOLS as T2
from tools_vida import TOOLS as T3
from themes import THEMES, LEGACY_TILES

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://kiravsl2018.github.io/utilidades/"
BRAND = "Utilidades"
DATE = "2026-12-09"

SECTIONS = [
    ("dia-a-dia", "Productividad y día a día", "#2b59c3", "Organízate, céntrate y ahorra tiempo cada día."),
    ("dinero", "Dinero y finanzas", "#1d7a4f", "Controla lo que gastas, divide cuentas y calcula sin errores."),
    ("salud", "Salud y bienestar", "#c2417a", "Duerme mejor, crea hábitos y baja el estrés."),
    ("casa", "Casa y cocina", "#b8641c", "La compra, las recetas y las plantas, resueltas."),
    ("ocio", "Ocio y planes", "#7a3fc2", "Decide planes, sorteos y nombres en segundos."),
]
SEC = {s[0]: s for s in SECTIONS}

# Las 5 primeras webs tienen diseño propio y no se generan: solo se enlazan.
LEGACY = [
    dict(slug="horas-de-vida", sec="dinero", emoji="⏳", name="Horas de Vida", short="Cuántas horas de trabajo te cuesta lo que compras."),
    dict(slug="suscripcionometro", sec="dinero", emoji="💸", name="Suscripcionómetro", short="Lo que pagas al año en suscripciones."),
    dict(slug="planta-perfecta", sec="casa", emoji="🌿", name="Planta Perfecta", short="Test: la planta de interior ideal para tu casa."),
    dict(slug="ruleta-escapadas", sec="ocio", emoji="🧭", name="Ruleta de Escapadas", short="Una escapada por España con plan de 48 h."),
    dict(slug="nombres-con-huella", sec="ocio", emoji="🐾", name="Nombres con Huella", short="Nombres para perros y gatos con significado."),
]
ALL = T1 + T2 + T3 + LEGACY
ORDER = [s[0] for s in SECTIONS]
ALL.sort(key=lambda t: ORDER.index(t["sec"]))

e = html.escape


def tilestyle(t):
    bg, ink = THEMES[t["slug"]]["tile"] if t["slug"] in THEMES else LEGACY_TILES[t["slug"]]
    return f' style="background:{bg};color:{ink};border-color:{bg}"'


def tiles(items):
    return "".join(
        f'<a class="tile" href="../{t["slug"]}/"{tilestyle(t)}><span aria-hidden="true">{t["emoji"]}</span><div><b>{e(t["name"])}</b><small>{e(t["short"])}</small></div></a>'
        for t in items)


def page(t):
    sid, sname, color, _ = SEC[t["sec"]]
    url = BASE + t["slug"] + "/"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": t["name"], "url": url, "description": t["desc"],
         "applicationCategory": t.get("cat", "UtilitiesApplication"), "operatingSystem": "Web", "inLanguage": "es",
         "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": BRAND, "item": BASE},
            {"@type": "ListItem", "position": 2, "name": sname, "item": BASE + "#" + sid},
            {"@type": "ListItem", "position": 3, "name": t["name"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]}
    siblings = [x for x in ALL if x["sec"] == t["sec"] and x["slug"] != t["slug"]]
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    th = THEMES[t["slug"]]
    fonts = "&".join("family=" + f for f in th["fonts"])
    color = th["tile"][0]
    icon = f"data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>{t['emoji']}</text></svg>"
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="{color}">
<link rel="icon" href="{icon}">
<link rel="manifest" href="../manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<link rel="stylesheet" href="../assets/app.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
:root{{{th["v"]}}}
{th["css"]}
{t.get("css", "")}
.tile small{{color:inherit;opacity:.8}}
</style>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="../"><i>U</i>{BRAND}</a><a class="sec" href="../#{sid}">{e(sname)}</a></div></header>
<main class="wrap">
<nav class="crumbs" aria-label="Migas de pan"><a href="../">Inicio</a> › <a href="../#{sid}">{e(sname)}</a> › {e(t["name"])}</nav>
<h1>{t["h1"]}</h1>
<p class="lead">{t["lead"]}</p>
{t["body"]}
<div class="ad" role="complementary" aria-label="Publicidad">Espacio publicitario</div>
<section class="more"><h2>Más de {e(sname.lower())}</h2><div class="tiles">{tiles(siblings)}</div></section>
<section class="faq"><h2>Preguntas frecuentes</h2>{faq}</section>
</main>
<footer><div class="wrap"><span>© 2026 {BRAND} · Gratis, sin registro. Tus datos se quedan en tu dispositivo.</span><span><a href="../">Todas las herramientas</a> · Algunos enlaces pueden ser de afiliado</span></div></footer>
<script src="../assets/app.js"></script>
<script>
{t["js"]}
</script>
</body>
</html>
"""


def hub():
    secs = ""
    for sid, sname, color, sdesc in SECTIONS:
        items = [t for t in ALL if t["sec"] == sid]
        cards = "".join(
            f'<a class="tile" href="{t["slug"]}/"{tilestyle(t)} data-q="{e((t["name"] + " " + t["short"]).lower())}"><span aria-hidden="true">{t["emoji"]}</span><div><b>{e(t["name"])}</b><small>{e(t["short"])}</small></div></a>'
            for t in items)
        secs += f'<section class="hsec" id="{sid}" style="--acc:{color}"><div class="hh"><h2>{e(sname)}</h2><p class="muted">{e(sdesc)}</p></div><div class="tiles">{cards}</div></section>\n'
    nav = "".join(f'<a href="#{s[0]}" style="--acc:{s[2]}">{e(s[1])}</a>' for s in SECTIONS)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": BRAND, "url": BASE, "inLanguage": "es"},
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": BASE + t["slug"] + "/", "name": t["name"]} for i, t in enumerate(ALL)]}]}
    n = len(ALL)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{BRAND}: {n} herramientas online gratis para tu día a día</title>
<meta name="description" content="{n} herramientas gratis y sin registro: lista de tareas, control de gastos, dividir gastos, pomodoro, hábitos, lista de la compra, calculadoras y más. Funcionan en el móvil y sin conexión.">
<link rel="canonical" href="{BASE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{BRAND}: herramientas gratis para tu día a día">
<meta property="og:description" content="Tareas, gastos, hábitos, compra, calculadoras… todo gratis y sin registro.">
<meta property="og:url" content="{BASE}">
<meta property="og:locale" content="es_ES">
<meta name="theme-color" content="#16181d">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='24' fill='%2316181d'/><text x='50' y='70' font-size='60' text-anchor='middle' fill='white' font-family='Arial' font-weight='bold'>U</text></svg>">
<link rel="manifest" href="manifest.webmanifest">
<meta name="sw" content="sw.js">
<link rel="stylesheet" href="assets/app.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
.hero{{padding:46px 0 18px}}
.hero h1{{font-size:clamp(32px,6vw,56px);max-width:17ch}}
.search{{max-width:520px;margin:18px 0 10px;font-size:18px;padding:14px 16px;border-radius:14px}}
.jump{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}}
.jump a{{text-decoration:none;font-weight:600;font-size:14px;padding:7px 13px;border-radius:999px;color:var(--acc);background:color-mix(in srgb,var(--acc) 11%,#fff)}}
.hsec{{padding:26px 0;border-top:1px solid var(--line)}}
.hh{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:12px}}
.hh h2{{color:var(--acc)}}
.tile.hide{{display:none}}
.hsec .tile small{{color:inherit;opacity:.82}}
.hsec .tile{{transition:transform .15s}}.hsec .tile:hover{{transform:translateY(-3px)}}
.why{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:20px 0 40px}}
@media (max-width:720px){{.why{{grid-template-columns:minmax(0,1fr)}}}}
</style>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="./"><i>U</i>{BRAND}</a><span class="muted" style="font-size:14px">{n} herramientas gratis</span></div></header>
<main class="wrap">
<section class="hero">
<h1>Herramientas sencillas para tu día a día</h1>
<p class="lead">Tareas, gastos, hábitos, la compra, calculadoras y algún capricho. Gratis, sin registro y tus datos se quedan en tu móvil. Guárdala en la pantalla de inicio y úsala como una app.</p>
<input class="search" id="q" type="search" placeholder="¿Qué necesitas? Ej.: gastos, contraseña, dormir…" aria-label="Buscar herramienta">
<nav class="jump" aria-label="Secciones">{nav}</nav>
</section>
{secs}
<p class="empty" id="none" hidden>No hay ninguna herramienta con ese nombre. Prueba con otra palabra.</p>
<section class="why">
<div class="card"><h2>🔒 Privado</h2><p class="muted">Todo se calcula en tu navegador. No pedimos cuentas, correos ni contraseñas.</p></div>
<div class="card"><h2>📱 Como una app</h2><p class="muted">Añádela a tu pantalla de inicio y funciona incluso sin conexión.</p></div>
<div class="card"><h2>⚡ Al grano</h2><p class="muted">Sin pasos de más: abres, usas y listo. Lo que guardes sigue ahí mañana.</p></div>
</section>
</main>
<footer><div class="wrap"><span>© 2026 {BRAND}</span><span>Algunos enlaces pueden ser de afiliado</span></div></footer>
<script src="assets/app.js"></script>
<script>
const norm=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
$('q').addEventListener('input',()=>{{const v=norm($('q').value.trim());let any=0;
document.querySelectorAll('.hsec').forEach(s=>{{let c=0;s.querySelectorAll('.tile').forEach(t=>{{const ok=!v||norm(t.dataset.q).includes(v);t.classList.toggle('hide',!ok);c+=ok}});s.hidden=!c;any+=c}});
$('none').hidden=!!any}});
</script>
</body>
</html>
"""


def main():
    for t in T1 + T2 + T3:
        d = ROOT / t["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(t), encoding="utf-8", newline="\n")
    (ROOT / "index.html").write_text(hub(), encoding="utf-8", newline="\n")
    urls = [BASE] + [BASE + t["slug"] + "/" for t in ALL]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8", newline="\n")
    man = {"name": BRAND + " – herramientas para tu día a día", "short_name": BRAND, "start_url": "./", "scope": "./",
           "display": "standalone", "background_color": "#f7f7f5", "theme_color": "#16181d", "lang": "es",
           "icons": [{"src": "assets/icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"}]}
    (ROOT / "manifest.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(f"{len(T1 + T2 + T3)} páginas generadas, {len(ALL)} en total")


if __name__ == "__main__":
    main()
