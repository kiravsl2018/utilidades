TOOLS = []

# ---------------------------------------------------------------- Gastos del mes
TOOLS.append(dict(
slug="gastos-del-mes", sec="dinero", emoji="📊", name="Gastos del mes", short="Apunta lo que gastas y controla tu presupuesto.", cat="FinanceApplication",
title="Control de gastos mensual gratis y sin registro | Gastos del mes",
desc="Apunta tus gastos en 5 segundos, ponte un presupuesto y mira en qué se va tu dinero cada mes por categorías. Gratis, sin registro y sin conectar el banco. Exporta a Excel.",
h1="Control de gastos del mes",
lead="Apunta cada gasto en 5 segundos. Al final de mes sabrás exactamente a dónde se fue tu dinero.",
css=r""".bars div{display:grid;grid-template-columns:120px 1fr 80px;gap:8px;align-items:center;font-size:14px;margin:6px 0}
.bars i{display:block;height:12px;border-radius:6px;background:var(--acc)}.bars em{font-style:normal;text-align:right;font-weight:600}
.bud{height:14px;border-radius:9px;background:var(--soft);overflow:hidden;margin:8px 0}.bud i{display:block;height:100%;background:var(--acc)}
.exp{display:flex;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid var(--line)}.exp span{flex:1;min-width:0;overflow-wrap:anywhere}.exp b{white-space:nowrap}
.mnav{display:flex;align-items:center;gap:8px}.mnav h2{min-width:170px;text-align:center}
@media(max-width:500px){.bars div{grid-template-columns:118px 1fr 52px;font-size:13px}.bars div>span:first-child{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}""",
body=r"""<div class="cols">
<form class="card stack" id="f"><h2>Nuevo gasto</h2><div class="row"><input type="number" id="am" step="0.01" min="0.01" placeholder="Importe €" required inputmode="decimal" aria-label="Importe" style="font-size:22px;font-weight:700"></div>
<div class="chips" id="cats" role="group" aria-label="Categoría"></div><input id="no" placeholder="Nota (opcional)" maxlength="60" aria-label="Nota"><div class="row"><input type="date" id="dt" aria-label="Fecha"><button class="btn">Guardar gasto</button></div></form>
<section class="card"><div class="mnav"><button class="btn ghost sm" id="pv" type="button" aria-label="Mes anterior">‹</button><h2 id="mt"></h2><button class="btn ghost sm" id="nx" type="button" aria-label="Mes siguiente">›</button></div>
<div class="big" id="tot" style="margin-top:10px">0 €</div><p class="muted" id="sub"></p>
<div class="bud" aria-hidden="true"><i id="bb"></i></div><div class="row"><label for="bg" style="margin:0;font-weight:500">Presupuesto mensual</label><input type="number" id="bg" min="0" step="10" placeholder="Ej.: 900" style="max-width:130px"></div></section>
</div>
<div class="cols" style="margin-top:14px"><section class="card"><h2>Por categoría</h2><div class="bars" id="bars"></div></section>
<section class="card"><h2>Movimientos</h2><div id="ls"></div><button class="btn ghost sm" id="csv" type="button" style="margin-top:12px">⬇ Exportar a Excel (CSV)</button></section></div>""",
js=r"""const CATS=[['🛒','Súper'],['🏠','Casa'],['🚗','Transporte'],['🍽️','Comer fuera'],['🎉','Ocio'],['👕','Ropa'],['💊','Salud'],['📱','Suscripciones'],['🎁','Regalos'],['📦','Otros']];
let ex=store.get('gastos',[]),cat='Súper',budget=store.get('gastos_bud',''),view=today().slice(0,7);$('dt').value=today();$('bg').value=budget;
$('cats').innerHTML=CATS.map(([e,n])=>`<button type="button" class="chip" data-c="${n}">${e} ${n}</button>`).join('');
const sc=()=>document.querySelectorAll('[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===cat));
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{cat=b.dataset.c;sc()});sc();
function draw(){const [y,m]=view.split('-').map(Number);{const s=new Date(y,m-1,1).toLocaleDateString("es-ES",{month:"long",year:"numeric"});$("mt").textContent=s[0].toUpperCase()+s.slice(1)}
 const l=ex.filter(x=>x.d.startsWith(view)).sort((a,b)=>b.d.localeCompare(a.d)),t=l.reduce((a,x)=>a+x.a,0);$('tot').textContent=eur(t);
 const days=new Date(y,m,0).getDate(),isNow=view===today().slice(0,7),dn=isNow?new Date().getDate():days;
 $('sub').textContent=`${l.length} gastos · ${eur(t/dn)} al día`+(isNow&&budget?` · te quedan ${eur(budget-t)} para ${days-dn+1} días (${eur(Math.max(0,budget-t)/(days-dn+1))}/día)`:'');
 $('bb').style.width=budget?Math.min(100,t/budget*100)+'%':'0';$('bb').style.background=budget&&t>budget?'#c0392b':'';
 const by={};l.forEach(x=>by[x.c]=(by[x.c]||0)+x.a);const mx=Math.max(...Object.values(by),1);
 $('bars').innerHTML=Object.entries(by).sort((a,b)=>b[1]-a[1]).map(([c,v])=>`<div><span>${CATS.find(x=>x[1]===c)?.[0]||''} ${c}</span><i style="width:${v/mx*100}%"></i><em>${eur(v,0)}</em></div>`).join('')||'<p class="empty">Sin gastos este mes</p>';
 $('ls').innerHTML=l.slice(0,60).map(x=>`<div class="exp"><span>${CATS.find(c=>c[1]===x.c)?.[0]||''} ${esc(x.n||x.c)}<br><small class="muted">${x.d.split('-').reverse().join('/')}</small></span><b>${eur(x.a)}</b><button class="x" data-id="${x.id}" aria-label="Borrar gasto">✕</button></div>`).join('')||'<p class="empty">Apunta tu primer gasto 👈</p>';
 $('ls').querySelectorAll('[data-id]').forEach(b=>b.onclick=()=>{if(confirm('¿Borrar este gasto?')){ex=ex.filter(x=>x.id!=b.dataset.id);store.set('gastos',ex);draw()}})}
$('f').onsubmit=e=>{e.preventDefault();ex.push({id:Date.now(),a:+$('am').value,c:cat,n:$('no').value.trim(),d:$('dt').value||today()});store.set('gastos',ex);view=($('dt').value||today()).slice(0,7);$('am').value='';$('no').value='';toast('Gasto guardado');draw();$('am').focus()};
$('bg').oninput=()=>{budget=+$('bg').value||'';store.set('gastos_bud',budget);draw()};
const mv=k=>{const [y,m]=view.split('-').map(Number),d=new Date(y,m-1+k,1);view=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0');draw()};$('pv').onclick=()=>mv(-1);$('nx').onclick=()=>mv(1);
$('csv').onclick=()=>{const rows=[['Fecha','Categoría','Nota','Importe']].concat(ex.sort((a,b)=>a.d.localeCompare(b.d)).map(x=>[x.d,x.c,(x.n||'').replace(/;/g,','),String(x.a).replace('.',',')]));
 const b=new Blob(['﻿'+rows.map(r=>r.join(';')).join('\n')],{type:'text/csv'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='gastos.csv';a.click()};
draw();""",
faq=[("¿Necesito conectar mi banco?","No. Apuntas los gastos tú, lo que además te hace más consciente de lo que gastas. No hace falta dar datos bancarios ni registrarse."),
("¿Dónde se guardan mis gastos?","En el almacenamiento de tu navegador, solo en ese dispositivo. Para tener una copia, usa «Exportar a Excel». Si borras los datos del navegador, se pierden."),
("¿Cómo funciona el presupuesto diario?","Resta lo gastado a tu presupuesto del mes y lo divide entre los días que quedan. Así sabes cuánto puedes gastar al día sin pasarte.")]))

