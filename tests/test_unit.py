"""Unit tests in the teacher's new format (the Lessons 9–10 test): the redo of the real 9–10 test (listening rebuilt from the
paper's pictures, reading part exactly as written), a new Lessons 11–12 test (full and short), listening part 2 (one picture,
three spoken sentences), passages with sentence parts (one part does not fit), the Tests page cards, the learning-path test
nodes after Lessons 10 and 12, the new drills, the coach's question types and the mistake notebook.
Runs at 320 px (phone, light), 390 px (phone, dark) and 1366 px (desktop, dark); fails on page errors or overlapping elements."""
import asyncio, os, re
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name):
    ns = {'__file__': os.path.join(HERE, name)}
    exec(re.sub(r'^asyncio\.run\(main\(\)\)\s*$', '', open(os.path.join(HERE, name), encoding='utf-8').read(), flags=re.M), ns)
    return ns
tg, ta = load('test_game.py'), load('test_adaptive.py')
SHOTS = os.path.join(HERE, 'shots', 'unit'); os.makedirs(SHOTS, exist_ok=True)
errors, notes = [], []

async def check(p, tag):
    if await p.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1"):
        wide = await p.evaluate("""[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).slice(0,4).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right))""")
        errors.append(f'{tag} horizontal overflow: {wide}')
    o = await p.evaluate(ta['OVERLAP_JS'])
    if o: errors.append(f'{tag} overlaps: {o}')

async def drive(p, n=80):
    """tg['drive'], but a level-up pop-up that opens in the middle of a click is closed and the session carries on"""
    for _ in range(4):
        try: return await tg['drive'](p, True, n)
        except Exception as e:
            if 'Timeout' not in type(e).__name__: raise
            await tg['clear_modals'](p)
    return 'stuck', {}

