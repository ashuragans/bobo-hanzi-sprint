/* ============================================================ SYNC + APP
   Sync: progress follows the learner between devices through /api/sync (api/sync.js on Vercel, Upstash Redis).
   One device turns sync on and gets a sync code (BOBO-XXXX-XXXX-XXXX-XXXX); the other types it in, scans its QR code or opens
   its link (/#sync=CODE). The server only sees sha256(code). The newest copy wins (S.updatedAt): the page pulls when it opens
   or comes back to the front, pushes 2 s after every save() and at once when it is hidden. A newer copy that arrives during a
   session waits until the session ends. The sync code lives in its own localStorage key (SYNC_KEY), never in S or a backup.
   Not used inside claude.ai (window.claude has its own cloud sync, app1).
   App: public/sw.js (offline, registered here on https), install help on Me → Save (iPhone Safari: Share → Add to Home Screen;
   Chrome / Edge: the install prompt), and a one-time tip on iPhone. On iPhone the Home Screen app keeps its own storage,
   separate from Safari, so sync is how the two stay the same. */
const SYNC_KEY = 'hanzi-sprint-sync';
const SY_HASH = location.hash; // read before init() replaces the address with #learn
const SY = { code: '', id: '', t: 0, state: 'off', last: 0, timer: null, busy: false, pending: null };
try { const o = JSON.parse(localStorage.getItem(SYNC_KEY) || '{}'); if (o && o.id) Object.assign(SY, { code: o.code || '', id: o.id, t: o.t || 0 }); } catch (e) {}
SY.state = SY.id ? 'idle' : 'off';
const sySave = () => { try { if (SY.id) localStorage.setItem(SYNC_KEY, JSON.stringify({ code: SY.code, id: SY.id, t: SY.t })); else localStorage.removeItem(SYNC_KEY); } catch (e) {} };
const syOK = () => !window.claude && location.protocol !== 'file:' && !!(window.crypto && crypto.subtle && window.fetch);
const SY_ABC = '23456789ABCDEFGHJKMNPQRSTUVWXYZ'; // no 0/O, 1/I/L
function syNewCode() { const a = new Uint32Array(16); crypto.getRandomValues(a); return 'BOBO-' + [...a].map(x => SY_ABC[x % SY_ABC.length]).join('').match(/.{4}/g).join('-'); }
function syNorm(c) { // forgiving: lower case, spaces, missing dashes, BOBO or not
  let s = String(c || '').toUpperCase().replace(/[^0-9A-Z]/g, '');
  if (s.length === 20 && s.startsWith('BOBO')) s = s.slice(4);
  return s.length === 16 && [...s].every(ch => SY_ABC.includes(ch)) ? 'BOBO-' + s.match(/.{4}/g).join('-') : '';
}
async function syIdOf(code) { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('bobo-sync-v1:' + code)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join(''); }
const syURL = id => 'api/sync?id=' + id;
const syErr = r => Object.assign(new Error('sync ' + r.status), { setup: r.status === 503 });
async function syGet(id) {
  const r = await fetch(syURL(id), { cache: 'no-store' });
  if (!r.ok) throw syErr(r);
  const j = await r.json();
  return j && j.data ? j : null; // {none: true}: nothing stored yet
}
async function syPut(id, force, keepalive) {
  const body = JSON.stringify({ t: S.updatedAt || Date.now(), data: S, force: !!force });
  const r = await fetch(syURL(id), { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body, keepalive: !!keepalive && body.length < 60000 });
  if (!r.ok) throw syErr(r);
  const j = await r.json();
  return j && j.newer ? { newer: j.newer } : { ok: true };
}
function syAdopt(rem, quiet) { // the other device has newer progress: use it here
  if (!rem || !rem.data) return;
  if (RUN) { SY.pending = rem; return; } // never in the middle of a session
  S = normalize(JSON.parse(JSON.stringify(rem.data))); S.updatedAt = rem.t || S.updatedAt;
  saveLocal(); loadCustom(); pickVoice(); SY.t = S.updatedAt; sySave();
  renderAll(); hud(); if (!quiet) toast('Progress updated from your other device');
}
async function syPushNow(force, keepalive) {
  if (!SY.id) return;
  clearTimeout(SY.timer); SY.timer = null;
  try {
    const r = await syPut(SY.id, force, keepalive);
    if (r.newer) syAdopt(r.newer); else { SY.t = S.updatedAt; sySave(); }
    SY.state = 'on'; SY.last = Date.now();
  } catch (e) { SY.state = e.setup ? 'setup' : 'err'; }
  syChip();
}
async function syPull() {
  if (!SY.id || SY.busy) return;
  SY.busy = true;
  try {
    const rem = await syGet(SY.id);
    if (!rem) await syPushNow(true); // nothing stored yet (or it expired): store this copy
    else if ((rem.t || 0) > (S.updatedAt || 0)) syAdopt(rem);
    else if ((S.updatedAt || 0) > (rem.t || 0)) await syPushNow();
    if (SY.state !== 'setup' && SY.state !== 'err') SY.state = 'on';
    SY.last = Date.now();
  } catch (e) { SY.state = e.setup ? 'setup' : 'err'; }
  SY.busy = false; syChip();
}
function syncPush() { if (!SY.id) return; clearTimeout(SY.timer); SY.timer = setTimeout(() => syPushNow(), 2000); } // called by save() (app1)
setInterval(() => { // a newer copy that arrived during a session: use it now, unless this device has moved on since
  if (!SY.pending || RUN) return;
  const p = SY.pending; SY.pending = null;
  if ((S.updatedAt || 0) > (p.t || 0)) syPushNow(); else syAdopt(p);
}, 1500);
document.addEventListener('visibilitychange', () => {
  if (!SY.id) return;
  if (document.visibilityState === 'visible') syPull();
  else if (SY.timer) syPushNow(false, true);
});
window.addEventListener('pageshow', e => { if (e.persisted && SY.id) syPull(); });
window.addEventListener('online', () => { if (SY.id) syPull(); });

