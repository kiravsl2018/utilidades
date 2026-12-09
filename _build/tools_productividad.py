TOOLS = []

# ---------------------------------------------------------------- Mi día
TOOLS.append(dict(
slug="mi-dia", sec="dia-a-dia", emoji="✅", name="Mi Día", short="Lista de tareas diaria con tus 3 prioridades.", cat="ProductivityApplication",
title="Lista de tareas diaria online gratis | Mi Día: organiza tu día en 1 minuto",
desc="Lista de tareas diaria gratuita y sin registro. Marca tus 3 prioridades, añade el resto y lo que no termines pasa solo al día siguiente. Se guarda en tu móvil.",
h1="Mi Día: tus tareas de hoy, sin complicaciones",
lead="Elige las 3 cosas que harían que hoy sea un buen día. Lo que no termines pasa solo a mañana.",
css=r""".prio li{background:color-mix(in srgb,var(--acc) 7%,var(--card));border-radius:12px;padding:10px 12px;border:0;margin-bottom:6px}
.prio .n{font-weight:800;color:var(--acc);width:20px}
.prog{height:10px;background:var(--soft);border-radius:9px;overflow:hidden;margin:6px 0 14px}.prog i{display:block;height:100%;background:var(--acc);width:0;transition:width .3s}
.li-t{flex:1;min-width:0;overflow-wrap:anywhere}""",
body=r"""<div class="cols">
<section class="card"><h2>⭐ Las 3 importantes</h2><p class="muted" style="font-size:14px;margin:4px 0 10px">Si solo haces esto, el día habrá merecido la pena.</p><ul class="list prio" id="pl"></ul>
<form class="row" id="pf"><input id="pi" placeholder="Añade una prioridad…" maxlength="120" aria-label="Nueva prioridad"><button class="btn">Añadir</button></form></section>
<section class="card"><h2>📋 Todo lo demás</h2><div class="prog" aria-hidden="true"><i id="bar"></i></div><p class="muted" id="pc" style="font-size:14px"></p><ul class="list" id="tl"></ul>
<form class="row" id="tf"><input id="ti" placeholder="Añade una tarea…" maxlength="160" aria-label="Nueva tarea"><button class="btn">Añadir</button></form>
<div class="row" style="margin-top:12px"><button class="btn ghost sm" id="clr" type="button">Borrar las hechas</button><button class="btn ghost sm" id="cp" type="button">Copiar lista</button></div></section>
</div>
<p class="muted" id="carry" style="margin-top:12px"></p>""",
js=r"""let d=store.get('midia',{date:today(),p:[],t:[]});
if(d.date!==today()){const n=[...d.p,...d.t].filter(x=>!x.ok).length;d={date:today(),p:d.p.filter(x=>!x.ok),t:d.t.filter(x=>!x.ok)};if(n)$('carry').textContent='↪ '+n+' tareas pendientes de ayer se han pasado a hoy.';save()}
function save(){store.set('midia',d)}
function li(x,arr,i,pr){return `<li><input type="checkbox" ${x.ok?'checked':''} data-a="${arr}" data-i="${i}" aria-label="Hecha: ${esc(x.t)}">${pr?`<span class="n">${i+1}</span>`:''}<span class="li-t ${x.ok?'done':''}">${esc(x.t)}</span><button class="x" data-a="${arr}" data-d="${i}" aria-label="Borrar ${esc(x.t)}">✕</button></li>`}
function draw(){
 $('pl').innerHTML=d.p.length?d.p.map((x,i)=>li(x,'p',i,1)).join(''):'<li class="empty">¿Qué es lo más importante hoy?</li>';
 $('tl').innerHTML=d.t.length?d.t.map((x,i)=>li(x,'t',i)).join(''):'<li class="empty">Nada más por ahora 🎉</li>';
 $('pf').hidden=d.p.length>=3;
 const all=[...d.p,...d.t],ok=all.filter(x=>x.ok).length;$('bar').style.width=(all.length?ok/all.length*100:0)+'%';$('pc').textContent=all.length?`${ok} de ${all.length} hechas hoy`:'';
 document.querySelectorAll('[data-i]').forEach(c=>c.onchange=()=>{d[c.dataset.a][c.dataset.i].ok=c.checked;save();draw();if(all.length&&[...d.p,...d.t].every(x=>x.ok))toast('¡Día completado! 🎉')});
 document.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>{d[b.dataset.a].splice(b.dataset.d,1);save();draw()});
}
$('pf').onsubmit=e=>{e.preventDefault();const v=$('pi').value.trim();if(v&&d.p.length<3){d.p.push({t:v,ok:false});$('pi').value='';save();draw()}};
$('tf').onsubmit=e=>{e.preventDefault();const v=$('ti').value.trim();if(v){d.t.push({t:v,ok:false});$('ti').value='';save();draw()}};
$('clr').onclick=()=>{d.p=d.p.filter(x=>!x.ok);d.t=d.t.filter(x=>!x.ok);save();draw()};
$('cp').onclick=()=>copy([...d.p.map(x=>'⭐ '+x.t),...d.t.map(x=>(x.ok?'✔ ':'☐ ')+x.t)].join('\n'),'Lista copiada');
draw();""",
faq=[("¿Se guardan mis tareas?","Sí, en tu propio navegador. Si vuelves mañana desde el mismo móvil u ordenador, seguirán ahí. No se envían a ningún servidor."),
("¿Qué pasa con lo que no termino?","Al día siguiente, las tareas pendientes se pasan solas a la lista de hoy y las terminadas desaparecen."),
("¿Por qué solo 3 prioridades?","Porque con más de tres ya no son prioridades. Elegir pocas obliga a decidir qué importa de verdad y aumenta las posibilidades de hacerlas.")]))