# ---------------------------------------------------------------- Dividir gastos
TOOLS.append(dict(
slug="dividir-gastos", sec="dinero", emoji="🤝", name="Dividir gastos", short="Quién debe a quién en viajes y cenas.", cat="FinanceApplication",
title="Dividir gastos entre amigos: quién debe a quién | Calculadora gratis",
desc="Apunta quién pagó qué en un viaje, una cena o el piso compartido y calcula al instante quién debe a quién con el menor número de pagos. Gratis y sin registro.",
h1="Dividir gastos entre amigos",
lead="Apunta quién pagó cada cosa. Te decimos quién debe a quién con el mínimo de transferencias.",
css=r""".pp{display:inline-flex;align-items:center;gap:4px;background:var(--soft);border-radius:999px;padding:4px 6px 4px 12px;margin:3px}
.pay{display:flex;align-items:center;gap:10px;padding:12px;border-radius:12px;background:color-mix(in srgb,var(--acc) 8%,var(--card));margin-bottom:8px;font-size:17px}.pay b{color:var(--acc)}
.exp{display:flex;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid var(--line)}.exp span{flex:1;min-width:0}
.who{display:flex;flex-wrap:wrap;gap:6px}.who label{font-weight:500;display:flex;gap:4px;align-items:center;background:var(--soft);padding:4px 10px;border-radius:999px;margin:0}.who input{width:16px;height:16px;accent-color:var(--acc)}""",
body=r"""<div class="cols">
<section class="card stack"><h2>1. ¿Quiénes sois?</h2><form class="row" id="pf"><input id="pn" placeholder="Nombre" maxlength="20" required aria-label="Nombre"><button class="btn">Añadir</button></form><div id="pl"></div>
<h2 style="margin-top:18px">2. ¿Qué se ha pagado?</h2>
<form class="stack" id="ef"><input id="ed" placeholder="Concepto (ej. cena, gasolina…)" maxlength="40" required aria-label="Concepto"><div class="row"><input id="ea" type="number" step="0.01" min="0.01" placeholder="Importe €" required aria-label="Importe" inputmode="decimal"><select id="ep" aria-label="Quién pagó"></select></div>
<div><small class="muted">Entre quiénes se reparte:</small><div class="who" id="ew"></div></div><button class="btn">Añadir gasto</button></form></section>
<section class="card"><h2>3. Cuentas claras</h2><div id="res" style="margin-top:10px"></div><div class="stats" id="bal" style="margin-top:10px"></div>
<div class="row" style="margin-top:14px"><button class="btn" id="sh" type="button">Enviar al grupo</button><button class="btn ghost" id="rs" type="button">Empezar de nuevo</button></div>
<h2 style="margin-top:20px">Gastos</h2><div id="el"></div></section></div>""",
js=r"""let g=store.get('split',{p:[],e:[]});const save=()=>store.set('split',g);
function settle(){const b={};g.p.forEach(p=>b[p]=0);g.e.forEach(e=>{if(!e.w.length)return;b[e.p]+=e.a;e.w.forEach(w=>b[w]-=e.a/e.w.length)});
 const cr=Object.entries(b).filter(x=>x[1]>0.005).map(x=>[...x]).sort((a,c)=>c[1]-a[1]),db=Object.entries(b).filter(x=>x[1]<-0.005).map(x=>[x[0],-x[1]]).sort((a,c)=>c[1]-a[1]),t=[];
 let i=0,j=0;while(i<db.length&&j<cr.length){const m=Math.min(db[i][1],cr[j][1]);t.push([db[i][0],cr[j][0],m]);db[i][1]-=m;cr[j][1]-=m;if(db[i][1]<0.005)i++;if(cr[j][1]<0.005)j++}return {b,t}}
function draw(){
 $('pl').innerHTML=g.p.map((p,i)=>`<span class="pp">${esc(p)}<button class="x" data-rp="${i}" aria-label="Quitar ${esc(p)}">✕</button></span>`).join('')||'<p class="muted">Añade al menos dos personas.</p>';
 $('ep').innerHTML=g.p.map(p=>`<option>${esc(p)}</option>`).join('');$('ew').innerHTML=g.p.map(p=>`<label><input type="checkbox" value="${esc(p)}" checked>${esc(p)}</label>`).join('');
 $('ef').querySelector('button').disabled=g.p.length<2;
 const {b,t}=settle(),tot=g.e.reduce((a,e)=>a+e.a,0);
 $('res').innerHTML=!g.e.length?'<p class="empty">Aquí verás quién paga a quién.</p>':t.length?t.map(([a,c,m])=>`<div class="pay">💸 <span><b>${esc(a)}</b> paga <b>${eur(m)}</b> a <b>${esc(c)}</b></span></div>`).join(''):'<div class="pay">✅ Estáis en paz</div>';
 $('bal').innerHTML=g.e.length?`<div class="stat"><b>${eur(tot)}</b><small>gasto total</small></div>`+g.p.map(p=>`<div class="stat"><b style="color:${b[p]>=0?'var(--acc)':'#c0392b'}">${b[p]>=0?'+':''}${eur(b[p])}</b><small>${esc(p)}</small></div>`).join(''):'';
 $('el').innerHTML=g.e.map((e,i)=>`<div class="exp"><span><b>${esc(e.d)}</b> · ${eur(e.a)}<br><small class="muted">Pagó ${esc(e.p)} · entre ${e.w.length===g.p.length?'todos':e.w.map(esc).join(', ')}</small></span><button class="x" data-re="${i}" aria-label="Borrar gasto">✕</button></div>`).join('')||'<p class="empty">Sin gastos todavía</p>';
 document.querySelectorAll('[data-rp]').forEach(x=>x.onclick=()=>{const p=g.p[x.dataset.rp];if(g.e.some(e=>e.p===p||e.w.includes(p))&&!confirm(p+' tiene gastos. ¿Quitarlo y borrar sus gastos?'))return;g.e=g.e.filter(e=>e.p!==p).map(e=>({...e,w:e.w.filter(w=>w!==p)}));g.p.splice(x.dataset.rp,1);save();draw()});
 document.querySelectorAll('[data-re]').forEach(x=>x.onclick=()=>{g.e.splice(x.dataset.re,1);save();draw()})}
$('pf').onsubmit=e=>{e.preventDefault();const n=$('pn').value.trim();if(n&&!g.p.includes(n)){g.p.push(n);save();draw()}$('pn').value='';$('pn').focus()};
$('ef').onsubmit=e=>{e.preventDefault();const w=[...$('ew').querySelectorAll('input:checked')].map(x=>x.value);if(!w.length)return toast('Marca al menos una persona');g.e.push({d:$('ed').value.trim(),a:+$('ea').value,p:$('ep').value,w});$('ed').value='';$('ea').value='';save();draw()};
$('rs').onclick=()=>{if(confirm('¿Borrar personas y gastos?')){g={p:[],e:[]};save();draw()}};
$('sh').onclick=()=>{const {t}=settle();share('Cuentas claras 🤝\n'+(t.length?t.map(([a,c,m])=>`• ${a} → ${c}: ${eur(m)}`).join('\n'):'Estamos en paz')+'\nCalculado con')};
draw();""",
faq=[("¿Cómo se calcula quién debe a quién?","Se suma lo que ha pagado cada persona y lo que le corresponde pagar. Después se emparejan a quienes deben con quienes han puesto de más para que haya el menor número de transferencias posible."),
("¿Puedo repartir un gasto solo entre algunas personas?","Sí. Al añadir un gasto, desmarca a quien no participó. Por ejemplo, si alguien no fue a una cena."),
("¿Se guarda el grupo?","Sí, en tu navegador, para que puedas ir añadiendo gastos durante todo el viaje. Comparte el resumen con el grupo cuando terminéis.")]))

