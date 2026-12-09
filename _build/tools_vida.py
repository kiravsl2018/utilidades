TOOLS = []

# ---------------------------------------------------------------- Hábitos
TOOLS.append(dict(
slug="habitos", sec="salud", emoji="🔥", name="Rachas de hábitos", short="Marca tus hábitos cada día y no rompas la racha.", cat="HealthApplication",
title="Seguimiento de hábitos gratis: marca cada día y no rompas la racha",
desc="Crea tus hábitos (beber agua, leer, hacer ejercicio…), márcalos cada día y mira tu racha y tu progreso del mes. Gratis, sin registro y funciona como una app en el móvil.",
h1="Rachas de hábitos",
lead="Un toque al día por hábito. Ver la racha crecer es la mejor motivación para no saltártelo.",
css=r""".hb{padding:14px 0;border-bottom:1px solid var(--line)}.hb:last-child{border:0}
.hh{display:flex;align-items:center;gap:10px}.hh b{flex:1;font-size:17px;overflow-wrap:anywhere}.st{font-weight:800;color:var(--acc);white-space:nowrap}
.days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;margin-top:10px}
.day{font:inherit;border:1.5px solid var(--line);background:var(--card);border-radius:12px;padding:6px 0;cursor:pointer;text-align:center;font-size:12px;color:var(--mute)}
.day b{display:block;font-size:16px;color:var(--ink)}.day[aria-pressed=true]{background:var(--acc);border-color:var(--acc);color:#fff}.day[aria-pressed=true] b{color:#fff}
.day.t{box-shadow:0 0 0 2px color-mix(in srgb,var(--acc) 35%,transparent)}
.month{display:flex;gap:3px;margin-top:8px;flex-wrap:wrap}.month i{width:10px;height:10px;border-radius:3px;background:var(--line)}.month i.on{background:var(--acc)}""",
body=r"""<section class="card"><div id="hl"></div>
<form class="row" id="f" style="margin-top:14px"><input id="hn" placeholder="Nuevo hábito (ej. leer 10 minutos)" maxlength="50" required aria-label="Nuevo hábito"><button class="btn">Añadir</button></form>
<div class="chips" id="sug" style="margin-top:10px" aria-label="Sugerencias"></div></section>""",
js=r"""let H=store.get('habits',null);if(!H)H=[{n:'💧 Beber 8 vasos de agua',d:[]},{n:'🚶 Caminar 30 minutos',d:[]}];const save=()=>store.set('habits',H);
const SUG=['📖 Leer 10 minutos','🧘 Meditar 5 minutos','📵 Sin móvil en la cama','🥗 Comer fruta o verdura','🏋️ Hacer ejercicio','😴 Dormir antes de las 23:30','💸 No gastar en caprichos','✍️ Escribir un diario'];
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const ago=k=>{const d=new Date();d.setDate(d.getDate()-k);return d};
function streak(h){let s=0,k=h.d.includes(today())?0:1;while(h.d.includes(iso(ago(k)))){s++;k++}return s}
function draw(){$('hl').innerHTML=H.length?H.map((h,i)=>{const s=streak(h),m=[...Array(30)].map((_,k)=>`<i class="${h.d.includes(iso(ago(29-k)))?'on':''}"></i>`).join('');
 return `<div class="hb"><div class="hh"><b>${esc(h.n)}</b><span class="st">${s?'🔥 '+s+(s===1?' día':' días'):'Empieza hoy'}</span><button class="x" data-r="${i}" aria-label="Borrar hábito ${esc(h.n)}">✕</button></div>
 <div class="days">${[6,5,4,3,2,1,0].map(k=>{const d=ago(k),id=iso(d);return `<button class="day ${k?'':'t'}" data-h="${i}" data-d="${id}" aria-pressed="${h.d.includes(id)}" aria-label="${d.toLocaleDateString('es-ES',{weekday:'long',day:'numeric'})}">${d.toLocaleDateString('es-ES',{weekday:'short'}).slice(0,2)}<b>${d.getDate()}</b></button>`}).join('')}</div>
 <div class="month" title="Últimos 30 días" aria-label="${h.d.filter(x=>x>=iso(ago(29))).length} de 30 días">${m}</div></div>`}).join(''):'<p class="empty">Añade tu primer hábito 👇</p>';
 document.querySelectorAll('[data-h]').forEach(b=>b.onclick=()=>{const h=H[b.dataset.h],d=b.dataset.d;h.d=h.d.includes(d)?h.d.filter(x=>x!==d):[...h.d,d];save();draw();if(d===today()&&h.d.includes(d)){const s=streak(h);if(s&&s%7===0)toast('¡'+s+' días seguidos! 🔥');else toast('¡Hecho!')}});
 document.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>{if(confirm('¿Borrar este hábito y su historial?')){H.splice(b.dataset.r,1);save();draw()}});
 $('sug').innerHTML=SUG.filter(s=>!H.some(h=>h.n===s)).slice(0,5).map(s=>`<button class="chip" type="button">+ ${s}</button>`).join('');
 $('sug').querySelectorAll('button').forEach(b=>b.onclick=()=>{H.push({n:b.textContent.slice(2),d:[]});save();draw()})}
$('f').onsubmit=e=>{e.preventDefault();H.push({n:$('hn').value.trim(),d:[]});$('hn').value='';save();draw()};
draw();""",
faq=[("¿Cuánto se tarda en crear un hábito?","Un estudio del University College de Londres (Lally y otros, 2009) encontró una media de 66 días, con mucha variación entre personas y hábitos. Saltarse un día suelto no arruinó el proceso."),
("¿Puedo marcar días pasados?","Sí, puedes marcar o desmarcar cualquiera de los últimos 7 días por si se te olvidó apuntarlo."),
("¿Se guardan mis hábitos?","Sí, en tu navegador. Añade la web a la pantalla de inicio del móvil para abrirla como una app cada día.")]))