# ---------------------------------------------------------------- Pomodoro
TOOLS.append(dict(
slug="pomodoro", sec="dia-a-dia", emoji="🍅", name="Pomodoro", short="Temporizador para concentrarte por bloques.", cat="ProductivityApplication",
title="Temporizador Pomodoro online gratis | 25 minutos de concentración",
desc="Temporizador Pomodoro gratis: bloques de 25 minutos de trabajo y 5 de descanso, con aviso sonoro, tiempos personalizables y recuento de sesiones del día.",
h1="Temporizador Pomodoro",
lead="Trabaja 25 minutos sin distracciones, descansa 5. Cada 4 bloques, un descanso largo. Así de simple.",
css=r""".timer{text-align:center;padding:30px 20px}
.clock{font-size:clamp(72px,18vw,140px);font-weight:800;letter-spacing:-.04em;font-variant-numeric:tabular-nums;line-height:1}
.mode{display:flex;justify-content:center;gap:6px;margin-bottom:20px}
.ring{height:8px;background:var(--soft);border-radius:9px;overflow:hidden;margin:20px auto;max-width:420px}.ring i{display:block;height:100%;background:var(--acc);width:0}
.ctl{display:flex;justify-content:center;gap:10px}.ctl .btn{min-width:130px;font-size:18px}
.dots{font-size:22px;letter-spacing:4px;margin-top:16px}""",
body=r"""<section class="card timer" aria-live="polite">
<div class="mode chips" role="group" aria-label="Modo"><button class="chip" data-m="w">Concentración</button><button class="chip" data-m="s">Descanso</button><button class="chip" data-m="l">Descanso largo</button></div>
<div class="clock" id="clk">25:00</div>
<div class="ring" aria-hidden="true"><i id="rg"></i></div>
<div class="ctl"><button class="btn" id="go" type="button">▶ Empezar</button><button class="btn ghost" id="rs" type="button">↺ Reiniciar</button></div>
<div class="dots" id="dots" aria-label="Sesiones de hoy"></div><p class="muted" id="cnt"></p>
</section>
<details class="card" style="margin-top:14px"><summary>⚙️ Ajustar tiempos</summary><div class="stats" style="margin-top:12px">
<label>Concentración (min)<input type="number" id="cw" min="1" max="120"></label><label>Descanso (min)<input type="number" id="cs" min="1" max="60"></label><label>Descanso largo (min)<input type="number" id="cl" min="1" max="60"></label></div></details>""",
js=r"""let cfg=store.get('pomo_cfg',{w:25,s:5,l:15}),st=store.get('pomo_day',{date:today(),n:0});if(st.date!==today())st={date:today(),n:0};
let mode='w',left=cfg.w*60,total=left,run=false,end=0,tick;
['w','s','l'].forEach(k=>{$('c'+k).value=cfg[k];$('c'+k).oninput=()=>{cfg[k]=Math.max(1,+$('c'+k).value||1);store.set('pomo_cfg',cfg);if(!run&&mode===k)set(k)}});
const fmt=s=>String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');
const label={w:'Concentración',s:'Descanso',l:'Descanso largo'};
function draw(){$('clk').textContent=fmt(left);document.title=(run?fmt(left)+' · ':'')+label[mode]+' | Pomodoro';$('rg').style.width=(100-left/total*100)+'%';
 document.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===mode));$('go').textContent=run?'⏸ Pausa':'▶ Empezar';
 $('dots').textContent='🍅'.repeat(st.n%4||(st.n?4:0))||'·';$('cnt').textContent=st.n?`${st.n} bloques de concentración hoy (${Math.round(st.n*cfg.w/60*10)/10} h)`:'Aún no has completado ningún bloque hoy'}
function set(m){mode=m;left=total=cfg[m]*60;run=false;clearInterval(tick);draw()}
function step(){left=Math.max(0,Math.round((end-Date.now())/1000));if(!left){clearInterval(tick);run=false;beep(mode==='w'?880:660);
 if(mode==='w'){st.n++;store.set('pomo_day',st);toast('¡Bloque terminado! Toca descansar');set(st.n%4?'s':'l')}else{toast('Descanso terminado. ¡A por otro!');set('w')}
 if(Notification?.permission==='granted')new Notification(mode==='w'?'¡A concentrarse!':'¡Hora de descansar!');return}draw()}
$('go').onclick=()=>{if(run){run=false;clearInterval(tick)}else{run=true;end=Date.now()+left*1000;tick=setInterval(step,250);if(window.Notification&&Notification.permission==='default')Notification.requestPermission()}draw()};
$('rs').onclick=()=>set(mode);
document.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>set(b.dataset.m));
draw();""",
faq=[("¿Qué es la técnica Pomodoro?","Un método de gestión del tiempo creado por Francesco Cirillo: trabajas en bloques de 25 minutos sin interrupciones, seguidos de 5 minutos de descanso. Cada cuatro bloques haces un descanso más largo, de 15 a 30 minutos."),
("¿Suena si cambio de pestaña?","Sí. El temporizador sigue contando aunque estés en otra pestaña y te avisa con un sonido y, si lo permites, con una notificación."),
("¿Puedo cambiar los 25 minutos?","Sí, en «Ajustar tiempos». Mucha gente prefiere bloques de 50 minutos con 10 de descanso para tareas que piden más concentración.")]))

