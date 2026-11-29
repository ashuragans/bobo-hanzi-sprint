// Progress sync for Bobo Hanzi Sprint (a Vercel Function, no dependencies).
// One JSON document per sync id, kept in Upstash Redis: connect it once in Vercel → Storage → Upstash for Redis (free),
// which sets KV_REST_API_URL / KV_REST_API_TOKEN (or UPSTASH_REDIS_REST_URL / UPSTASH_REDIS_REST_TOKEN) on the project.
// A custom prefix chosen when connecting (MY_KV_REST_API_URL…) works too.
// The browser sends sha256('bobo-sync-v1:' + sync code) as the id, never the code itself.
//   GET    /api/sync?id=<64 hex>               → 200 {t, data} · 200 {none: true} when nothing is stored yet
//   PUT    /api/sync?id=<64 hex>  {t, data, force?} → 200 {ok, t} · 200 {newer: {t, data}} when the stored copy is newer (unless force)
// (expected outcomes answer 200, so browsers don't log them as failed requests)
//   DELETE /api/sync?id=<64 hex>               → 200 {ok}
// 503 {error:'not_configured'} until the database is connected. Newest copy wins (t = the learner's S.updatedAt).
const ENV = process.env;
const anyEnv = re => { const k = Object.keys(ENV).sort().find(k => re.test(k) && ENV[k]); return k ? ENV[k] : ''; };
const STORE = ENV.KV_REST_API_URL || ENV.UPSTASH_REDIS_REST_URL || anyEnv(/(^|_)KV_REST_API_URL$/) || anyEnv(/(^|_)REDIS_REST_URL$/);
const TOKEN = ENV.KV_REST_API_TOKEN || ENV.UPSTASH_REDIS_REST_TOKEN || anyEnv(/(^|_)KV_REST_API_TOKEN$/) || anyEnv(/(^|_)REDIS_REST_TOKEN$/);
const MAX_BYTES = 900 * 1024;               // a year of heavy use is ~200 KB
const KEEP_SECONDS = 400 * 24 * 3600;       // a copy nobody touches for 400 days is dropped

async function redis(cmd) {
  const r = await fetch(STORE, { method: 'POST', headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify(cmd) });
  if (!r.ok) throw new Error('store ' + r.status);
  return (await r.json()).result;
}
const send = (res, code, obj) => { res.statusCode = code; res.setHeader('Content-Type', 'application/json'); res.end(typeof obj === 'string' ? obj : JSON.stringify(obj)); };

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (!STORE || !TOKEN) return send(res, 503, { error: 'not_configured' });
  const id = String((req.query && req.query.id) || new URL(req.url, 'http://x').searchParams.get('id') || '');
  if (!/^[0-9a-f]{64}$/.test(id)) return send(res, 400, { error: 'bad_id' });
  const key = 'bobo:sync:' + id;
  try {
    if (req.method === 'GET') {
      const v = await redis(['GET', key]);
      return v ? send(res, 200, v) : send(res, 200, { none: true });
    }
    if (req.method === 'PUT' || req.method === 'POST') {
      let body = req.body;
      if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = null; } }
      if (!body || typeof body.data !== 'object' || body.data === null || typeof body.t !== 'number') return send(res, 400, { error: 'bad_body' });
      const doc = JSON.stringify({ t: body.t, data: body.data });
      if (doc.length > MAX_BYTES) return send(res, 413, { error: 'too_big' });
      if (!body.force) { // keep the newest copy: a device that was offline must not overwrite newer progress
        const old = await redis(['GET', key]);
        if (old) { let o = null; try { o = JSON.parse(old); } catch (e) {} if (o && (o.t || 0) > body.t) return send(res, 200, '{"newer":' + old + '}'); }
      }
      await redis(['SET', key, doc, 'EX', KEEP_SECONDS]);
      return send(res, 200, { ok: true, t: body.t });
    }
    if (req.method === 'DELETE') { await redis(['DEL', key]); return send(res, 200, { ok: true }); }
    res.setHeader('Allow', 'GET, PUT, DELETE');
    return send(res, 405, { error: 'method' });
  } catch (e) {
    return send(res, 502, { error: 'store' });
  }
};