# ---------------------------------------------------------------- Sueño
TOOLS.append(dict(
slug="calculadora-sueno", sec="salud", emoji="😴", name="Calculadora de sueño", short="A qué hora dormir para despertar descansado.", cat="HealthApplication",
title="Calculadora de sueño: ¿a qué hora debo acostarme? (ciclos de 90 minutos)",
desc="Descubre a qué hora acostarte para despertar entre dos ciclos de sueño y levantarte descansado, o a qué hora poner la alarma si te vas a dormir ahora.",
h1="¿A qué hora debo acostarme?",
lead="El sueño va en ciclos de unos 90 minutos. Despertar al final de uno, y no en mitad, ayuda a levantarse con menos pesadez.",
css=r""".times{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin-top:14px}
.tm{background:var(--soft);border-radius:14px;padding:14px;text-align:center}.tm b{display:block;font-size:30px;font-variant-numeric:tabular-nums}.tm small{color:var(--mute)}
.tm.best{background:color-mix(in srgb,var(--acc) 12%,var(--card));outline:2px solid var(--acc)}""",
body=r"""<div class="cols">
<section class="card"><h2>⏰ Me quiero despertar a las…</h2><input type="time" id="w" value="07:00" style="margin-top:10px;font-size:24px" aria-label="Hora de despertar"><p class="muted" style="margin-top:10px">Acuéstate a una de estas horas:</p><div class="times" id="wr"></div></section>
<section class="card"><h2>🛏️ Si me acuesto…</h2><div class="row" style="margin-top:10px"><input type="time" id="b" style="font-size:24px" aria-label="Hora de acostarse"><button class="btn ghost" id="now" type="button">Ahora</button></div><p class="muted" style="margin-top:10px">Pon la alarma a una de estas horas:</p><div class="times" id="br"></div></section></div>
<p class="muted" style="margin-top:12px">Incluye unos <label style="display:inline;font-weight:400"><input type="number" id="f" value="15" min="0" max="60" style="width:70px;padding:4px 8px"> minutos</label> en quedarte dormido. Las opciones destacadas son las recomendadas para un adulto (7,5 o 9 horas).</p>""",
js=r"""const hm=d=>d.toLocaleTimeString('es-ES',{hour:'2-digit',minute:'2-digit'});
const at=s=>{const [h,m]=s.split(':').map(Number),d=new Date();d.setHours(h,m,0,0);return d};
function card(d,c){const best=c===5||c===6;return `<div class="tm ${best?'best':''}"><b>${hm(d)}</b><small>${c} ciclos · ${(c*1.5).toLocaleString('es-ES')} h</small></div>`}
function upd(){const f=+$('f').value||0;
 if($('w').value){const w=at($('w').value);$('wr').innerHTML=[6,5,4,3].map(c=>card(new Date(w-c*90*6e4-f*6e4),c)).join('')}
 if($('b').value){const b=at($('b').value);$('br').innerHTML=[3,4,5,6].map(c=>card(new Date(+b+c*90*6e4+f*6e4),c)).join('')}}
$('now').onclick=()=>{$('b').value=hm(new Date());upd()};
const n=new Date();$('b').value=hm(n);['w','b','f'].forEach(i=>$(i).addEventListener('input',upd));upd();""",
faq=[("¿Cuánto dura un ciclo de sueño?","Entre 80 y 120 minutos según la persona y la noche; 90 minutos es la media que se usa como referencia. Cada ciclo pasa por sueño ligero, profundo y REM."),
("¿Cuántas horas debe dormir un adulto?","La American Academy of Sleep Medicine recomienda 7 horas o más a los adultos. Por eso destacamos las opciones de 5 y 6 ciclos (7,5 y 9 horas)."),
("¿Es una recomendación médica?","No. Es una guía orientativa. Si te cuesta dormir o te despiertas cansado a menudo, consulta con un profesional sanitario.")]))

