"""Sync between devices, the app (install help, service worker) and the voice list.
1. api/sync.js against an in-memory stand-in for Upstash Redis: bad id, nothing stored, store, read, an older copy is refused
   (409) unless forced, newer copies win, delete, and 503 when the database is not connected.
2. Two devices (two browser contexts) with a stand-in for /api/sync: turn sync on, the other device joins with the code typed
   loosely, progress goes both ways, an out-of-date device gets the newer copy, a sync link (#sync=CODE) joins a third device,
   turning sync off, and the setup help when the database is missing. The Save tab at 320, 390 and 1366 px (no overlaps).
3. The voice list keeps each voice once (iPhones list some twice) and best first; the service worker file is valid.
Fails on page errors, console errors or overlapping elements."""
import asyncio, json, os, re, subprocess
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def load(name):
    ns = {'__file__': os.path.join(HERE, name)}
    exec(re.sub(r'^asyncio\.run\(main\(\)\)\s*$', '', open(os.path.join(HERE, name), encoding='utf-8').read(), flags=re.M), ns)
    return ns
tg, ta = load('test_game.py'), load('test_adaptive.py')
SHOTS = os.path.join(HERE, 'shots', 'sync'); os.makedirs(SHOTS, exist_ok=True)
_qr = os.path.join(ROOT, 'node_modules', 'qrcode-generator', 'qrcode.js')
QR = open(_qr, encoding='utf-8').read() if os.path.exists(_qr) else None
errors, notes = [], []

API_CHECK = r"""
const path = process.argv[1];
const db = new Map();
global.fetch = async (url, opt) => {
  if (opt.headers.Authorization !== 'Bearer secret') return { ok: false, status: 401 };
  const [cmd, key, val] = JSON.parse(opt.body); let result = null;
  if (cmd === 'GET') result = db.has(key) ? db.get(key) : null; else if (cmd === 'SET') { db.set(key, val); result = 'OK'; } else if (cmd === 'DEL') result = db.delete(key) ? 1 : 0;
  return { ok: true, status: 200, json: async () => ({ result }) };
};
const call = (h, method, id, body) => new Promise(r => { const res = { statusCode: 0, h: {}, setHeader(k, v) { this.h[k] = v; }, end(b) { r({ status: this.statusCode, body: b ? JSON.parse(b) : null, cache: this.h['Cache-Control'] }); } };
  h({ method, query: { id }, url: '/api/sync?id=' + id, body }, res); });
(async () => {
  const id = 'a'.repeat(64), out = {};
  process.env.KV_REST_API_URL = ''; process.env.UPSTASH_REDIS_REST_URL = '';
  const off = require(path); out.notConfigured = (await call(off, 'GET', id)).status === 503;
  delete require.cache[require.resolve(path)];
  process.env.KV_REST_API_URL = 'https://redis.test'; process.env.KV_REST_API_TOKEN = 'secret';
  const h = require(path);
  out.badId = (await call(h, 'GET', 'nothex')).status === 400;
  const none = await call(h, 'GET', id); out.none = none.status === 200 && none.body.none === true && none.cache === 'no-store';
  out.put = (await call(h, 'PUT', id, { t: 10, data: { xp: 1 } })).status === 200;
  let g = await call(h, 'GET', id); out.get = g.status === 200 && g.body.t === 10 && g.body.data.xp === 1;
  const old = await call(h, 'PUT', id, { t: 5, data: { xp: 0 } }); out.olderRefused = old.status === 200 && old.body.newer.t === 10 && old.body.newer.data.xp === 1;
  out.forced = (await call(h, 'PUT', id, { t: 5, data: { xp: 0 }, force: true })).status === 200;
  out.stringBody = (await call(h, 'PUT', id, JSON.stringify({ t: 20, data: { xp: 2 } }))).status === 200;
  g = await call(h, 'GET', id); out.newest = g.body.t === 20 && g.body.data.xp === 2;
  out.badBody = (await call(h, 'PUT', id, { data: {} })).status === 400;
  out.tooBig = (await call(h, 'PUT', id, { t: 30, data: { x: 'y'.repeat(1000000) } })).status === 413;
  out.del = (await call(h, 'DELETE', id)).status === 200 && (await call(h, 'GET', id)).body.none === true;
  out.method = (await call(h, 'PATCH', id)).status === 405;
  delete require.cache[require.resolve(path)]; // a custom prefix chosen when the database was connected
  process.env.KV_REST_API_URL = ''; process.env.KV_REST_API_TOKEN = ''; process.env.BOBO_KV_REST_API_URL = 'https://redis.test'; process.env.BOBO_KV_REST_API_TOKEN = 'secret';
  process.env.BOBO_KV_REST_API_READ_ONLY_TOKEN = 'readonly';
  const hp = require(path); out.prefixed = (await call(hp, 'PUT', id, { t: 40, data: { xp: 4 } })).status === 200 && (await call(hp, 'GET', id)).body.t === 40;
  console.log(JSON.stringify(out));
})();
"""