# ---------------------------------------------------------------- Contador de palabras
TOOLS.append(dict(
slug="contador-palabras", sec="dia-a-dia", emoji="🔤", name="Contador de palabras", short="Palabras, caracteres y límites de redes.", cat="UtilitiesApplication",
title="Contador de palabras y caracteres online gratis (con y sin espacios)",
desc="Cuenta palabras, caracteres con y sin espacios, frases y párrafos al instante. Calcula el tiempo de lectura y comprueba los límites de X, Instagram, LinkedIn o Google.",
h1="Contador de palabras y caracteres",
lead="Pega o escribe tu texto. Todo se cuenta al momento, también el tiempo de lectura y si cabe en cada red social.",
css=r""".lim{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:8px;margin-top:14px}
.lim div{background:var(--soft);border-radius:10px;padding:8px 10px;font-size:14px}.lim b{float:right}.lim .over b{color:#c0392b}
.lim i{display:block;height:4px;border-radius:4px;background:var(--line);margin-top:6px;overflow:hidden}.lim i s{display:block;height:100%;background:var(--acc)}.lim .over i s{background:#c0392b}""",
body=r"""<section class="card"><label for="tx">Tu texto</label><textarea id="tx" rows="9" placeholder="Escribe o pega aquí tu texto…"></textarea>
<div class="row" style="margin-top:10px"><button class="btn ghost sm" data-c="up" type="button">MAYÚSCULAS</button><button class="btn ghost sm" data-c="low" type="button">minúsculas</button><button class="btn ghost sm" data-c="cap" type="button">Tipo Título</button><button class="btn ghost sm" data-c="sen" type="button">Tipo oración</button><button class="btn ghost sm" data-c="sp" type="button">Quitar espacios dobles</button><button class="btn ghost sm" id="cp" type="button">Copiar</button><button class="btn ghost sm" id="cl" type="button">Borrar</button></div></section>
<section class="stats" style="margin-top:14px" aria-live="polite"><div class="stat"><b id="w">0</b><small>palabras</small></div><div class="stat"><b id="c">0</b><small>caracteres</small></div><div class="stat"><b id="cn">0</b><small>sin espacios</small></div><div class="stat"><b id="s">0</b><small>frases</small></div><div class="stat"><b id="p">0</b><small>párrafos</small></div><div class="stat"><b id="r">0 min</b><small>de lectura</small></div></section>
<section class="card" style="margin-top:14px"><h2>¿Cabe?</h2><div class="lim" id="lim"></div></section>""",
js=r"""const L=[['Post de X',280],['Meta description',155],['Título SEO',60],['Instagram',2200],['LinkedIn',3000],['SMS',160],['Bio de Instagram',150],['YouTube título',100]];
const tx=$('tx');tx.value=store.get('words','');
function upd(){const t=tx.value,ch=[...t].length,w=(t.match(/[\p{L}\p{N}]+(?:[’'-][\p{L}\p{N}]+)*/gu)||[]).length;
 $('w').textContent=w.toLocaleString('es-ES');$('c').textContent=ch.toLocaleString('es-ES');$('cn').textContent=[...t.replace(/\s/g,'')].length.toLocaleString('es-ES');
 $('s').textContent=(t.match(/[^.!?…]+[.!?…]+|[^.!?…]+$/g)||[]).filter(x=>x.trim()).length;$('p').textContent=t.split(/\n\s*\n/).filter(x=>x.trim()).length;
 const m=w/230;$('r').textContent=m<1?Math.ceil(m*60)+' s':Math.round(m)+' min';
 $('lim').innerHTML=L.map(([n,l])=>`<div class="${ch>l?'over':''}">${n}<b>${ch}/${l}</b><i><s style="width:${Math.min(100,ch/l*100)}%"></s></i></div>`).join('');store.set('words',t)}
const C={up:t=>t.toLocaleUpperCase('es'),low:t=>t.toLocaleLowerCase('es'),cap:t=>t.toLocaleLowerCase('es').replace(/(^|\s)(\p{L})/gu,(a,b,c)=>b+c.toLocaleUpperCase('es')),sen:t=>t.toLocaleLowerCase('es').replace(/(^\s*|[.!?]\s+)(\p{L})/gu,(a,b,c)=>b+c.toLocaleUpperCase('es')),sp:t=>t.replace(/[ \t]+/g,' ').replace(/ *\n */g,'\n')};
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{tx.value=C[b.dataset.c](tx.value);upd()});
$('cp').onclick=()=>copy(tx.value,'Texto copiado');$('cl').onclick=()=>{tx.value='';upd();tx.focus()};
tx.oninput=upd;upd();""",
faq=[("¿Cómo se cuentan las palabras?","Cuenta como palabra cada grupo de letras o números separados por espacios o signos. Las palabras con guion o apóstrofo cuentan como una."),
("¿Cuántos caracteres caben en una meta description?","Google suele mostrar entre 150 y 160 caracteres en ordenador. Por eso usamos 155 como referencia; en móvil puede cortarse antes."),
("¿Cuánto se tarda en leer 1.000 palabras?","Unos 4 o 5 minutos. Calculamos el tiempo de lectura con una media de 230 palabras por minuto, la habitual en lectura silenciosa de un adulto.")]))