# ---------------------------------------------------------------- Respiración
TOOLS.append(dict(
slug="respira", sec="salud", emoji="🫁", name="Respira", short="Respiración guiada para calmarte en 2 minutos.", cat="HealthApplication",
title="Respiración guiada online: 4-7-8, respiración en caja y coherencia | Respira",
desc="Ejercicios de respiración guiada con animación para calmar la ansiedad, concentrarte o dormir: técnica 4-7-8, respiración en caja y respiración de coherencia.",
h1="Respiración guiada",
lead="Elige un ejercicio, sigue el círculo y respira con él. Dos o tres minutos bastan para notar la diferencia.",
css=r""".stage{display:grid;place-items:center;min-height:340px;position:relative}
.orb{width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 35% 35%,color-mix(in srgb,var(--acc) 45%,var(--card)),var(--acc));transform:scale(1);transition-property:transform;transition-timing-function:ease-in-out;box-shadow:0 0 60px color-mix(in srgb,var(--acc) 40%,transparent)}
.ph{position:absolute;font-size:19px;font-weight:700;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.25);text-align:center}.ph small{display:block;font-size:15px;font-weight:500}
.ctl{display:flex;justify-content:center;gap:10px;flex-wrap:wrap}""",
body=r"""<section class="card"><div class="chips" id="pt" role="group" aria-label="Ejercicio" style="justify-content:center"></div><p class="muted" id="pd" style="text-align:center;margin-top:10px"></p>
<div class="stage" aria-live="polite"><div class="orb" id="orb"></div><div class="ph" id="ph">Pulsa empezar</div></div>
<div class="ctl"><select id="du" style="max-width:150px" aria-label="Duración"><option value="1">1 minuto</option><option value="2" selected>2 minutos</option><option value="3">3 minutos</option><option value="5">5 minutos</option></select><button class="btn" id="go" type="button">▶ Empezar</button></div></section>""",
js=r"""const P={'4-7-8':{d:'Inspira 4 s, aguanta 7 s, suelta 8 s. Para relajarte y conciliar el sueño.',s:[['Inspira',4,1.9],['Aguanta',7,1.9],['Suelta',8,1]]},
'Caja':{d:'4 s en cada fase. La usan equipos de emergencias para mantener la calma bajo presión.',s:[['Inspira',4,1.9],['Aguanta',4,1.9],['Suelta',4,1],['Aguanta',4,1]]},
'Coherencia':{d:'Inspira 5 s y suelta 5 s: unas 6 respiraciones por minuto. Para el estrés del día a día.',s:[['Inspira',5,1.9],['Suelta',5,1]]}};
let cur='Caja',run=false,tm=[];
$('pt').innerHTML=Object.keys(P).map(k=>`<button class="chip" data-p="${k}">${k}</button>`).join('');
const sel=()=>{document.querySelectorAll('[data-p]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===cur));$('pd').textContent=P[cur].d};
document.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>{cur=b.dataset.p;stop();sel()});
function stop(){run=false;tm.forEach(clearTimeout);tm=[];$('orb').style.transitionDuration='1s';$('orb').style.transform='scale(1)';$('ph').textContent='Pulsa empezar';$('go').textContent='▶ Empezar'}
function start(){run=true;$('go').textContent='■ Parar';const end=Date.now()+ +$('du').value*6e4;let i=0;
 (function next(){if(!run)return;if(Date.now()>=end){stop();$('ph').innerHTML='Bien hecho 🌿<small>¿Cómo te sientes?</small>';return}
  const [t,s,sc]=P[cur].s[i%P[cur].s.length];$('orb').style.transitionDuration=s+'s';$('orb').style.transform=`scale(${sc})`;let c=s;
  const tick=()=>{if(!run)return;$('ph').innerHTML=`${t}<small>${c}</small>`;if(--c>0)tm.push(setTimeout(tick,1000))};tick();i++;tm.push(setTimeout(next,s*1000))})()}
$('go').onclick=()=>run?stop():start();sel();""",
faq=[("¿Para qué sirve la respiración 4-7-8?","Es una técnica popularizada por el médico Andrew Weil para relajarse y ayudar a conciliar el sueño. La espiración larga favorece que el cuerpo se calme."),
("¿Qué es la respiración en caja?","Inspirar, aguantar, soltar y aguantar, cada fase durante 4 segundos. Es sencilla de recordar y ayuda a recuperar el control en momentos de tensión."),
("¿Hay alguna precaución?","Si te mareas, vuelve a respirar con normalidad. No sustituye a un tratamiento: si tienes ansiedad frecuente o problemas respiratorios, consulta con un profesional.")]))