class Server:  # what /api/sync does, for the browser tests
    def __init__(self): self.db, self.down = {}, False
    async def handle(self, route):
        req = route.request
        if self.down: return await route.fulfill(status=503, content_type='application/json', body='{"error":"not_configured"}')
        m = re.search(r'id=([0-9a-f]{64})', req.url)
        if not m: return await route.fulfill(status=400, content_type='application/json', body='{"error":"bad_id"}')
        key = m.group(1)
        if req.method == 'GET':
            return await route.fulfill(status=200, content_type='application/json', body=self.db[key] if key in self.db else '{"none":true}')
        if req.method in ('PUT', 'POST'):
            b = json.loads(req.post_data or '{}')
            old = json.loads(self.db[key]) if key in self.db else None
            if old and not b.get('force') and old['t'] > b['t']: return await route.fulfill(status=200, content_type='application/json', body='{"newer":' + self.db[key] + '}')
            self.db[key] = json.dumps({'t': b['t'], 'data': b['data']}, ensure_ascii=False)
            return await route.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 't': b['t']}))
        if req.method == 'DELETE': self.db.pop(key, None); return await route.fulfill(status=200, content_type='application/json', body='{"ok":true}')
        await route.fulfill(status=405, body='')

async def check(p, tag):
    if await p.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1"):
        errors.append(f'{tag} horizontal overflow')
    o = await p.evaluate(ta['OVERLAP_JS'])
    if o: errors.append(f'{tag} overlaps: {o}')

async def device(b, srv, w, h, scheme, name, hash_=''):
    ctx = await b.new_context(viewport={'width': w, 'height': h}, color_scheme=scheme)
    p = await ctx.new_page(); p.set_default_timeout(8000)
    p.on('pageerror', lambda e: errors.append(f'pageerror {name}: {e}'))
    p.on('console', lambda m: errors.append(f'console {name}: {m.text}') if m.type == 'error' and 'fonts' not in m.text and 'ERR_FAILED' not in m.text and not (name == 'nosetup' and '503' in m.text) else None)
    await p.route('**/*', tg['route'])
    async def qr(r):
        if QR: await r.fulfill(status=200, content_type='application/javascript', body=QR)
        else: await r.abort()
    await p.route('**/qrcode-generator@*/**', qr)
    await p.route('**/api/sync**', srv.handle)
    await p.goto(tg['URL'] + hash_); await p.wait_for_timeout(1500)
    await tg['clear_modals'](p)
    return ctx, p

async def save_tab(p):
    await tg['clear_modals'](p); await p.evaluate("go('me', { tab: 'save' })"); await p.wait_for_timeout(400); await tg['clear_modals'](p)