# ---------------------------------------------------------------- Contraseñas
TOOLS.append(dict(
slug="generador-contrasenas", sec="dia-a-dia", emoji="🔐", name="Generador de contraseñas", short="Contraseñas seguras y frases fáciles de recordar.", cat="SecurityApplication",
title="Generador de contraseñas seguras online gratis | Aleatorias y fáciles de recordar",
desc="Crea contraseñas seguras al instante con el generador criptográfico de tu navegador. Elige longitud y símbolos o genera una frase de contraseña fácil de recordar. Nada se envía a internet.",
h1="Generador de contraseñas seguras",
lead="Se generan en tu dispositivo con el generador criptográfico del navegador. Nunca viajan por internet.",
css=r""".pw{font-family:ui-monospace,Consolas,monospace;font-size:clamp(20px,4vw,28px);background:var(--soft);border-radius:12px;padding:16px;overflow-wrap:anywhere;min-height:64px}
.meter{height:8px;border-radius:9px;background:var(--soft);overflow:hidden;margin:10px 0 4px}.meter i{display:block;height:100%;width:0;transition:width .3s}
.opt{display:flex;align-items:center;gap:8px;font-weight:500}.opt input{width:20px;height:20px;accent-color:var(--acc)}.opt:last-child{grid-column:1/-1}
input[type=range]{padding:0;border:0;accent-color:var(--acc)}""",
body=r"""<section class="card"><div class="chips" role="group" aria-label="Tipo"><button class="chip" data-t="r" aria-pressed="true">Aleatoria</button><button class="chip" data-t="f" aria-pressed="false">Frase fácil de recordar</button></div>
<div class="pw" id="pw" aria-live="polite" style="margin-top:14px"></div><div class="meter" aria-hidden="true"><i id="mt"></i></div><p class="muted" id="sv" style="font-size:14px"></p>
<div class="row" style="margin-top:12px"><button class="btn" id="cp" type="button">Copiar</button><button class="btn ghost" id="gn" type="button">↻ Otra</button></div></section>
<section class="card" style="margin-top:14px" id="ro"><label for="ln">Longitud: <span id="lv"></span></label><input type="range" id="ln" min="8" max="64" value="16">
<div class="stats" style="margin-top:10px"><label class="opt"><input type="checkbox" id="oU" checked>Mayúsculas</label><label class="opt"><input type="checkbox" id="oL" checked>Minúsculas</label><label class="opt"><input type="checkbox" id="oN" checked>Números</label><label class="opt"><input type="checkbox" id="oS" checked>Símbolos</label><label class="opt"><input type="checkbox" id="oA">Sin caracteres parecidos (O/0, l/1)</label></div></section>
<section class="card" style="margin-top:14px" id="fo" hidden><label for="wn">Palabras: <span id="wv"></span></label><input type="range" id="wn" min="3" max="8" value="4"></section>""",
js=r"""const W='abeja agua ajo alba alga alma ancla arco arena arpa aura avena azul balsa barco baya bosque brisa bruma buzo cabra cacao calma cama canoa caoba carpa casa cebra cedro cielo cisne clavo cobre cofre cohete colina cometa coral cuerda dado delfin diente duna eco enano faro feria fiesta flor foca fresa fuego gaita gallo gato globo gorra grano grillo guante haba hada helado hielo higo hoja huevo humo isla jarra jirafa joya lago lana lapiz lava leche lento libro lima lince lirio lobo loro luna llave lluvia mango manta mapa mar marco melon menta mesa miel mina mono monte mora muro nave niebla nido nieve noche nube nuez ola oliva olmo oro oso otoño pala palma pan papel pato pera perla pez piano pino pinza playa plaza pluma polvo pomelo puente pulpo queso radio rama rana rayo red reloj rio roble roca rosa rueda sal salsa selva seta silla sol sopa taza te tela tigre tinta tomate toro torre trigo trueno tubo uva vaca vela verde vino violin volcan yate yema yeso zorro'.split(' ');
let type='r';const rnd=n=>{const a=new Uint32Array(1),lim=Math.floor(4294967296/n)*n;do crypto.getRandomValues(a);while(a[0]>=lim);return a[0]%n};
function gen(){let p,bits;
 if(type==='r'){let U='ABCDEFGHIJKLMNOPQRSTUVWXYZ',L='abcdefghijklmnopqrstuvwxyz',N='0123456789',S='!@#$%&*?-_=+.';
  if($('oA').checked){U=U.replace(/[IO]/g,'');L=L.replace(/[lo]/g,'');N=N.replace(/[01]/g,'')}
  const sets=[[$('oU'),U],[$('oL'),L],[$('oN'),N],[$('oS'),S]].filter(x=>x[0].checked).map(x=>x[1]);if(!sets.length){$('oL').checked=true;return gen()}
  const all=sets.join(''),n=+$('ln').value;let a=sets.map(s=>s[rnd(s.length)]);while(a.length<n)a.push(all[rnd(all.length)]);
  for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}p=a.join('');bits=n*Math.log2(all.length)}
 else{const n=+$('wn').value,w=[];for(let i=0;i<n;i++)w.push(W[rnd(W.length)]);const ci=rnd(n);w[ci]=w[ci].charAt(0).toUpperCase()+w[ci].slice(1);p=w.join('-')+rnd(100);bits=n*Math.log2(W.length)+6.6}
 $('pw').textContent=p;const lv=bits<50?['Débil','#c0392b',25]:bits<70?['Aceptable','#d68910',55]:bits<100?['Fuerte','#1d7a4f',80]:['Muy fuerte','#1d7a4f',100];
 $('mt').style.width=lv[2]+'%';$('mt').style.background=lv[1];
 const yrs=Math.pow(2,bits-1)/1e10/31557600;$('sv').textContent=`${lv[0]} · ${Math.round(bits)} bits · ${yrs>1e6?'millones de años':yrs>1?Math.round(yrs).toLocaleString('es-ES')+' años':'menos de un año'} para adivinarla a 10.000 millones de intentos por segundo`}
document.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{type=b.dataset.t;document.querySelectorAll('[data-t]').forEach(x=>x.setAttribute('aria-pressed',x===b));$('ro').hidden=type!=='r';$('fo').hidden=type==='r';gen()});
['ln','wn','oU','oL','oN','oS','oA'].forEach(id=>$(id).addEventListener('input',()=>{$('lv').textContent=$('ln').value;$('wv').textContent=$('wn').value;gen()}));
$('gn').onclick=gen;$('cp').onclick=()=>copy($('pw').textContent,'Contraseña copiada');
$('lv').textContent=$('ln').value;$('wv').textContent=$('wn').value;gen();""",
faq=[("¿Es seguro generar contraseñas en una web?","Aquí sí: se crean con crypto.getRandomValues, el generador criptográfico de tu navegador, y no se envían a ningún servidor ni se guardan. Puedes incluso usarla sin conexión."),
("¿Qué longitud debe tener una contraseña segura?","Al menos 12 caracteres combinando letras, números y símbolos, o una frase de 4 o más palabras al azar. Lo más importante es no repetir la misma contraseña en varios sitios."),
("¿Qué es una frase de contraseña?","Varias palabras al azar unidas, como «Faro-trigo-nube-lince42». Son largas, difíciles de adivinar y mucho más fáciles de recordar que una mezcla de símbolos.")]))