# ---------------------------------------------------------------- Lista de la compra
TOOLS.append(dict(
slug="lista-compra", sec="casa", emoji="🛒", name="Lista de la compra", short="Ordenada por pasillos y fácil de compartir.", cat="LifestyleApplication",
title="Lista de la compra online gratis: ordenada por secciones y fácil de compartir",
desc="Haz la lista de la compra en segundos: se ordena sola por secciones del súper, recuerda lo que compras siempre y se comparte por WhatsApp. Gratis y sin registro.",
h1="Lista de la compra",
lead="Escribe lo que falta y se ordena solo por secciones del súper. En la tienda, toca para tachar.",
css=r""".grp h3{font-size:14px;text-transform:uppercase;letter-spacing:.06em;color:var(--acc);margin:14px 0 2px}
.it{flex:1;min-width:0;overflow-wrap:anywhere}.addbar{position:sticky;top:0;background:var(--soft);padding:10px 0;z-index:2}""",
body=r"""<div class="addbar"><form class="row" id="f"><input id="in" placeholder="Ej.: leche, 2 kg de patatas, pan…" maxlength="60" autocomplete="off" aria-label="Producto" list="hist"><button class="btn">Añadir</button></form><datalist id="hist"></datalist></div>
<div class="cols"><section class="card"><div id="ls"></div><div class="row" style="margin-top:14px"><button class="btn" id="sh" type="button">Compartir lista</button><button class="btn ghost" id="cl" type="button">Quitar lo comprado</button></div></section>
<section class="card"><h2>Lo de siempre</h2><p class="muted" style="font-size:14px;margin:4px 0 10px">Lo que más compras. Toca para añadirlo.</p><div class="chips" id="fq"></div></section></div>""",
js=r"""const SEC=[['🍎 Fruta y verdura','manzana platano plátano naranja limon limón pera uva fresa melon melón sandia sandía kiwi aguacate tomate lechuga cebolla ajo patata pimiento zanahoria pepino calabacin calabacín berenjena espinaca brocoli brócoli seta champiñon champiñón fruta verdura ensalada'],
['🥩 Carne y pescado','pollo carne ternera cerdo pavo jamon jamón chorizo salchicha hamburguesa filete pescado salmon salmón merluza atun atún gamba bacalao lomo embutido fiambre'],
['🥛 Lácteos y huevos','leche yogur queso mantequilla nata huevo kefir'],
['🥖 Panadería','pan barra baguette tostada bolleria bollería magdalena croissant pan de molde'],
['🥫 Despensa','arroz pasta macarron macarrón espagueti lenteja garbanzo alubia harina azucar azúcar sal aceite vinagre tomate frito conserva cafe café cacao cereal galleta chocolate especia caldo miel mermelada legumbre'],
['🧊 Congelados','congelado helado pizza hielo guisante'],
['🥤 Bebidas','agua cerveza vino refresco zumo cola tonica tónica'],
['🧼 Limpieza e higiene','detergente lavavajillas suavizante lejia lejía papel higienico higiénico servilleta champu champú gel jabon jabón pasta de dientes cepillo desodorante bolsa basura estropajo fregasuelos compresa pañal'],
['🐾 Mascotas','pienso arena gato perro chuche']];
const norm=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
const sec=n=>{const w=norm(n);for(const [s,k] of SEC)if(k.split(' ').some(x=>x.length>2&&new RegExp('\\b'+norm(x)).test(w)))return s;return '🧺 Otros'};
let L=store.get('shop',[]),F=store.get('shop_freq',{});const save=()=>{store.set('shop',L);store.set('shop_freq',F)};
function add(n){n=n.trim();if(!n)return;if(L.some(x=>norm(x.n)===norm(n)&&!x.ok))return toast('Ya está en la lista');L.push({n,ok:false,s:sec(n)});const k=n.toLowerCase();F[k]=(F[k]||0)+1;save();draw()}
function draw(){const order=[...SEC.map(s=>s[0]),'🧺 Otros'],g={};L.forEach((x,i)=>(g[x.s]=g[x.s]||[]).push([x,i]));const left=L.filter(x=>!x.ok).length;
 $('ls').innerHTML=L.length?`<p class="muted">${left?left+' por comprar':'¡Todo comprado! 🎉'}</p>`+order.filter(s=>g[s]).map(s=>`<div class="grp"><h3>${s}</h3><ul class="list">${g[s].sort((a,b)=>a[0].ok-b[0].ok).map(([x,i])=>`<li><input type="checkbox" ${x.ok?'checked':''} data-i="${i}" aria-label="Comprado: ${esc(x.n)}"><span class="it ${x.ok?'done':''}">${esc(x.n)}</span><button class="x" data-d="${i}" aria-label="Quitar ${esc(x.n)}">✕</button></li>`).join('')}</ul></div>`).join(''):'<p class="empty">Tu lista está vacía. Añade lo que te falta arriba.</p>';
 document.querySelectorAll('[data-i]').forEach(c=>c.onchange=()=>{L[c.dataset.i].ok=c.checked;save();draw()});
 document.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>{L.splice(b.dataset.d,1);save();draw()});
 const top=Object.entries(F).sort((a,b)=>b[1]-a[1]).map(x=>x[0]).filter(n=>!L.some(x=>norm(x.n)===norm(n)&&!x.ok)).slice(0,14);
 $('fq').innerHTML=top.length?top.map(n=>`<button class="chip" type="button">+ ${esc(n)}</button>`).join(''):'<p class="muted">Aparecerán cuando hayas hecho alguna lista.</p>';
 $('fq').querySelectorAll('button').forEach(b=>b.onclick=()=>add(b.textContent.slice(2)));
 $('hist').innerHTML=Object.keys(F).map(n=>`<option value="${esc(n)}">`).join('')}
$('f').onsubmit=e=>{e.preventDefault();$('in').value.split(/,| y /).forEach(add);$('in').value='';$('in').focus()};
$('cl').onclick=()=>{L=L.filter(x=>!x.ok);save();draw()};
$('sh').onclick=()=>{const t=L.filter(x=>!x.ok);if(!t.length)return toast('No hay nada pendiente');const g={};t.forEach(x=>(g[x.s]=g[x.s]||[]).push(x.n));share('🛒 Lista de la compra\n'+Object.entries(g).map(([s,i])=>s+'\n'+i.map(n=>'• '+n).join('\n')).join('\n\n')+'\n\nHecha con','Lista de la compra')};
draw();""",
faq=[("¿Cómo sabe la sección de cada producto?","Reconoce cientos de productos habituales y los coloca en su sección (fruta, lácteos, limpieza…). Lo que no reconoce va a «Otros»."),
("¿Puedo añadir varios productos a la vez?","Sí. Escríbelos separados por comas, por ejemplo: «leche, huevos, pan», y se añaden todos."),
("¿Cómo la comparto con mi pareja o mi familia?","Pulsa «Compartir lista» y envíala por WhatsApp o cualquier app. Se envía solo lo que falta por comprar, ordenado por secciones.")]))