# ---------------------------------------------------------------- Porcentajes e IVA
TOOLS.append(dict(
slug="calculadora-porcentajes", sec="dinero", emoji="➗", name="Porcentajes e IVA", short="IVA, descuentos y porcentajes sin errores.", cat="FinanceApplication",
title="Calculadora de IVA, descuentos y porcentajes online | Añadir o quitar IVA",
desc="Añade o quita el IVA (21 %, 10 %, 4 %), calcula descuentos, el porcentaje de una cantidad y cuánto ha subido o bajado un precio. Rápido, gratis y con explicación.",
h1="Calculadora de IVA, descuentos y porcentajes",
lead="Las cuentas de porcentajes que haces cada semana, con el resultado explicado para que no haya dudas.",
css=r""".res{font-size:26px;font-weight:800;color:var(--acc);margin-top:10px}.ex{font-size:14px;color:var(--mute)}""",
body=r"""<div class="cols">
<section class="card stack"><h2>🧾 IVA</h2><div class="row"><input type="number" id="ia" value="100" step="0.01" aria-label="Importe"><select id="ir" aria-label="Tipo de IVA" style="max-width:120px"><option value="21">21 %</option><option value="10">10 %</option><option value="4">4 %</option></select></div>
<div class="chips" role="group" aria-label="Operación"><button class="chip" data-iv="add" aria-pressed="true">Añadir IVA</button><button class="chip" data-iv="rem" aria-pressed="false">Quitar IVA</button></div><div class="res" id="ir1"></div><div class="ex" id="ie"></div></section>
<section class="card stack"><h2>🏷️ Descuento</h2><div class="row"><input type="number" id="da" value="59.99" step="0.01" aria-label="Precio"><input type="number" id="dp" value="30" aria-label="Descuento %" style="max-width:100px"><span>%</span></div><label class="row" style="font-weight:500"><input type="checkbox" id="d2" style="width:18px;height:18px">Segundo descuento encadenado de <input type="number" id="dp2" value="10" style="max-width:80px"> %</label><div class="res" id="dr"></div><div class="ex" id="de"></div></section>
<section class="card stack"><h2>% de una cantidad</h2><div class="row"><span>El</span><input type="number" id="pa" value="15" style="max-width:100px" aria-label="Porcentaje"><span>% de</span><input type="number" id="pb" value="250" aria-label="Cantidad"></div><div class="res" id="pr"></div>
<div class="row" style="margin-top:8px"><input type="number" id="qa" value="45" aria-label="Parte"><span>¿qué % es de</span><input type="number" id="qb" value="180" aria-label="Total"></div><div class="res" id="qr"></div></section>
<section class="card stack"><h2>📈 Subida o bajada</h2><div class="row"><label style="flex:1">Antes<input type="number" id="va" value="1.20" step="0.01"></label><label style="flex:1">Ahora<input type="number" id="vb" value="1.45" step="0.01"></label></div><div class="res" id="vr"></div><div class="ex" id="ve"></div></section>
</div>""",
js=r"""let iv='add';document.querySelectorAll('[data-iv]').forEach(b=>b.onclick=()=>{iv=b.dataset.iv;document.querySelectorAll('[data-iv]').forEach(x=>x.setAttribute('aria-pressed',x===b));upd()});
const v=id=>+$(id).value||0,p=(n,d=2)=>n.toLocaleString('es-ES',{maximumFractionDigits:d});
function upd(){const a=v('ia'),r=v('ir');
 if(iv==='add'){const t=a*(1+r/100);$('ir1').textContent=eur(t);$('ie').textContent=`Base ${eur(a)} + IVA ${r} % (${eur(t-a)}) = ${eur(t)}`}
 else{const b=a/(1+r/100);$('ir1').textContent=eur(b)+' sin IVA';$('ie').textContent=`${eur(a)} ÷ ${1+r/100} = ${eur(b)} de base. El IVA era ${eur(a-b)}`}
 let pr=v('da')*(1-v('dp')/100);if($('d2').checked)pr*=1-v('dp2')/100;const sv=v('da')-pr;
 $('dr').textContent=eur(pr);$('de').textContent=`Ahorras ${eur(sv)} (${p(v('da')?sv/v('da')*100:0,1)} % en total)`+($('d2').checked?'. Ojo: dos descuentos encadenados no se suman.':'');
 $('pr').textContent=p(v('pa')*v('pb')/100);$('qr').textContent=v('qb')?p(v('qa')/v('qb')*100)+' %':'—';
 const c=v('va')?(v('vb')-v('va'))/v('va')*100:0;$('vr').textContent=(c>0?'+':'')+p(c)+' %';$('vr').style.color=c>0?'#c0392b':'var(--acc)';$('ve').textContent=`${c>=0?'Ha subido':'Ha bajado'} ${p(Math.abs(v('vb')-v('va')))} (de ${p(v('va'))} a ${p(v('vb'))})`}
document.querySelectorAll('input,select').forEach(i=>i.addEventListener('input',upd));upd();""",
faq=[("¿Cómo se quita el IVA de un precio?","Se divide el precio final entre 1 más el tipo de IVA. Con el 21 %: precio ÷ 1,21. Restar el 21 % al total es un error habitual y da un resultado más bajo del real."),
("¿Qué tipos de IVA hay en España?","El general del 21 %, el reducido del 10 % (por ejemplo, hostelería o transporte) y el superreducido del 4 % (por ejemplo, pan, leche, libros o medicamentos)."),
("¿Un 30 % y luego un 10 % es un 40 % de descuento?","No. El segundo descuento se aplica sobre el precio ya rebajado, así que el total es un 37 %.")]))

