// Utilidades compartidas
const $ = id => document.getElementById(id);
const store = {
  get(k, d) { try { const v = localStorage.getItem('u_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem('u_' + k, JSON.stringify(v)); } catch (e) {} }
};
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const num = (n, d = 2) => (+n || 0).toLocaleString('es-ES', { minimumFractionDigits: d, maximumFractionDigits: d });
const eur = (n, d = 2) => num(n, d) + ' €';
const today = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
function toast(t) {
  let el = document.querySelector('.toast');
  if (!el) { el = document.createElement('div'); el.className = 'toast'; el.setAttribute('role', 'status'); document.body.appendChild(el); }
  el.textContent = t; el.classList.add('on'); clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove('on'), 1800);
}
async function copy(t, msg) { try { await navigator.clipboard.writeText(t); toast(msg || 'Copiado'); } catch (e) { prompt('Copia el texto:', t); } }
async function share(text, title) {
  const url = location.href.split('#')[0];
  if (navigator.share) { try { await navigator.share({ title: title || document.title, text, url }); return; } catch (e) { return; } }
  copy(text + ' ' + url, 'Copiado. Pégalo donde quieras');
}
function beep(f = 880, ms = 250, times = 3) {
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    for (let i = 0; i < times; i++) {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.frequency.value = f; o.connect(g); g.connect(ctx.destination);
      const t = ctx.currentTime + i * (ms / 1000 + 0.15);
      g.gain.setValueAtTime(0.25, t); g.gain.exponentialRampToValueAtTime(0.001, t + ms / 1000);
      o.start(t); o.stop(t + ms / 1000);
    }
  } catch (e) {}
}
if ('serviceWorker' in navigator && location.protocol === 'https:') {
  addEventListener('load', () => navigator.serviceWorker.register(document.querySelector('meta[name=sw]')?.content || '../sw.js').catch(() => {}));
}