PARTS = """(qs => ({ l1: qs.filter(q => q.cat === 'listen' && q.qtype !== 'listen2').length, l2: qs.filter(q => q.qtype === 'listen2').length,
  bank: qs.filter(q => q.kind === 'bank' && !q.clauses).length, clause: qs.filter(q => q.clauses).length, n: qs.length }))"""

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for w, h, scheme in [(320, 700, 'light'), (390, 844, 'dark'), (1366, 900, 'dark')]:
            tag = f'[{w} {scheme}]'
            ctx = await b.new_context(viewport={'width': w, 'height': h}, color_scheme=scheme)
            p = await ctx.new_page(); p.set_default_timeout(8000)
            p.on('pageerror', lambda e: errors.append(f'pageerror {w}: {e}'))
            p.on('console', lambda m: errors.append(f'console {w}: {m.text}') if m.type == 'error' and 'fonts' not in m.text and 'ERR_FAILED' not in m.text else None)
            await p.route('**/*', tg['route']); await p.goto(tg['URL']); await p.wait_for_timeout(800)
            await tg['clear_modals'](p)

            # 1) the tests are built the way the paper is
            r = await p.evaluate(f"({PARTS})(t910Test())")
            if r != {'l1': 10, 'l2': 11, 'bank': 3, 'clause': 2, 'n': 26}: errors.append(f'{tag} Lessons 9–10 redo parts: {r}')
            r = await p.evaluate("(() => { const qs = t910Test().filter(q => q.kind === 'bank'); return { first: qs[0].bank.slice(0, 3).join(''), third: qs[2].bank.length, extra: qs[3].bank.length - qs[3].ans.length, l2: t910Test().filter(q => q.qtype === 'listen2').slice(0, 3).map(q => q.opts[q.ans[0]]) }; })()")
            if r['first'] != '聰明功課找' or r['third'] != 14 or r['extra'] != 1: errors.append(f'{tag} the real test is not as on the paper: {r}')
            if '他的電話號碼是八六五一，零四二六。' not in r['l2']: errors.append(f'{tag} listening part 2 does not start like the paper: {r["l2"]}')
            r = await p.evaluate(f"({PARTS})(unitTest2(['L11', 'L12']))")
            if r['l1'] != 10 or r['l2'] != 10 or r['bank'] != 3 or r['clause'] != 2: errors.append(f'{tag} Lessons 11–12 test parts: {r}')
            r = await p.evaluate(f"({PARTS})(unitTest2(['L11', 'L12'], {{ short: true }}))")
            if r['l1'] != 5 or r['l2'] != 5 or r['bank'] != 2 or r['clause'] != 1: errors.append(f'{tag} short Lessons 11–12 test parts: {r}')
            r = await p.evaluate("""(() => { const bad = []; for (let i = 0; i < 6; i++) unitTest2(['L11', 'L12']).forEach(q => { const t = JSON.stringify([q.prompt, q.opts, q.optHTML, q.bank, q.explain]);
                if (/undefined|NaN|\\[object/.test(t)) bad.push(q.label); if (q.kind === 'bank' && q.ans.some(a => !a.every(x => q.bank.includes(x)))) bad.push('answer not in bank: ' + q.label); });
              const ls = UT.banks.concat(UT.clauses).filter(s => ['L11', 'L12'].includes(s.L)).length;
              return { bad: bad.slice(0, 5), ls, gens: ['L9', 'L10', 'L11', 'L12'].map(l => { try { for (let i = 0; i < 30; i++) { const q = lessonListen(l); if (!q || q.opts.length !== 3 || new Set(q.opts).size !== 3) return l + ' bad'; } return 'ok'; } catch (e) { return l + ' ' + e.message; } }) }; })()""")
            if r['bad']: errors.append(f'{tag} test questions that do not render: {r["bad"]}')
            if r['ls'] < 6: errors.append(f'{tag} too few Lessons 11–12 sets: {r["ls"]}')
            if r['gens'] != ['ok'] * 4: errors.append(f'{tag} lesson listening generators: {r["gens"]}')

            # 2) a session with each new part: listening part 2, a sentence-part passage and a book-dialogue bank
            await p.evaluate("runQuiz({ title: 'unit parts', qs: [qListen2(UT.listen2[0]), qBank(UT.clauses.find(c => c.id === 'u11p'), { shuffleBank: true }), qBank(UT.banks.find(b => b.id === 'u12b'), { shuffleBank: true })], back: () => go('test') })")
            await p.wait_for_timeout(500)
            await p.locator('.l2pic').wait_for()
            await p.screenshot(path=f'{SHOTS}/listen2_{w}.png'); await check(p, tag + ' listening part 2')
            if await p.locator('.opt .l2o').count() != 3: errors.append(f'{tag} listening part 2 has no play buttons')
            ans = await p.evaluate("RUN.cur.ans[0]")
            await p.locator(f'.opt[data-i="{ans}"]').click(); await p.locator('#cta').click(); await p.wait_for_timeout(300)
            if await p.locator('.l2x').count() != 3: errors.append(f'{tag} listening part 2 does not show the three sentences afterwards')
            await check(p, tag + ' listening part 2 answer')
            await p.locator('#cta').click(); await p.wait_for_timeout(300)
            if not await p.locator('.bankbar.clauses').count(): errors.append(f'{tag} sentence parts are not shown as a list')
            await p.screenshot(path=f'{SHOTS}/clause_{w}.png', full_page=True); await check(p, tag + ' sentence parts')
            await p.locator('.bcw .bpeek').first.click(); await p.wait_for_timeout(150)
            if await p.locator('.bchip.cl.h1 .bpy:visible').count() != 1: errors.append(f'{tag} peeking at a sentence part shows no pinyin')
            ans = await p.evaluate("RUN.cur.ans.map(a => RUN.cur.bank.indexOf(a[0]))")
            for k, bi in enumerate(ans):
                await p.locator(f'.blank[data-b="{k}"]').click(); await p.locator(f'.bchip[data-i="{bi}"]').click()
            await check(p, tag + ' sentence parts filled')
            await p.locator('#cta').click(); await p.wait_for_timeout(300)
            if await p.locator('.blank.right').count() != len(ans): errors.append(f'{tag} sentence parts marked wrong')
            await p.screenshot(path=f'{SHOTS}/clause_done_{w}.png', full_page=True); await check(p, tag + ' sentence parts done')
            await p.locator('#cta').click(); await p.wait_for_timeout(300)
            res, kinds = await drive(p, 30)
            if res != 'finish': errors.append(f'{tag} session did not finish: {res} {kinds}')
            await tg['clear_modals'](p)
            r = await p.evaluate("({ cl: S.qs.clause ? S.qs.clause[1] : 0, l2: S.qs.listen2 ? S.qs.listen2[1] : 0, qti: !!(QTI.clause && QTI.listen2 && TYPE_Q.clause() && TYPE_Q.listen2()) })")
            if r['cl'] < 5 or r['l2'] < 1 or not r['qti']: errors.append(f'{tag} answers not recorded by question type: {r}')
            r = await p.evaluate("(() => { const q = missQ('l2|' + UT.listen2[3].s[0]); return q ? q.qtype : null; })()")
            if r != 'listen2': errors.append(f'{tag} the mistake notebook cannot rebuild a listening part 2 question: {r}')

            # 3) the Tests page, the path and the drills
            await tg['clear_modals'](p); await p.evaluate("go('test')"); await p.wait_for_timeout(400); await tg['clear_modals'](p)
            for sel in ['#u1112_prac', '#u1112_exam', '#u1112_short', '#u910_redo', '#u910_new']:
                if not await p.locator(sel).count(): errors.append(f'{tag} Tests page has no {sel}')
            await check(p, tag + ' Tests page'); await p.screenshot(path=f'{SHOTS}/tests_{w}.png')
            await p.locator('#u1112_short').check(); await p.locator('#u1112_exam').click(); await p.wait_for_timeout(500)
            res, kinds = await drive(p, 60)
            if res != 'finish': errors.append(f'{tag} the Lessons 11–12 test did not finish: {res} {kinds}')
            await tg['clear_modals'](p)
            r = await p.evaluate("S.mocks.filter(m => m.type === 'u1112').length")
            if r < 1: errors.append(f'{tag} the Lessons 11–12 test result was not saved')
            r = await p.evaluate("({ nodes: NODES.filter(n => n.which === 'u910' || n.which === 'u1112').map(n => n.id), drills: ['l2', 'clause', 'ubank'].map(id => { const s = DRILL_SETS.find(x => x.id === id); return s ? s.make().filter(Boolean).length : 0; }), plan: !!PLAN.find(x => x.id === 'd3q') })")
            if r['nodes'] != ['L10-8', 'L12-8']: errors.append(f'{tag} learning-path test nodes: {r["nodes"]}')
            if 0 in r['drills'] or not r['plan']: errors.append(f'{tag} drills or study plan: {r}')
            # 4) TOCFL A2: the mock test, the drills from the class sheets, the grammar group
            r = await p.evaluate("""(() => { const qs = a2Test(), t = x => qs.filter(q => q.qtype === x).length;
              const bad = []; for (let i = 0; i < 4; i++) a2Test().forEach(q => { if (/undefined|NaN|\\[object/.test(JSON.stringify([q.prompt, q.opts, q.optHTML, q.bank, q.explain]))) bad.push(q.label); });
              return { n: qs.length, dlg: t('a2dlg'), read: t('a2read'), pic: t('a2pic'), l2: t('listen2'), conj: DRILLS.filter(d => d.set === 'conj').length, prep: DRILLS.filter(d => d.set === 'prep').length,
                a2g: Object.keys(G).filter(g => G[g].a2).length, bad: bad.slice(0, 4), drills: ['conj', 'prep', 'part', 'a2dlg', 'a2read', 'a2pic'].map(id => (DRILL_SETS.find(x => x.id === id) || { make: () => [] }).make().length) }; })()""")
            if r['dlg'] != 8 or r['read'] < 9 or r['pic'] != 6 or r['l2'] != 8 or r['conj'] < 36 or r['prep'] < 25 or r['a2g'] < 15 or r['bad'] or 0 in r['drills']:
                errors.append(f'{tag} TOCFL A2 mock: {r}')
            await tg['clear_modals'](p); await p.evaluate("go('test')"); await p.wait_for_timeout(300); await tg['clear_modals'](p)
            await p.locator('#a2_short').check(); await p.locator('#a2_prac').click(); await p.wait_for_timeout(500)
            res, kinds = await drive(p, 80)
            if res != 'finish': errors.append(f'{tag} the A2 mock did not finish: {res} {kinds}')
            await tg['clear_modals'](p)
            for qt, make in [('a2read', 'qA2Read(A2.read[3], 1)'), ('a2dlg', 'qA2Dialog(A2.dialogs[2])'), ('a2pic', 'qRead2(UT.listen2[5])')]:
                await p.evaluate(f"runQuiz({{ title: 'A2', qs: [{make}], back: () => go('test') }})"); await p.wait_for_timeout(500)
                await p.screenshot(path=f'{SHOTS}/{qt}_{w}.png'); await check(p, f'{tag} A2 {qt}')
                res, kinds = await drive(p, 10)
                if res != 'finish': errors.append(f'{tag} A2 {qt} question did not finish: {res}')
                await tg['clear_modals'](p)
            await p.evaluate("go('grammar', { g: 'g_a2_suiran' })"); await p.wait_for_timeout(300)
            if 'TOCFL A2' not in await p.locator('#glist').inner_text(): errors.append(f'{tag} the Grammar page has no TOCFL A2 group')
            await check(p, tag + ' A2 grammar')

            # 5) the Chinese voice: natural voices first, the robotic "fun" voices (iOS Eloquence) last, never Cantonese
            r = await p.evaluate("""(() => { const V = (name, voiceURI, lang) => ({ name, voiceURI, lang });
              const vs = [V('Eddy (Chinese (Taiwan))', 'com.apple.eloquence.zh-TW.Eddy', 'zh-TW'), V('Grandma', 'com.apple.eloquence.zh-TW.Grandma', 'zh-TW'), V('Sinji', 'com.apple.voice.compact.zh-HK.Sinji', 'zh-HK'),
                V('Meijia', 'com.apple.voice.compact.zh-TW.Meijia', 'zh-TW'), V('Tingting', 'com.apple.voice.compact.zh-CN.Tingting', 'zh-CN'), V('Meijia', 'com.apple.voice.premium.zh-TW.Meijia', 'zh-TW'),
                V('Samantha', 'com.apple.voice.compact.en-US.Samantha', 'en-US')];
              return vs.map(v => [voiceRank(v), v.voiceURI]).filter(x => x[0] >= 0).sort((a, b) => b[0] - a[0]).map(x => x[1].split('.').slice(-3).join('.')); })()""")
            if r[:2] != ['premium.zh-TW.Meijia', 'compact.zh-TW.Meijia'] or 'compact.zh-HK.Sinji' in r or r[-1].split('.')[0] != 'eloquence':
                errors.append(f'{tag} voice ranking: {r}')
            await p.evaluate("go('learn'); openSettings()"); await p.wait_for_timeout(300)
            if not await p.locator('.drawer #s_voice').count() or not await p.locator('.drawer .vhelp').count(): errors.append(f'{tag} Settings has no voice picker or voice guide')
            await check(p, tag + ' Settings'); await p.screenshot(path=f'{SHOTS}/settings_{w}.png')
            await ctx.close()
        await b.close()
    for n in notes: print(n)
    if errors:
        print('FAIL'); [print(' -', e) for e in errors]; raise SystemExit(1)
    print('unit tests OK')

asyncio.run(main())