# ---------------------------------------------------------------- Recetas
TOOLS.append(dict(
slug="ajustar-recetas", sec="casa", emoji="🍳", name="Ajustar recetas", short="Recalcula ingredientes para más o menos raciones.", cat="LifestyleApplication",
title="Ajustar recetas a más o menos personas | Calculadora de ingredientes y equivalencias",
desc="Pega los ingredientes de cualquier receta y recalcula las cantidades para el número de personas que quieras. Incluye equivalencias de tazas y cucharadas a gramos y mililitros.",
h1="Ajustar una receta a más o menos personas",
lead="Pega los ingredientes, di para cuántos era y para cuántos la quieres. Las cantidades se recalculan solas.",
css=r""".out{white-space:pre-wrap;background:var(--soft);border-radius:12px;padding:14px;min-height:140px;font-size:16px;line-height:1.7}.out b{color:var(--acc)}
table{width:100%;border-collapse:collapse;font-size:15px}td{padding:7px 4px;border-bottom:1px solid var(--line)}td:last-child{text-align:right;font-weight:600}""",
body=r"""<div class="cols"><section class="card stack"><label for="tx">Ingredientes (uno por línea)</label><textarea id="tx" rows="9"></textarea>
<div class="row"><label style="flex:1">Era para<input type="number" id="a" value="4" min="1"></label><label style="flex:1">La quiero para<input type="number" id="b" value="6" min="1"></label></div>
<div class="chips"><button class="chip" data-k="0.5" type="button">La mitad</button><button class="chip" data-k="2" type="button">El doble</button><button class="chip" data-k="3" type="button">El triple</button></div></section>
<section class="card"><h2>Receta ajustada</h2><div class="out" id="out" aria-live="polite" style="margin-top:10px"></div><button class="btn ghost sm" id="cp" type="button" style="margin-top:10px">Copiar</button></section></div>
<section class="card" style="margin-top:14px"><h2>Equivalencias de cocina</h2><p class="muted" style="font-size:14px">Valores aproximados: 1 taza = 240 ml.</p><table><tbody>
<tr><td>1 taza de harina</td><td>≈ 125 g</td></tr><tr><td>1 taza de azúcar</td><td>≈ 200 g</td></tr><tr><td>1 taza de arroz</td><td>≈ 190 g</td></tr><tr><td>1 taza de mantequilla</td><td>≈ 225 g</td></tr><tr><td>1 cucharada sopera</td><td>15 ml</td></tr><tr><td>1 cucharadita de postre</td><td>5 ml</td></tr><tr><td>1 cucharada de aceite</td><td>≈ 14 g</td></tr><tr><td>1 cucharada de azúcar</td><td>≈ 12 g</td></tr><tr><td>1 sobre de levadura química</td><td>16 g</td></tr><tr><td>1 onza (oz)</td><td>28,35 g</td></tr></tbody></table></section>""",
js=r"""const EX='500 g de harina\n250 ml de leche\n3 huevos\n1/2 cucharadita de sal\n1 sobre de levadura (16 g)\n100 g de azúcar\n1,5 cucharadas de aceite';
$('tx').value=store.get('recipe',EX);
const FR={'½':.5,'¼':.25,'¾':.75,'⅓':1/3,'⅔':2/3};
const fmt=n=>{const r=Math.round(n*100)/100,w=Math.floor(r),f=r-w,map=[[.25,'¼'],[.5,'½'],[.75,'¾'],[1/3,'⅓'],[2/3,'⅔']];for(const [v,s] of map)if(Math.abs(f-v)<.02&&w<10)return (w?w+' ':'')+s;return r.toLocaleString('es-ES')};
function scale(line,k){return line.replace(/(\d+)\s+(\d+)\/(\d+)|(\d+)\/(\d+)|(\d+(?:[.,]\d+)?)|([½¼¾⅓⅔])/,(m,a,b,c,d,e,f,g)=>{let v=a?+a+ b/c:d?d/e:f?+f.replace(',','.'):FR[g];const n=v*k;const unitEggish=/huevo|diente|sobre|lata|unidad/i.test(line);return '<b>'+(unitEggish&&n>=1?String(Math.round(n*2)/2).replace('.',','):fmt(n))+'</b>'})}
function upd(){const k=(+$('b').value||1)/(+$('a').value||1);store.set('recipe',$('tx').value);$('out').innerHTML=$('tx').value.split('\n').map(l=>l.trim()?scale(esc(l),k):'').join('\n')}
document.querySelectorAll('[data-k]').forEach(c=>c.onclick=()=>{$('b').value=Math.max(1,Math.round(+$('a').value*+c.dataset.k*100)/100);upd()});
['tx','a','b'].forEach(i=>$(i).addEventListener('input',upd));$('cp').onclick=()=>copy($('out').innerText,'Receta copiada');upd();""",
faq=[("¿Cómo se adapta una receta a más personas?","Se multiplican todas las cantidades por el número de personas que quieres dividido entre las personas de la receta original. Para pasar de 4 a 6, por 1,5."),
("¿Hay que cambiar también el tiempo de horno?","No se escala igual que los ingredientes. Un molde más grande suele necesitar algo más de tiempo y un poco menos de temperatura. Vigila el horneado la primera vez."),
("¿Cuántos gramos tiene una taza?","Depende del ingrediente: una taza (240 ml) de harina pesa unos 125 g y una de azúcar unos 200 g. Consulta la tabla de equivalencias.")]))