# ---------------------------------------------------------------- Fechas
TOOLS.append(dict(
slug="calculadora-fechas", sec="dia-a-dia", emoji="📅", name="Calculadora de fechas", short="Días entre fechas, laborables y cuentas atrás.", cat="UtilitiesApplication",
title="Calcular días entre dos fechas, días laborables y sumar días | Calculadora de fechas",
desc="Calcula cuántos días hay entre dos fechas, cuántos son laborables, suma o resta días a una fecha y crea cuentas atrás para vacaciones o eventos. Gratis y al instante.",
h1="Calculadora de fechas",
lead="Días entre dos fechas, días laborables, sumar o restar días y tus cuentas atrás guardadas.",
css=r""".cd{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--line)}.cd b{font-size:22px;color:var(--acc)}""",
body=r"""<div class="cols">
<section class="card stack"><h2>Días entre dos fechas</h2><div class="row"><label style="flex:1">Desde<input type="date" id="a"></label><label style="flex:1">Hasta<input type="date" id="b"></label></div>
<label class="row" style="font-weight:500"><input type="checkbox" id="inc" style="width:18px;height:18px">Incluir el último día</label>
<div class="big" id="dd">0</div><p class="muted" id="dx"></p></section>
<section class="card stack"><h2>Sumar o restar días</h2><label>Fecha de partida<input type="date" id="c"></label><div class="row"><select id="op" style="max-width:110px" aria-label="Operación"><option value="1">Sumar</option><option value="-1">Restar</option></select><input type="number" id="n" value="30" aria-label="Cantidad"><select id="u" aria-label="Unidad"><option value="d">días naturales</option><option value="l">días laborables</option><option value="w">semanas</option><option value="m">meses</option></select></div>
<div class="big" id="rs" style="font-size:clamp(26px,5vw,36px)"></div></section>
</div>
<section class="card" style="margin-top:14px"><h2>⏳ Mis cuentas atrás</h2><form class="row" id="cf" style="margin:10px 0"><input id="cn" placeholder="Ej.: Vacaciones" maxlength="40" required aria-label="Nombre"><input type="date" id="cdt" required style="max-width:190px" aria-label="Fecha"><button class="btn">Añadir</button></form><div id="cl"></div></section>""",
js=r"""const D=s=>{const [y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)};const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const diff=(a,b)=>Math.round((Date.UTC(b.getFullYear(),b.getMonth(),b.getDate())-Date.UTC(a.getFullYear(),a.getMonth(),a.getDate()))/864e5);
const long=d=>d.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long',year:'numeric'});
const t=today();$('a').value=t;const nx=new Date();nx.setMonth(nx.getMonth()+1);$('b').value=iso(nx);$('c').value=t;
function f1(){if(!$('a').value||!$('b').value)return;let a=D($('a').value),b=D($('b').value);if(b<a)[a,b]=[b,a];
 let n=diff(a,b)+($('inc').checked?1:0),lab=0;const x=new Date(a);const end=diff(a,b)+($('inc').checked?1:0);for(let i=0;i<end;i++){const w=x.getDay();if(w&&w<6)lab++;x.setDate(x.getDate()+1)}
 $('dd').textContent=n.toLocaleString('es-ES')+(n===1?' día':' días');
 $('dx').textContent=`${lab} laborables (lunes a viernes, sin contar festivos) · ${Math.floor(n/7)} semanas y ${n%7} días · ${(n/30.44).toLocaleString('es-ES',{maximumFractionDigits:1})} meses`}
function f2(){if(!$('c').value)return;const d=D($('c').value),k=+$('op').value,n=+$('n').value||0,u=$('u').value;
 if(u==='d')d.setDate(d.getDate()+k*n);else if(u==='w')d.setDate(d.getDate()+k*n*7);else if(u==='m')d.setMonth(d.getMonth()+k*n);else{let c=0;while(c<n){d.setDate(d.getDate()+k);const w=d.getDay();if(w&&w<6)c++}}
 $('rs').textContent=long(d)}
let cds=store.get('countdowns',[]);
function f3(){const now=D(today());cds.sort((x,y)=>x.d.localeCompare(y.d));$('cl').innerHTML=cds.length?cds.map((c,i)=>{const n=diff(now,D(c.d));return `<div class="cd"><span><b>${n>0?n:n===0?'¡Hoy!':'✔'}</b> ${n>0?(n===1?'día':'días'):''} para <strong>${esc(c.n)}</strong><br><small class="muted">${long(D(c.d))}</small></span><button class="x" data-i="${i}" aria-label="Borrar ${esc(c.n)}">✕</button></div>`}).join(''):'<p class="empty">Añade tus vacaciones, un cumpleaños o un examen.</p>';
 $('cl').querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{cds.splice(b.dataset.i,1);store.set('countdowns',cds);f3()})}
$('cf').onsubmit=e=>{e.preventDefault();cds.push({n:$('cn').value.trim(),d:$('cdt').value});store.set('countdowns',cds);$('cn').value='';f3()};
['a','b','inc'].forEach(i=>$(i).addEventListener('input',f1));['c','op','n','u'].forEach(i=>$(i).addEventListener('input',f2));f1();f2();f3();""",
faq=[("¿Cómo se calculan los días entre dos fechas?","Se cuentan los días naturales desde la primera fecha hasta la segunda sin incluir el último día. Si marcas «Incluir el último día», se suma uno, que es lo habitual en contratos o reservas."),
("¿Los días laborables tienen en cuenta los festivos?","No. Cuenta de lunes a viernes. Como los festivos cambian según la comunidad autónoma y el municipio, réstalos a mano si los hay en ese periodo."),
("¿Se guardan mis cuentas atrás?","Sí, en tu navegador. Cada vez que entres verás cuántos días faltan.")]))