async def main():
    # 1) the server function
    r = subprocess.run(['node', '-e', API_CHECK, os.path.join(ROOT, 'api', 'sync.js')], capture_output=True, text=True)
    try:
        api = json.loads(r.stdout.strip().splitlines()[-1])
        bad = [k for k, v in api.items() if not v]
        if bad: errors.append(f'api/sync.js: {bad}')
        notes.append(f'api/sync.js: {len(api) - len(bad)}/{len(api)} checks')
    except Exception: errors.append(f'api/sync.js check did not run: {r.stdout[-300:]} {r.stderr[-300:]}')
    for f in ['public/sw.js', 'api/sync.js']:
        r = subprocess.run(['node', '--check', os.path.join(ROOT, f)], capture_output=True, text=True)
        if r.returncode: errors.append(f'{f} syntax: {r.stderr[:200]}')

    async with async_playwright() as pw:
        b = await pw.chromium.launch(); srv = Server()
        # 2) two devices
        ca, A = await device(b, srv, 390, 844, 'dark', 'phone')
        cb, B = await device(b, srv, 1366, 900, 'light', 'laptop')
        await A.evaluate("S.xp = 321; S.pearls = 77; save()")
        await save_tab(A)
        if not await A.locator('#syOn').count(): errors.append('phone: no Turn on sync button')
        await check(A, '[phone] Save tab'); await A.screenshot(path=f'{SHOTS}/save_off_390.png')
        await A.locator('#syOn').click(); await A.wait_for_timeout(900)
        code = (await A.locator('#syCode').inner_text()).strip() if await A.locator('#syCode').count() else ''
        if not re.fullmatch(r'BOBO(-[2-9A-HJKMNP-Z]{4}){4}', code): errors.append(f'phone: bad sync code {code!r}')
        if len(srv.db) != 1: errors.append(f'phone: progress not stored ({len(srv.db)} docs)')
        await A.wait_for_timeout(600)
        if QR and not await A.locator('#syQR svg').count(): errors.append('phone: no QR code')
        await check(A, '[phone] sync on'); await A.screenshot(path=f'{SHOTS}/save_on_390.png', full_page=True)
        stored = json.dumps(srv.db)
        if code in stored: errors.append('the sync code itself reached the server')

        await save_tab(B)
        await B.locator('#syHave').click(); await B.locator('#syIn').fill(code.lower().replace('-', ' ').replace('bobo', 'bobo-'))
        await B.locator('#syJoin').click(); await B.wait_for_timeout(1200); await tg['clear_modals'](B)
        r = await B.evaluate("({ xp: S.xp, pearls: S.pearls, on: !!SY.id, code: SY.code })")
        if r != {'xp': 321, 'pearls': 77, 'on': True, 'code': code}: errors.append(f'laptop did not get the phone\'s progress: {r}')
        await check(B, '[laptop] sync on'); await B.screenshot(path=f'{SHOTS}/save_on_1366.png')

        await B.evaluate("S.xp = 400; save()"); await B.wait_for_timeout(2600)  # pushed 2 s after the save
        await A.evaluate("syPull()"); await A.wait_for_timeout(700)               # what happens when the phone comes back to the front
        if await A.evaluate("S.xp") != 400: errors.append('phone did not get the laptop\'s newer progress')
        # an out-of-date copy never overwrites newer progress
        await A.evaluate("S.xp = 5; S.updatedAt = 1000; saveLocal(); syPushNow()"); await A.wait_for_timeout(700)
        if await A.evaluate("S.xp") != 400 or json.loads(list(srv.db.values())[0])['data']['xp'] != 400: errors.append('an older copy overwrote newer progress')
        # a newer copy that arrives during a session waits for it to end
        await B.evaluate("S.xp = 450; save()"); await B.wait_for_timeout(2600)
        await A.evaluate("runQuiz({ title: 't', qs: [qFromDrill(DRILLS[0])], back: () => go('learn') })"); await A.wait_for_timeout(300)
        await A.evaluate("syPull()"); await A.wait_for_timeout(600)
        mid = await A.evaluate("[S.xp, !!SY.pending]")
        await A.evaluate("go('learn')"); await A.wait_for_timeout(2200)
        if mid != [400, True] or await A.evaluate("S.xp") != 450: errors.append(f'newer progress during a session: {mid} then {await A.evaluate("S.xp")}')

        # a sync link opened on a third device
        cc, C = await device(b, srv, 320, 700, 'light', 'link', '#sync=' + code)
        r = await C.evaluate("({ xp: S.xp, on: !!SY.id, hash: location.hash })")
        if r['xp'] != 450 or not r['on'] or 'sync=' in r['hash']: errors.append(f'sync link: {r}')
        await save_tab(C); await check(C, '[320] sync on'); await C.screenshot(path=f'{SHOTS}/save_on_320.png', full_page=True)
        # turning it off on one device
        await C.locator('#syOff').click(); await C.locator('.modal [data-mb="0"]').click(); await C.wait_for_timeout(500)
        if await C.evaluate("!!SY.id || localStorage.getItem('hanzi-sprint-sync') !== null"): errors.append('turning sync off left it on')
        # a device that already has progress is asked which copy to keep
        await C.evaluate("S.xp = 9; S.cards['x'] = { b: 1 }; save()"); await save_tab(C)
        await C.locator('#syHave').click(); await C.locator('#syIn').fill(code); await C.locator('#syJoin').click(); await C.wait_for_timeout(800)
        if 'Which progress' not in (await C.locator('.modal').inner_text() if await C.locator('.modal').count() else ''): errors.append('no choice between the two copies')
        else:
            await C.locator('.modal [data-mb="1"]').click(); await C.wait_for_timeout(900)  # keep this device's
            if await C.evaluate("S.xp") != 9 or json.loads(list(srv.db.values())[0])['data']['xp'] != 9: errors.append('keeping this device\'s progress did not make it the synced one')

        # the database is not connected yet: setup help, nothing breaks
        srv.down = True
        cd, D = await device(b, srv, 390, 844, 'light', 'nosetup')
        await save_tab(D); await D.locator('#syOn').click(); await D.wait_for_timeout(900); await tg['clear_modals'](D)
        if await D.evaluate("!!SY.id") or not await D.locator('.sync-card details.vhelp').count(): errors.append('no setup help when the sync database is missing')
        await check(D, '[390] sync setup help'); await D.screenshot(path=f'{SHOTS}/save_setup_390.png', full_page=True)
        await D.evaluate("S.xp = 3; save()"); await D.wait_for_timeout(500)

        # 3) the app card and the voice list
        r = await A.evaluate("""(() => { const V = (name, voiceURI, lang) => ({ name, voiceURI, lang });
          const vs = [V('Meijia', 'com.apple.voice.compact.zh-TW.Meijia', 'zh-TW'), V('Meijia', 'com.apple.voice.compact.zh-TW.Meijia', 'zh-TW'),
            V('Tingting', 'com.apple.voice.compact.zh-CN.Tingting', 'zh-CN'), V('Tingting', 'com.apple.voice.compact.zh-CN.Tingting', 'zh_CN'),
            V('Meijia', 'com.apple.voice.enhanced.zh-TW.Meijia', 'zh-TW'), V('Eddy (Chinese (Taiwan))', 'com.apple.eloquence.zh-TW.Eddy', 'zh-TW')];
          return rankVoices(vs).map(v => v.name + ' ' + voiceQuality(v)); })()""")
        if r != ['Meijia Enhanced', 'Tingting Basic', 'Eddy (Chinese (Taiwan)) Basic']: errors.append(f'voice list: {r}')
        if not await B.evaluate("!!document.querySelector('#appInstall, #appHow')"): errors.append('laptop: no install help')
        for c in (ca, cb, cc, cd): await c.close()
        await b.close()
    for n in notes: print(n)
    if errors:
        print('FAIL'); [print(' -', e) for e in errors]; raise SystemExit(1)
    print('sync tests OK')

asyncio.run(main())