function syStateText() {
  const when = SY.last ? new Date(SY.last).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : '';
  return { on: `✓ Synced${when ? ' at ' + when : ''}. Your progress follows you to every device with this code.`, idle: 'Connecting…',
    err: 'Can\'t reach the sync server right now. Your progress is safe here and will sync when you\'re back online.',
    setup: 'Sync isn\'t set up on this website yet (see below).' }[SY.state] || '';
}
function syChip() { $$('[data-sync-state]').forEach(el => el.textContent = syStateText()); syncChip(); }
const SY_SETUP = `<details class="vhelp" open><summary>One-time setup for the website owner (2 minutes, free)</summary><ol class="small">
  <li>Open <b>vercel.com</b> → your project <b>bobo-hanzi-sprint</b> → <b>Storage</b>.</li>
  <li>Choose <b>Create Database</b> → <b>Upstash for Redis</b> → the <b>Free</b> plan → <b>Create</b>.</li>
  <li><b>Connect</b> it to the project (all environments), then <b>Deployments</b> → ⋯ → <b>Redeploy</b>.</li>
  <li>Come back here and tap <b>Turn on sync</b> again.</li></ol></details>`;

/* pairing */
async function syStart() { // this device creates the code and stores its progress
  const code = syNewCode(), id = await syIdOf(code);
  SY.code = code; SY.id = id; SY.state = 'idle';
  if (!S.updatedAt) { S.updatedAt = Date.now(); saveLocal(); }
  await syPushNow(true);
  if (SY.state === 'setup' || SY.state === 'err') { const st = SY.state; Object.assign(SY, { code: '', id: '', t: 0 }); sySave(); SY.state = st; return false; }
  sySave(); return true;
}
async function syJoin(raw) { // this device uses a code from the other one
  const code = syNorm(raw);
  if (!code) { toast('That code doesn\'t look right — it has 16 letters and numbers, like BOBO-7K2M-…'); return false; }
  const id = await syIdOf(code);
  let rem;
  try { rem = await syGet(id); } catch (e) { SY.state = e.setup ? 'setup' : 'err'; toast(e.setup ? 'Sync isn\'t set up on this website yet' : 'Can\'t reach the sync server — check your internet'); syChip(); return false; }
  if (!rem) { toast('No progress saved with that code yet. Check it, or turn sync on from the other device first.'); return false; }
  const mine = Object.keys(S.cards).length, theirs = Object.keys((rem.data && rem.data.cards) || {}).length;
  const use = () => { SY.code = code; SY.id = id; SY.state = 'on'; SY.last = Date.now(); sySave(); syAdopt(rem, true); toast('Sync is on — this device now has your progress'); go('me', { tab: 'save' }); };
  if (!mine || !S.updatedAt) { use(); return true; }
  modal(`<h2>Which progress do you want to keep?</h2><p class="muted">The synced progress has <b>${rem.data.xp || 0} XP</b> and <b>${theirs}</b> words practiced. This device has <b>${S.xp} XP</b> and <b>${mine}</b> words.</p><p class="small muted">The other one is replaced. You can copy a backup code first if you are not sure.</p>`,
    [['Use the synced progress', 'primary', () => { closeModal(); use(); }],
     ['Keep this device\'s', 'ghost', async () => { closeModal(); SY.code = code; SY.id = id; S.updatedAt = Date.now(); saveLocal(); await syPushNow(true); sySave(); toast('Sync is on — this device\'s progress is now the synced one'); go('me', { tab: 'save' }); }],
     ['Cancel', 'ghost', null]]);
  return true;
}
function syStop() { Object.assign(SY, { code: '', id: '', t: 0, state: 'off', pending: null }); clearTimeout(SY.timer); sySave(); syncChip(); }
function syLink() { return location.origin + location.pathname.replace(/index\.html$/, '') + '#sync=' + SY.code; }
function syQR(el) { // a QR code of the sync link, drawn by qrcode-generator (loaded only when needed)
  const draw = () => { try { const q = qrcode(0, 'M'); q.addData(syLink()); q.make(); el.innerHTML = q.createSvgTag({ cellSize: 4, margin: 3, scalable: true }); } catch (e) { el.hidden = true; } };
  if (window.qrcode) return draw();
  const s = document.createElement('script'); s.src = 'https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js'; s.onload = draw; s.onerror = () => { el.hidden = true; };
  document.head.appendChild(s);
}
function syFromHash(h) { // a sync link (#sync=CODE) opened on this device
  const m = /[#&]sync=([^&]+)/.exec(typeof h === 'string' ? h : location.hash);
  if (!m || !syOK()) return false;
  try { history.replaceState(null, '', location.pathname + '#me'); } catch (e) {}
  syJoin(decodeURIComponent(m[1])); return true;
}
window.addEventListener('hashchange', syFromHash);
setTimeout(() => { if (!syFromHash(SY_HASH) && SY.id && syOK()) syPull(); }, 700); // the usual pull when the page opens

/* the Me → Save cards */
function syncCardHTML() {
  if (!syOK()) return '';
  if (!SY.id) return `<div class="card stack sync-card"><h3>🔄 Sync your devices</h3>
    <p class="small">Use Bobo on your phone and your computer without thinking about saving: turn sync on here, enter the code on your other device, and your progress follows you.</p>
    <div class="row"><button class="btn3d sky" id="syOn">Turn on sync</button><button class="btn3d ghost" id="syHave">I have a sync code</button></div>
    <div class="stack" id="syJoinBox" hidden><input class="input nums" id="syIn" placeholder="BOBO-XXXX-XXXX-XXXX-XXXX" autocapitalize="characters" autocomplete="off" autocorrect="off" spellcheck="false" aria-label="Sync code"><button class="btn3d" id="syJoin">Connect this device</button></div>
    ${SY.state === 'setup' ? SY_SETUP : ''}</div>`;
  return `<div class="card stack sync-card"><h3>🔄 Sync is on</h3><p class="small" data-sync-state>${syStateText()}</p>
    <p class="small muted">On your other device open this website → 我的 Me → 存檔 Save → <b>I have a sync code</b>, and type this code, or scan the QR code with its camera.</p>
    <div class="sycode nums" id="syCode">${esc(SY.code)}</div><div class="syqr" id="syQR" role="img" aria-label="QR code with the sync link"></div>
    <div class="row"><button class="btn3d ghost sm" id="syCopy">Copy code</button><button class="btn3d ghost sm" id="syNow">Sync now</button><button class="btn3d ghost sm" id="syOff">Turn off here</button></div>
    ${SY.state === 'setup' ? SY_SETUP : ''}<p class="tiny faint">Keep the code private: anyone who has it can see and change your progress.</p></div>`;
}
let INSTALL_EVT = null;
window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); INSTALL_EVT = e; $$('#appInstall').forEach(b => b.hidden = false); $$('#appHow').forEach(b => b.hidden = true); });
const isStandalone = () => (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
const isIOS = () => /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
function appCardHTML() {
  if (window.claude) return '';
  if (isStandalone()) return `<div class="card stack"><h3>📱 You're using the app</h3><p class="small">Bobo opens full screen from your Home Screen and works offline.${isIOS() ? ' On iPhone the Home Screen app keeps its own progress, separate from Safari: turn on sync so they stay the same.' : ''}</p></div>`;
  if (isIOS()) return `<div class="card stack"><h3>📱 Put Bobo on your Home Screen</h3>
    <ol class="small appsteps"><li>Open this page in <b>Safari</b>.</li><li>Tap <b>Share</b> <span class="shareic" aria-hidden="true">⬆︎</span> (at the bottom, or top right on iPad).</li><li>Scroll down, tap <b>Add to Home Screen</b>, then <b>Add</b>.</li></ol>
    <p class="small muted">Bobo then opens full screen like an app and works offline. The Home Screen app keeps its own copy of your progress, so turn on sync first and type your sync code in the app once.</p></div>`;
  return `<div class="card stack"><h3>📱 Install Bobo as an app</h3><p class="small">An icon on your home screen or desktop, full screen, and it works offline.</p>
    <button class="btn3d sky" id="appInstall" ${INSTALL_EVT ? '' : 'hidden'}>Install the app</button>
    <p class="small muted" id="appHow" ${INSTALL_EVT ? 'hidden' : ''}>In Chrome or Edge: open the browser menu (⋮) and choose <b>Install app</b> or <b>Add to Home screen</b>.</p></div>`;
}
function bindSyncCards(T) {
  const q = id => $('#' + id, T);
  if (q('syOn')) q('syOn').onclick = async () => { q('syOn').disabled = true; const ok = await syStart(); if (ok) toast('Sync is on — now enter the code on your other device'); else toast(SY.state === 'setup' ? 'Sync isn\'t set up on this website yet' : 'Can\'t reach the sync server — check your internet'); go('me', { tab: 'save' }); };
  if (q('syHave')) q('syHave').onclick = () => { q('syJoinBox').hidden = false; q('syIn').focus(); };
  if (q('syJoin')) { q('syJoin').onclick = () => syJoin(q('syIn').value); q('syIn').onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); syJoin(q('syIn').value); } }; }
  if (q('syCopy')) q('syCopy').onclick = () => { try { navigator.clipboard.writeText(SY.code).then(() => toast('Sync code copied'), () => toast(SY.code)); } catch (e) { toast(SY.code); } };
  if (q('syNow')) q('syNow').onclick = async () => { await syPull(); toast(SY.state === 'on' ? 'Synced' : syStateText()); };
  if (q('syOff')) q('syOff').onclick = () => modal('<h2>Turn off sync on this device?</h2><p class="muted">Your progress stays here, but it stops following you. Your other device keeps syncing with the code.</p>',
    [['Turn off', 'primary', () => { closeModal(); syStop(); go('me', { tab: 'save' }); }], ['Cancel', 'ghost', null]]);
  if (q('syQR')) syQR(q('syQR'));
  if (q('appInstall')) q('appInstall').onclick = async () => { if (!INSTALL_EVT) return; INSTALL_EVT.prompt(); try { await INSTALL_EVT.userChoice; } catch (e) {} INSTALL_EVT = null; go('me', { tab: 'save' }); };
}
/* the service worker (offline), on the real website only (not in tests, not inside claude.ai) */
if ('serviceWorker' in navigator && location.protocol === 'https:' && !navigator.webdriver && !window.claude) {
  const reg = () => navigator.serviceWorker.register('sw.js').catch(() => {});
  if (document.readyState === 'complete') reg(); else window.addEventListener('load', reg);
}
/* once: tell iPhone learners in Safari that Bobo can live on the Home Screen */
setTimeout(() => { try { if (isIOS() && !isStandalone() && !window.claude && !S.ui.appTip && S.xp > 0) { S.ui.appTip = 1; saveLocal(); toast('Tip: put Bobo on your Home Screen like an app — 我的 Me → 存檔 Save shows how'); } } catch (e) {} }, 9000);