# ---------------------------------------------------------------- Amigo invisible
TOOLS.append(dict(
slug="amigo-invisible", sec="ocio", emoji="🎁", name="Amigo invisible", short="Sorteo online con un enlace secreto por persona.", cat="LifestyleApplication",
title="Sorteo de amigo invisible online gratis | Sin registro y con enlace secreto",
desc="Organiza el amigo invisible en un minuto: añade a los participantes, evita parejas que no quieras y envía a cada uno su enlace secreto por WhatsApp. Gratis y sin registro.",
h1="Sorteo de amigo invisible",
lead="Añade a los participantes, haz el sorteo y envía a cada persona su enlace. Solo verá a quién le toca regalar a ella.",
css=r""".pp{display:inline-flex;align-items:center;gap:4px;background:var(--soft);border-radius:999px;padding:4px 6px 4px 12px;margin:3px}
.lk{display:flex;align-items:center;gap:8px;padding:10px 0;border-bottom:1px solid var(--line)}.lk b{flex:1}
.reveal{text-align:center;padding:40px 20px}.gift{font-size:80px;cursor:pointer;background:none;border:0;transition:transform .3s}.gift:hover{transform:scale(1.1) rotate(-5deg)}
.who{font-size:clamp(36px,8vw,60px);font-weight:800;color:var(--acc)}""",
body=r"""<div id="rv" hidden class="card reveal" aria-live="polite"></div>
<div id="org"><div class="cols"><section class="card stack"><h2>1. Participantes</h2><form class="row" id="pf"><input id="pn" placeholder="Nombre" maxlength="24" required aria-label="Nombre"><button class="btn">Añadir</button></form><div id="pl"></div>
<h2 style="margin-top:14px">2. Detalles (opcional)</h2><div class="row"><label style="flex:1">Presupuesto<input id="bu" placeholder="Ej.: 20 €" maxlength="20"></label><label style="flex:1">Fecha<input id="fe" placeholder="Ej.: 24 de diciembre" maxlength="30"></label></div>
<details><summary>🚫 Parejas que no se pueden tocar</summary><p class="muted" style="font-size:14px">Por ejemplo, parejas que ya se regalan entre sí.</p><div class="row" style="margin-top:8px"><select id="x1" aria-label="Persona 1"></select><select id="x2" aria-label="Persona 2"></select><button class="btn ghost sm" id="xa" type="button">Añadir</button></div><div id="xl"></div></details>
<button class="btn" id="go" type="button" style="font-size:18px;padding:14px">🎲 Hacer el sorteo</button></section>
<section class="card"><h2>3. Envía los enlaces</h2><p class="muted" style="font-size:14px;margin:4px 0 10px">Envía a cada persona SOLO su enlace. Al abrirlo verá a quién le regala.</p><div id="ll"><p class="empty">Primero haz el sorteo.</p></div></section></div></div>""",
js=r"""const enc=o=>btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const dec=s=>JSON.parse(decodeURIComponent(escape(atob(s.replace(/-/g,'+').replace(/_/g,'/')))));
const h=new URLSearchParams(location.hash.slice(1));
if(h.get('r')){try{const o=dec(h.get('r'));$('org').hidden=true;$('rv').hidden=false;
 $('rv').innerHTML=`<p class="muted">Hola, <b>${esc(o.g)}</b> 👋</p><h2 style="margin:8px 0">Tu amigo invisible está aquí dentro</h2><button class="gift" id="gb" aria-label="Abrir regalo">🎁</button><p class="muted">Toca el regalo para descubrirlo. Asegúrate de que nadie mira tu pantalla 🤫</p>`;
 $('gb').onclick=()=>{$('rv').innerHTML=`<p class="muted">${esc(o.g)}, te toca regalar a…</p><div class="who">${esc(o.t)}</div>${o.b?`<p style="margin-top:12px">💶 Presupuesto: <b>${esc(o.b)}</b></p>`:''}${o.f?`<p>📅 Fecha: <b>${esc(o.f)}</b></p>`:''}<p class="muted" style="margin-top:16px">¡Guárdalo en secreto! <a href="./">Organiza tu propio sorteo</a></p>`;beep(1046,120,2)}}catch(e){$('rv').hidden=false;$('rv').textContent='Este enlace no es válido.'}}
let S=store.get('secret',{p:[],x:[],b:'',f:'',r:null});const save=()=>store.set('secret',S);$('bu').value=S.b;$('fe').value=S.f;
function draw(){$('pl').innerHTML=S.p.map((p,i)=>`<span class="pp">${esc(p)}<button class="x" data-i="${i}" aria-label="Quitar ${esc(p)}">✕</button></span>`).join('')||'<p class="muted">Mínimo 3 personas.</p>';
 const o=S.p.map(p=>`<option>${esc(p)}</option>`).join('');$('x1').innerHTML=o;$('x2').innerHTML=o;
 $('xl').innerHTML=S.x.map((x,i)=>`<span class="pp">${esc(x[0])} ✕ ${esc(x[1])}<button class="x" data-xi="${i}" aria-label="Quitar restricción">✕</button></span>`).join('');
 $('go').disabled=S.p.length<3;
 document.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{const n=S.p[b.dataset.i];S.p.splice(b.dataset.i,1);S.x=S.x.filter(x=>!x.includes(n));S.r=null;save();draw()});
 document.querySelectorAll('[data-xi]').forEach(b=>b.onclick=()=>{S.x.splice(b.dataset.xi,1);save();draw()});
 if(S.r){const base=location.href.split('#')[0];$('ll').innerHTML=S.r.map(([g,t])=>{const u=base+'#r='+enc({g,t,b:S.b,f:S.f});return `<div class="lk"><b>${esc(g)}</b><button class="btn ghost sm" data-c="${esc(u)}" type="button">Copiar</button><a class="btn sm" target="_blank" rel="noopener" href="https://wa.me/?text=${encodeURIComponent('🎁 '+g+', este es tu enlace del amigo invisible (¡no lo compartas!): '+u)}">WhatsApp</a></div>`}).join('');
  document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>copy(b.dataset.c,'Enlace copiado'))}else $('ll').innerHTML='<p class="empty">Primero haz el sorteo.</p>'}
$('pf').onsubmit=e=>{e.preventDefault();const n=$('pn').value.trim();if(n&&!S.p.includes(n)){S.p.push(n);S.r=null;save();draw()}$('pn').value='';$('pn').focus()};
$('xa').onclick=()=>{const a=$('x1').value,b=$('x2').value;if(a&&b&&a!==b){S.x.push([a,b]);S.r=null;save();draw()}};
['bu','fe'].forEach(i=>$(i).oninput=()=>{S.b=$('bu').value;S.f=$('fe').value;save();draw()});
const bad=(a,b)=>a===b||S.x.some(x=>x.includes(a)&&x.includes(b));
$('go').onclick=()=>{for(let k=0;k<5000;k++){const t=[...S.p];for(let i=t.length-1;i>0;i--){const j=crypto.getRandomValues(new Uint32Array(1))[0]%(i+1);[t[i],t[j]]=[t[j],t[i]]}
 if(S.p.every((p,i)=>!bad(p,t[i]))){S.r=S.p.map((p,i)=>[p,t[i]]);save();draw();toast('¡Sorteo hecho! Envía los enlaces');return}}toast('Con esas restricciones no hay combinación posible')};
draw();""",
faq=[("¿Cómo funciona el sorteo sin registro?","El sorteo se hace en tu navegador. El resultado de cada persona va dentro de su propio enlace, así que no se guarda en ningún servidor. Tú solo envías los enlaces."),
("¿El organizador puede ver a quién le toca a cada uno?","La web no lo muestra, pero quien abra un enlace ajeno vería su resultado. Si tú también participas, envía los enlaces sin abrirlos."),
("¿Puedo evitar que dos personas se toquen?","Sí. En «Parejas que no se pueden tocar» añade a las personas que no deben regalarse entre sí, por ejemplo, una pareja.")]))

