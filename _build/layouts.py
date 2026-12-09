"""Estructura de página propia para cada herramienta (cabecera, disposición y pie distintos)."""
import html

e = html.escape

LAYOUT = {
    "mi-dia": "app", "lista-compra": "app",
    "pomodoro": "center", "respira": "center",
    "contador-palabras": "editorial", "calculadora-prestamo": "editorial",
    "generador-contrasenas": "sidebar", "gastos-del-mes": "sidebar",
    "calculadora-fechas": "band", "habitos": "band", "amigo-invisible": "band",
    "calculadora-porcentajes": "split", "calculadora-sueno": "split",
    "dividir-gastos": "poster", "ruleta-decisiones": "poster",
    "ajustar-recetas": "classic",
}

AD = '<div class="ad" role="complementary" aria-label="Publicidad">Espacio publicitario</div>'
NOTE = "Gratis, sin registro. Tus datos se quedan en tu dispositivo."


def render(t, sid, sname, siblings, faq, tiles):
    L = LAYOUT.get(t["slug"], "classic")
    name, emoji = e(t["name"]), t["emoji"]
    logo = f'<a class="lg" href="./"><span aria-hidden="true">{emoji}</span>{name}</a>'
    home = '<a class="home" href="../">← Todas las herramientas</a>'
    hero = f'<h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p>'
    more = f'<section class="more"><h2>Más de {e(sname.lower())}</h2><div class="tiles">{tiles}</div></section>'
    faqs = f'<section class="faq"><h2>Preguntas frecuentes</h2>{faq}</section>'
    foot = f'<footer><div class="wrap"><span>© 2026 {name} · {NOTE}</span><span><a href="../">Utilidades: todas las herramientas</a> · Algunos enlaces pueden ser de afiliado</span></div></footer>'
    body = t["body"]

    if L == "classic":
        return f'''<div class="L-classic">
<header class="top"><div class="wrap">{logo}<nav class="cl-nav"><a href="#herramienta">Herramienta</a><a href="#preguntas">Preguntas</a>{home}</nav></div></header>
<main class="wrap" id="herramienta"><div class="cl-hero">{hero}</div>{body}{AD}<div id="preguntas">{faqs}</div>{more}</main>{foot}</div>'''

    if L == "split":
        return f'''<div class="L-split">
<header class="top"><div class="wrap">{logo}{home}</div></header>
<main class="wrap sp-grid">
<aside class="sp-hero"><span class="kick">{e(sname)}</span>{hero}
<ul class="sp-ok"><li>✓ Resultado al instante</li><li>✓ Sin registro</li><li>✓ Funciona en el móvil</li></ul>{AD}</aside>
<section class="sp-tool">{body}</section></main>
<div class="wrap sp-after">{faqs}{more}</div>{foot}</div>'''

    if L == "center":
        return f'''<div class="L-center">
<div class="c-bar">{home}{logo}<span></span></div>
<main class="c-main"><div class="c-hero">{hero}</div>{body}</main>
<div class="c-after">{AD}{faqs}{more}</div>
<footer class="c-foot">{name} · {NOTE} · <a href="../">Más herramientas</a></footer></div>'''

    if L == "sidebar":
        links = "".join(f'<a href="../{x["slug"]}/"><span aria-hidden="true">{x["emoji"]}</span>{e(x["name"])}</a>' for x in siblings)
        return f'''<div class="L-side">
<nav class="sb" aria-label="Navegación">{logo}<span class="sb-sec">{e(sname)}</span><div class="sb-links"><a class="on" href="./" aria-current="page"><span aria-hidden="true">{emoji}</span>{name}</a>{links}</div>{home}</nav>
<div class="sm"><main><div class="sm-hero">{hero}</div>{body}{AD}{faqs}<div class="sm-more">{more}</div></main>
<footer class="sm-foot">© 2026 {name} · {NOTE} · <a href="../">Todas las herramientas</a></footer></div></div>'''

    if L == "band":
        return f'''<div class="L-band">
<header class="bd-top"><div class="wrap">{logo}{home}</div></header>
<section class="bd-band"><div class="wrap"><span class="kick">{emoji} {e(sname)}</span>{hero}</div></section>
<main class="wrap bd-main">{body}{AD}<div class="bd-cols">{faqs}{more}</div></main>{foot}</div>'''

    if L == "editorial":
        links = " · ".join(f'<a href="../{x["slug"]}/">{e(x["name"])}</a>' for x in siblings)
        nfaq = faq
        return f'''<div class="L-edit">
<header class="top ed-mast"><div class="wrap"><div class="ed-line"><span>{e(sname)}</span>{home}</div>
<a class="ed-name" href="./">{name}</a><div class="ed-sub">Herramienta gratuita · Edición de 2026</div></div></header>
<nav class="ed-nav wrap" aria-label="Relacionadas">{links}</nav>
<main class="wrap ed-main"><div class="ed-hero">{hero}</div>{body}{AD}
<section class="faq ed-faq"><h2>Preguntas frecuentes</h2>{nfaq}</section></main>{foot}</div>'''

    if L == "app":
        tabs = "".join(f'<a href="../{x["slug"]}/"><span aria-hidden="true">{x["emoji"]}</span><small>{e(x["name"].split()[0])}</small></a>' for x in siblings[:3])
        return f'''<div class="L-app">
<header class="ap-bar"><div class="wrap">{logo}<a class="ap-home" href="../" aria-label="Todas las herramientas">⌂</a></div></header>
<main class="wrap ap-main"><div class="ap-hero">{hero}</div>{body}{AD}{faqs}{more}</main>
<nav class="ap-tabs" aria-label="Accesos rápidos"><a class="on" href="./" aria-current="page"><span aria-hidden="true">{emoji}</span><small>{e(t["name"].split()[0])}</small></a>{tabs}<a href="../"><span aria-hidden="true">☰</span><small>Todas</small></a></nav>{foot}</div>'''

    if L == "poster":
        words = " ✦ ".join([t["name"]] + [x["name"] for x in siblings] + [t["name"]])
        return f'''<div class="L-poster">
<header class="top"><div class="wrap">{logo}{home}</div></header>
<section class="po-hero wrap">{hero}<a class="po-go" href="#herramienta">Empezar ↓</a></section>
<div class="po-marq" aria-hidden="true"><div>{e(words)} ✦ {e(words)}</div></div>
<main class="wrap po-main" id="herramienta">{body}{AD}{faqs}{more}</main>{foot}</div>'''

    raise ValueError(L)
