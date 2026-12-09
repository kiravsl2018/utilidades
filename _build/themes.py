"""Un tema visual distinto para cada herramienta.
fonts: familias de Google Fonts (parámetro family=...). v: variables CSS. css: reglas extra.
tile: (fondo, texto) de su tarjeta en la portada.
"""

DARK = "--scheme:dark;"

THEMES = {
# Cuaderno de rayas con tinta azul
"mi-dia": dict(fonts=["Caveat:wght@600;700", "Nunito:wght@400;600;800"], tile=("#fdfbf4", "#2846a8"),
 v="--bg:#fdfbf4;--card:#fffef9;--soft:#f3efe2;--top:#fdfbf4;--ink:#1f2a44;--mute:#6b6f7d;--line:#d9d3c0;--acc:#2846a8;--bfont:Nunito,sans-serif;--hfont:Caveat,cursive;--hw:700;--r:4px;--rb:6px;",
 css="""body{background-image:repeating-linear-gradient(transparent 0 31px,#dfe6f3 31px 32px);background-attachment:local}
h1{font-size:clamp(44px,7vw,64px);letter-spacing:0}h2{font-size:30px;letter-spacing:0}
.card{border-left:3px solid #e2574c;box-shadow:2px 3px 0 #e6e0cc}.top{border-bottom:2px solid #e2574c}"""),

# Tomate: fondo rojo, todo en blanco
"pomodoro": dict(fonts=["Rubik:wght@400;600;800"], tile=("#e8443a", "#fff"),
 v="--bg:#e8443a;--card:rgba(255,255,255,.12);--soft:rgba(255,255,255,.14);--field:rgba(255,255,255,.18);--top:transparent;--ink:#fff;--mute:#ffd9d4;--line:rgba(255,255,255,.3);--acc:#fff;--acc-ink:#d6332a;--bfont:Rubik,sans-serif;--r:28px;--rb:999px;" + DARK,
 css=""".top,footer{border-color:rgba(255,255,255,.25)}.card{backdrop-filter:blur(6px)}.sec{background:rgba(255,255,255,.2)}
.btn.ghost{border-color:rgba(255,255,255,.5)}.clock{text-shadow:0 6px 30px rgba(0,0,0,.18)}"""),

# Máquina de escribir / editorial
"contador-palabras": dict(fonts=["Newsreader:opsz,wght@6..72,500;6..72,700", "IBM+Plex+Mono:wght@400;600"], tile=("#f4f1ea", "#111"),
 v="--bg:#f4f1ea;--card:#fffdf8;--soft:#ebe6da;--top:#f4f1ea;--ink:#111;--mute:#5b574e;--line:#111;--acc:#111;--bfont:'IBM Plex Mono',monospace;--hfont:Newsreader,serif;--hw:700;--r:0;--rb:0;--bw:2px;",
 css="""h1{font-size:clamp(34px,6vw,58px);font-style:italic}.lead{font-family:Newsreader,serif;font-size:20px}
.card{box-shadow:6px 6px 0 #111}.chip,.btn{border-radius:0}.btn.ghost{border-width:2px}.stat{border:1px solid #111}"""),

# Terminal de hacker
"generador-contrasenas": dict(fonts=["JetBrains+Mono:wght@400;700;800"], tile=("#0b0f0c", "#39ff88"),
 v="--bg:#0b0f0c;--card:#111813;--soft:#0b120d;--field:#0b120d;--top:#0b0f0c;--ink:#d7ffe6;--mute:#6fae86;--line:#1f3a29;--acc:#39ff88;--acc-ink:#04140a;--bfont:'JetBrains Mono',monospace;--r:6px;--rb:4px;" + DARK,
 css="""body{background-image:radial-gradient(rgba(57,255,136,.07) 1px,transparent 1px);background-size:22px 22px}
h1::before{content:'> ';color:var(--acc)}.card{border-color:#1f3a29;box-shadow:0 0 0 1px rgba(57,255,136,.05),0 0 30px rgba(57,255,136,.06)}
.pw{color:var(--acc);text-shadow:0 0 12px rgba(57,255,136,.45);border:1px solid #1f3a29}"""),

# Calendario de pared
"calculadora-fechas": dict(fonts=["Manrope:wght@400;600;800"], tile=("#eef3ff", "#3b5bdb"),
 v="--bg:#eef3ff;--card:#fff;--soft:#f3f6ff;--top:#3b5bdb;--ink:#1b2340;--mute:#5d6685;--line:#d7def5;--acc:#3b5bdb;--bfont:Manrope,sans-serif;--r:18px;",
 css=""".top .brand,.top .sec{color:#fff}.top .brand i{background:#fff;color:#3b5bdb}.top .sec{background:rgba(255,255,255,.18)}
.card{border-top:10px solid #e8590c;box-shadow:0 10px 30px rgba(59,91,219,.10)}.crumbs,.crumbs a{color:#5d6685}"""),

# Fintech oscura
"gastos-del-mes": dict(fonts=["Plus+Jakarta+Sans:wght@400;600;800"], tile=("#0f172a", "#34d399"),
 v="--bg:#0b1120;--card:#141c2f;--soft:#1b2439;--field:#0f172a;--top:#0b1120;--ink:#e6edf7;--mute:#8b97ad;--line:#26314a;--acc:#34d399;--acc-ink:#05261a;--bfont:'Plus Jakarta Sans',sans-serif;--r:20px;" + DARK,
 css="""body{background:radial-gradient(900px 500px at 85% -10%,rgba(52,211,153,.16),transparent),radial-gradient(700px 400px at -10% 10%,rgba(99,102,241,.16),transparent),#0b1120}
.card{box-shadow:0 20px 40px rgba(0,0,0,.25)}"""),

# Amarillo y bordes negros (neobrutalista)
"dividir-gastos": dict(fonts=["Lexend:wght@400;600;800"], tile=("#ffe45e", "#111"),
 v="--bg:#ffe45e;--card:#fff;--soft:#fff7cc;--top:#ffe45e;--ink:#111;--mute:#4a4535;--line:#111;--acc:#00a6a6;--bfont:Lexend,sans-serif;--r:14px;--rb:10px;--bw:2.5px;--shadow:5px 5px 0 #111;",
 css=""".btn{border:2.5px solid #111;box-shadow:3px 3px 0 #111}.btn:active{transform:translate(2px,2px);box-shadow:1px 1px 0 #111}
input,select,textarea,.chip{border:2px solid #111}.pay{border:2px solid #111}"""),

# Ticket de caja
"calculadora-porcentajes": dict(fonts=["Space+Mono:wght@400;700", "Inter:wght@400;700;800"], tile=("#ececec", "#ff5a36"),
 v="--bg:#e6e6e6;--card:#fff;--soft:#f6f6f6;--top:#fff;--ink:#1a1a1a;--mute:#6c6c6c;--line:#d0d0d0;--acc:#ff5a36;--bfont:Inter,sans-serif;--hfont:'Space Mono',monospace;--hw:700;--r:2px;--rb:6px;",
 css=""".card{border:0;padding-bottom:30px;-webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/18px 100%;mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/18px 100%;box-shadow:none}
.card h2{border-bottom:2px dashed #cfcfcf;padding-bottom:8px}.res{font-family:'Space Mono',monospace}"""),

# Banca clásica: marfil, verde y oro
"calculadora-prestamo": dict(fonts=["Playfair+Display:wght@600;800", "Source+Sans+3:wght@400;600;700"], tile=("#0e3b2e", "#d8b764"),
 v="--bg:#f8f5ee;--card:#fff;--soft:#f3efe4;--top:#0e3b2e;--ink:#1d2b25;--mute:#6b6a5e;--line:#e3dccb;--acc:#0e3b2e;--bfont:'Source Sans 3',sans-serif;--hfont:'Playfair Display',serif;--r:6px;--rb:4px;",
 css=""".top .brand,.top .sec{color:#f1e3b8}.top .brand i{background:#d8b764;color:#0e3b2e}.top .sec{background:rgba(216,183,100,.15)}
.card{border-top:3px solid #b08d3c}.big{color:#0e3b2e}footer{color:#d9d2bc}footer a{color:#d9d2bc}"""),

# Degradado cálido, tarjetas muy redondas
"habitos": dict(fonts=["Poppins:wght@400;600;800"], tile=("#ff7a45", "#fff"),
 v="--bg:#fff1e8;--card:#fff;--soft:#fff3ec;--top:transparent;--ink:#2b1d1a;--mute:#7a6560;--line:#f6dcd0;--acc:#ff5e3a;--bfont:Poppins,sans-serif;--r:28px;--rb:16px;--bw:0px;--shadow:0 14px 40px rgba(255,94,58,.15);",
 css="""body{background:linear-gradient(160deg,#ffb48a 0%,#ff8fa3 38%,#fff1e8 38.1%)}.top .brand,.top .sec,.crumbs,.crumbs a,h1,.lead{color:#fff}
.lead{opacity:.95}.top .sec{background:rgba(255,255,255,.25)}.top .brand i{background:#fff;color:#ff5e3a}"""),

# Cielo nocturno con estrellas
"calculadora-sueno": dict(fonts=["Quicksand:wght@500;700"], tile=("#1e1b4b", "#c7d2fe"),
 v="--bg:#0f0c29;--card:rgba(255,255,255,.06);--soft:rgba(255,255,255,.07);--field:rgba(255,255,255,.08);--top:transparent;--ink:#e8e9ff;--mute:#a5a8d6;--line:rgba(255,255,255,.14);--acc:#a5b4fc;--acc-ink:#1e1b4b;--bfont:Quicksand,sans-serif;--r:22px;" + DARK,
 css="""body{background:radial-gradient(1.5px 1.5px at 20% 30%,#fff,transparent),radial-gradient(1px 1px at 70% 20%,#fff,transparent),radial-gradient(1.5px 1.5px at 40% 70%,#fff,transparent),radial-gradient(1px 1px at 85% 60%,#fff,transparent),radial-gradient(1px 1px at 10% 85%,#fff,transparent),radial-gradient(1.2px 1.2px at 55% 45%,#fff,transparent),linear-gradient(180deg,#0f0c29,#302b63 60%,#24243e);background-size:400px 400px,500px 500px,450px 450px,380px 380px,520px 520px,600px 600px,100% 100%;background-color:#24243e}
h1::after{content:' 🌙'}.card{backdrop-filter:blur(8px)}"""),

# Calma: degradado pastel, sin bordes
"respira": dict(fonts=["Nunito:wght@400;700;800"], tile=("#d9f2ee", "#1f7a6e"),
 v="--bg:#e3f4f1;--card:rgba(255,255,255,.65);--soft:rgba(255,255,255,.7);--top:transparent;--ink:#1d3b37;--mute:#5a7a75;--line:transparent;--acc:#2a9d8f;--bfont:Nunito,sans-serif;--r:36px;--rb:999px;--bw:0px;",
 css="""body{background:linear-gradient(135deg,#d9f2ee,#e6eefc 50%,#f6eaf3)}h1,.lead,.crumbs{text-align:center}.lead{margin-left:auto;margin-right:auto}
.card{backdrop-filter:blur(10px)}details{border-color:rgba(29,59,55,.12)}"""),

# Papel kraft y libreta
"lista-compra": dict(fonts=["Patrick+Hand", "Nunito:wght@400;700"], tile=("#e8d9bf", "#2f6b2f"),
 v="--bg:#e8d9bf;--card:#fffdf7;--soft:#f6efe0;--top:#d8c5a3;--ink:#2d2a22;--mute:#6e6553;--line:#d9cdb3;--acc:#2f7d32;--bfont:Nunito,sans-serif;--hfont:'Patrick Hand',cursive;--hw:400;--r:6px;",
 css="""body{background-image:radial-gradient(rgba(0,0,0,.035) 1px,transparent 1px);background-size:6px 6px}
h1{font-size:clamp(40px,6vw,56px);letter-spacing:0}h2{font-size:28px;letter-spacing:0}.grp h3{font-family:'Patrick Hand',cursive;font-size:20px;letter-spacing:0;text-transform:none}
.card{box-shadow:0 2px 0 #cbb994,0 8px 20px rgba(80,60,20,.12);background-image:repeating-linear-gradient(transparent 0 39px,#e9e2d0 39px 40px)}.addbar{background:#e8d9bf}"""),

# Cocina: mantel de cuadros
"ajustar-recetas": dict(fonts=["Merriweather:wght@700;900", "Lato:wght@400;700"], tile=("#fbeeee", "#b3261e"),
 v="--bg:#fff;--card:#fffaf3;--soft:#f7efe2;--top:#fffaf3;--ink:#2b211c;--mute:#6f625a;--line:#ecdccb;--acc:#b3261e;--bfont:Lato,sans-serif;--hfont:Merriweather,serif;--hw:900;--r:12px;",
 css="""body{background-color:#fff;background-image:linear-gradient(90deg,rgba(179,38,30,.10) 50%,transparent 50%),linear-gradient(rgba(179,38,30,.10) 50%,transparent 50%);background-size:44px 44px}
.card{border:2px solid #ecdccb;box-shadow:0 10px 30px rgba(60,30,20,.10)}.crumbs,h1,.lead{background:#fffaf3;display:table;padding:2px 10px;border-radius:8px}.lead{margin-top:8px}"""),

# Navidad: rojo intenso con nieve
"amigo-invisible": dict(fonts=["Berkshire+Swash", "Mulish:wght@400;700;800"], tile=("#8b1e2d", "#ffe7a8"),
 v="--bg:#8b1e2d;--card:#fffaf2;--soft:#f6ecdf;--top:#6d1422;--ink:#2a1a14;--mute:#76645a;--line:#eadbc8;--acc:#1b6b45;--bfont:Mulish,sans-serif;--hfont:'Berkshire Swash',cursive;--hw:400;--r:18px;",
 css="""body{background-image:radial-gradient(#ffffff55 1.5px,transparent 2px),radial-gradient(#ffffff33 1px,transparent 1.5px);background-size:46px 46px,23px 23px;background-position:0 0,11px 17px}
.top .brand,.top .sec,.crumbs,.crumbs a,h1,.lead,.more h2,.faq h2,.faq summary,footer,footer a{color:#fff3dc}.faq details p{color:#f2d7c4}details{border-color:rgba(255,255,255,.2)}
.top .sec{background:rgba(255,255,255,.12)}.tile{background:#fffaf2}h1{font-size:clamp(38px,6vw,58px);letter-spacing:0}.card h2{font-family:Mulish,sans-serif;font-weight:800}
.ad{color:#fff3dc;border-color:rgba(255,255,255,.3)}.who{font-family:'Berkshire Swash',cursive;color:#b3261e}"""),

# Feria / arcade nocturno
"ruleta-decisiones": dict(fonts=["Bungee", "Rubik:wght@400;600"], tile=("#24123b", "#ffcc00"),
 v="--bg:#1a0d2e;--card:#2a1748;--soft:#341d5a;--field:#1f1037;--top:#1a0d2e;--ink:#f6efff;--mute:#b9a6d9;--line:#47306e;--acc:#ffcc00;--acc-ink:#1a0d2e;--bfont:Rubik,sans-serif;--hfont:Bungee,cursive;--hw:400;--r:20px;" + DARK,
 css="""body{background:radial-gradient(800px 400px at 50% -10%,rgba(255,0,153,.25),transparent),#1a0d2e}
h1{color:#ffcc00;text-shadow:3px 3px 0 #ff2e93;letter-spacing:0}.card{box-shadow:0 0 0 2px #47306e,0 0 40px rgba(255,46,147,.15)}
.ptr{border-top-color:#ffcc00!important;filter:drop-shadow(0 2px 0 #ff2e93)}.win{font-family:Bungee,cursive;color:#ffcc00}"""),
}

# Colores de las 5 primeras webs, para sus tarjetas en la portada
LEGACY_TILES = {
    "horas-de-vida": ("#ffd23f", "#111"),
    "suscripcionometro": ("#14101f", "#c6ff4a"),
    "planta-perfecta": ("#1f3d2b", "#fff"),
    "ruleta-escapadas": ("#ff6b35", "#fff"),
    "nombres-con-huella": ("#ff8fab", "#fff"),
}