# ---------------------------------------------------------------- Ruleta de decisiones
TOOLS.append(dict(
slug="ruleta-decisiones", sec="ocio", emoji="🎡", name="Ruleta de decisiones", short="Gira la ruleta y que decida por ti.", cat="GameApplication",
title="Ruleta de decisiones online: gira y deja que decida por ti | Ruleta personalizada",
desc="Escribe tus opciones y gira la ruleta: qué cenar, quién friega, qué peli ver o a quién le toca. Ruleta aleatoria personalizable, gratis y para compartir pantalla.",
h1="Ruleta de decisiones",
lead="¿Pizza o sushi? ¿Quién friega hoy? Escribe las opciones y deja que la suerte decida.",
css=r""".wheel{position:relative;max-width:420px;margin:0 auto}.wheel canvas{width:100%;height:auto;display:block}
.ptr{position:absolute;top:-6px;left:50%;transform:translateX(-50%);width:0;height:0;border-left:16px solid transparent;border-right:16px solid transparent;border-top:30px solid var(--ink);z-index:2}
.win{text-align:center;font-size:clamp(26px,5vw,38px);font-weight:800;color:var(--acc);min-height:50px;margin-top:12px}""",
body=r"""<div class="cols"><section class="card"><div class="wheel"><div class="ptr" aria-hidden="true"></div><canvas id="cv" width="600" height="600" role="img" aria-label="Ruleta"></canvas></div><div class="win" id="win" aria-live="polite"></div>
<div class="row" style="justify-content:center;margin-top:8px"><button class="btn" id="go" type="button" style="font-size:18px;padding:14px 28px">🎡 Girar</button></div></section>
<section class="card stack"><label for="op">Opciones (una por línea)</label><textarea id="op" rows="8"></textarea><label class="row" style="font-weight:500"><input type="checkbox" id="rm" style="width:18px;height:18px">Quitar la opción que salga (para sorteos por turnos)</label>
<div><small class="muted">Plantillas:</small><div class="chips" id="tp" style="margin-top:6px"></div></div></section></div>""",
js=r"""const TP={'¿Qué cenamos?':'Pizza\nSushi\nHamburguesa\nTortilla\nEnsalada\nTacos','Sí o no':'Sí\nNo','¿Quién friega?':'Ana\nLuis\nMarta\nPablo','Plan de finde':'Cine\nPaseo por el campo\nNetflix y manta\nComida fuera\nJuegos de mesa\nVisitar a la familia','Número 1-10':'1\n2\n3\n4\n5\n6\n7\n8\n9\n10'};
const COL=['#7a3fc2','#e05780','#ff8c42','#f6c90e','#2bb673','#2b8cc3','#5b5fc7','#c2417a','#1d7a4f','#b8641c'];
const cv=$('cv'),cx=cv.getContext('2d');let rot=0,spin=false;$('op').value=store.get('wheel',TP['¿Qué cenamos?']);
$('tp').innerHTML=Object.keys(TP).map(k=>`<button class="chip" type="button">${k}</button>`).join('');$('tp').querySelectorAll('button').forEach(b=>b.onclick=()=>{$('op').value=TP[b.textContent];upd()});
const opts=()=>$('op').value.split('\n').map(s=>s.trim()).filter(Boolean).slice(0,40);
function draw(){const o=opts(),n=Math.max(o.length,1),a=2*Math.PI/n;cx.clearRect(0,0,600,600);
 o.forEach((t,i)=>{cx.beginPath();cx.moveTo(300,300);cx.arc(300,300,290,rot+i*a,rot+(i+1)*a);cx.fillStyle=COL[i%COL.length===0&&i===n-1&&n>1?1:i%COL.length];cx.fill();
  cx.save();cx.translate(300,300);cx.rotate(rot+(i+.5)*a);cx.fillStyle='#fff';cx.font=`700 ${n>16?18:n>8?22:28}px system-ui,sans-serif`;cx.textAlign='right';cx.textBaseline='middle';cx.fillText(t.length>18?t.slice(0,17)+'…':t,270,0);cx.restore()});
 if(!o.length){cx.fillStyle='#eee';cx.beginPath();cx.arc(300,300,290,0,7);cx.fill()}
 cx.beginPath();cx.arc(300,300,40,0,7);cx.fillStyle='#fff';cx.fill();cx.lineWidth=6;cx.strokeStyle='#16181d';cx.stroke()}
function upd(){store.set('wheel',$('op').value);if(!spin)draw()}
$('go').onclick=()=>{const o=opts();if(o.length<2)return toast('Escribe al menos dos opciones');if(spin)return;spin=true;$('win').textContent='';
 const n=o.length,a=2*Math.PI/n,pick=crypto.getRandomValues(new Uint32Array(1))[0]%n,start=rot,
 target=-Math.PI/2-(pick+.15+Math.random()*.7)*a,cur=((start%(2*Math.PI))+2*Math.PI)%(2*Math.PI),end=start+(((target-cur)%(2*Math.PI))+2*Math.PI)%(2*Math.PI)+2*Math.PI*(5+Math.floor(Math.random()*3)),
 dur=matchMedia('(prefers-reduced-motion: reduce)').matches?10:4200,t0=performance.now();
 (function f(t){const p=Math.min(1,(t-t0)/dur);rot=start+(end-start)*(1-Math.pow(1-p,4));draw();if(p<1)return requestAnimationFrame(f);
  spin=false;$('win').textContent='🎉 '+o[pick];beep(988,120,2);if($('rm').checked){const l=$('op').value.split('\n');const k=l.findIndex(x=>x.trim()===o[pick]);l.splice(k,1);setTimeout(()=>{$('op').value=l.join('\n');upd()},1200)}})(t0)};
$('op').oninput=upd;draw();""",
faq=[("¿La ruleta es realmente aleatoria?","Sí. El resultado se elige con el generador criptográfico de tu navegador antes de girar, y todas las opciones tienen la misma probabilidad."),
("¿Cuántas opciones puedo poner?","Hasta 40. Con muchas opciones los textos se hacen más pequeños, así que para listas largas usa nombres cortos."),
("¿Se guardan mis opciones?","Sí, la última lista que escribiste se queda guardada en tu navegador para la próxima vez.")]))