# ---------------------------------------------------------------- Préstamos
TOOLS.append(dict(
slug="calculadora-prestamo", sec="dinero", emoji="🏦", name="Cuota de préstamo", short="Cuota mensual de hipoteca o préstamo e intereses.", cat="FinanceApplication",
title="Calculadora de cuota de préstamo e hipoteca: cuánto pagarás al mes",
desc="Calcula la cuota mensual de tu hipoteca, préstamo personal o del coche, el total de intereses y el cuadro de amortización año a año. Gratis y con sistema francés.",
h1="Calculadora de cuota de préstamo e hipoteca",
lead="Importe, interés y plazo. Te decimos cuánto pagarás al mes y, sobre todo, cuánto pagarás de más en intereses.",
css=r"""table{width:100%;border-collapse:collapse;font-size:14px;font-variant-numeric:tabular-nums}th,td{padding:7px 6px;text-align:right;border-bottom:1px solid var(--line)}th:first-child,td:first-child{text-align:left}
.split{display:flex;height:16px;border-radius:9px;overflow:hidden;margin:12px 0 6px}.split i{background:var(--acc)}.split s{background:#e6a23c}
.tbl{max-height:360px;overflow:auto}""",
body=r"""<div class="cols">
<section class="card stack"><label>Importe del préstamo<input type="number" id="c" value="150000" step="1000" min="0"></label><label>Interés anual (TIN, %)<input type="number" id="i" value="3" step="0.05" min="0"></label>
<div class="row"><label style="flex:1">Plazo<input type="number" id="n" value="25" min="1"></label><label style="flex:1">&nbsp;<select id="u"><option value="12">años</option><option value="1">meses</option></select></label></div>
<div class="chips" role="group" aria-label="Ejemplos"><button class="chip" data-x="150000,3,25,12">Hipoteca</button><button class="chip" data-x="20000,6.5,7,12">Coche</button><button class="chip" data-x="6000,8,36,1">Personal</button></div></section>
<section class="card" aria-live="polite"><span class="muted">Cuota mensual</span><div class="big" id="q">0 €</div>
<div class="split" aria-hidden="true"><i id="sc"></i><s id="si"></s></div><p class="muted" style="font-size:14px"><span style="color:var(--acc)">■</span> Capital <span style="color:#e6a23c">■</span> Intereses</p>
<div class="stats" style="margin-top:10px"><div class="stat"><b id="ti">0</b><small>total de intereses</small></div><div class="stat"><b id="tt">0</b><small>pagarás en total</small></div></div></section></div>
<section class="card" style="margin-top:14px"><h2>Cuadro de amortización por años</h2><div class="tbl"><table><thead><tr><th>Año</th><th>Pagado</th><th>Intereses</th><th>Capital</th><th>Pendiente</th></tr></thead><tbody id="tb"></tbody></table></div></section>""",
js=r"""function upd(){const C=+$('c').value||0,r=(+$('i').value||0)/1200,n=Math.max(1,Math.round((+$('n').value||1)*+$('u').value));
 const q=r?C*r/(1-Math.pow(1+r,-n)):C/n,tot=q*n,int=tot-C;$('q').textContent=eur(q);$('ti').textContent=eur(int,0);$('tt').textContent=eur(tot,0);
 $('sc').style.width=(tot?C/tot*100:0)+'%';$('si').style.width=(tot?int/tot*100:0)+'%';
 let s=C,rows='',y={p:0,i:0,k:0};for(let m=1;m<=n;m++){const im=s*r,k=q-im;s=Math.max(0,s-k);y.p+=q;y.i+=im;y.k+=k;if(m%12===0||m===n){rows+=`<tr><td>${Math.ceil(m/12)}</td><td>${eur(y.p,0)}</td><td>${eur(y.i,0)}</td><td>${eur(y.k,0)}</td><td>${eur(s,0)}</td></tr>`;y={p:0,i:0,k:0}}}
 $('tb').innerHTML=rows}
document.querySelectorAll('[data-x]').forEach(b=>b.onclick=()=>{const [c,i,n,u]=b.dataset.x.split(',');$('c').value=c;$('i').value=i;$('n').value=n;$('u').value=u;upd()});
document.querySelectorAll('input,select').forEach(x=>x.addEventListener('input',upd));upd();""",
faq=[("¿Cómo se calcula la cuota de un préstamo?","Con el sistema de amortización francés, el más usado en España: la cuota es igual todos los meses, pero al principio pagas sobre todo intereses y al final sobre todo capital."),
("¿Qué diferencia hay entre TIN y TAE?","El TIN es el interés puro que se aplica al dinero prestado y es el que se usa para calcular la cuota. La TAE incluye además comisiones y gastos, y sirve para comparar ofertas."),
("¿Es exacta la cuota?","Es una estimación con interés fijo. Las hipotecas variables cambian con el euríbor y el banco puede añadir seguros o comisiones. Confirma siempre la oferta vinculante.")]))
