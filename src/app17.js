/* ============================================================ UNIT TESTS IN THE TEACHER'S NEW FORMAT (the Lessons 9–10 test)
   I.  聽力 1: hear a sentence, pick picture A, B or C (lesson pictures: LGEN_L)
   II. 聽力 2: one picture, three spoken sentences, pick the true one (qListen2, DATA.tests.unit.listen2)
   III. dialogue word banks with letters A–M (TT.unit.banks, from the book's dialogues)
   IV. a passage with a bank of sentence parts, one part does not fit (TT.unit.clauses, kind 'clause')
   unitTest2(['L11', 'L12']) builds a new test each time; t910Test() is the real Lessons 9–10 test (reading part as written). */
const UT = TT.unit;
/* the next class test (Lessons 11–12, Tuesday 1 December 2026): when the saved test date has passed, move it there, so
   reviews are timed for it. Nothing changes once that day has passed too, or when the learner already set a later date. */
const NEXT_TEST = '2026-12-01';
try { if (daysLeft() < 0 && dayDiff(today(), NEXT_TEST) >= 0) { S.testDate = NEXT_TEST; save(); setTimeout(() => toast('Test date set to Tuesday 1 December — 第十一、十二課考試'), 1500); } } catch (e) {}
const bigPic = (e, n = 2.3) => `<span style="font-size:${n}rem;line-height:1.15">${e}</span>`;
const abcOf = (say, items) => [[bigPic(items[0][1]), items[0][0]], [bigPic(items[1][1]), items[1][0]], [bigPic(items[2][1]), items[2][0]]];
const WHO = () => pick(['我', '他', '她', '我們', '我朋友', '我哥哥', '我妹妹']);
const tagBox = (t, n = 1.15) => `<span class="nums" style="display:inline-grid;place-items:center;min-height:56px;padding:4px 10px;border-radius:12px;border:2px solid var(--ink);background:var(--page);font:800 ${n}rem var(--f-disp);color:var(--ink)">${t}</span>`;
const MON = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
const calCard = (m, d) => `<span style="display:inline-grid;grid-template-rows:auto 1fr;width:72px;height:76px;border-radius:10px;border:2px solid var(--ink);background:var(--page);overflow:hidden"><span style="background:var(--seal);color:var(--page);font:800 .72rem var(--f-body);padding:2px 0">${MON[m - 1]}</span><span class="nums" style="display:grid;place-items:center;font:800 1.6rem var(--f-disp);color:var(--ink)">${d}</span></span>`;
const digZh = s => s.replace(/\d/g, d => '零一二三四五六七八九'[d]);

/* ---- listening part 1, one set of pictures per lesson */
Object.assign(LD, {
  act9: [['寫書法', '🖌️📜'], ['看書', '📖'], ['上網', '💻'], ['打電話', '📱'], ['睡覺', '😴'], ['唱歌', '🎤'], ['照相', '📷'], ['做飯', '🍳'], ['畫畫', '🎨'], ['游泳', '🏊'], ['跑步', '🏃'], ['聊天', '💬☕'], ['打籃球', '🏀'], ['洗澡', '🛁']],
  sick: [['發燒', '🤒🌡️'], ['咳嗽', '😷💨'], ['感冒', '🤧'], ['頭痛', '🤕'], ['肚子痛', '🤢'], ['腳痛', '🦶💥'], ['眼睛不舒服', '👁️💧'], ['耳朵痛', '👂💥']],
  wear: [['戴眼鏡', '👓'], ['戴口罩', '😷'], ['戴帽子', '🧢'], ['戴手錶', '⌚'], ['穿外套', '🧥'], ['穿裙子', '👗'], ['穿褲子', '👖'], ['穿鞋子', '👟'], ['帶雨傘', '☂️'], ['帶手機', '📱'], ['帶錢包', '👛']],
  dish: [['一盤炒飯', '🍛'], ['一籠小籠包', '🥟'], ['一碗牛肉麵', '🍜'], ['一碗雞湯', '🍲'], ['一盤炒蛋', '🍳'], ['一杯茶', '🍵'], ['一雙筷子', '🥢'], ['一張菜單', '📋'], ['一盤水果', '🍉🍇'], ['一杯果汁', '🧃']],
  act11: [['寫卡片', '✍️💌'], ['寄信', '📮✉️'], ['照相', '📷'], ['上網', '💻'], ['打電話', '📱'], ['點菜', '📋🍜'], ['見面', '🤝'], ['送禮物', '🎁'], ['爬山', '⛰️🥾'], ['散步', '🚶🌳']],
  job: [['醫生', '🧑‍⚕️🩺'], ['護理師', '💉🏥'], ['老師', '🧑‍🏫'], ['記者', '🎤📰'], ['老闆', '💼'], ['工人', '👷'], ['警察', '👮'], ['學生', '🧑‍🎓'], ['司機', '🚕']],
  work: [['銀行', '🏦'], ['醫院', '🏥'], ['學校', '🏫'], ['麵包店', '🥐🍞'], ['工廠', '🏭'], ['公司', '🏢'], ['餐廳', '🍜🥢'], ['郵局', '🏤'], ['百貨公司', '🛍️']] });
function qFromTo(what) {
  const h1 = 7 + (Math.random() * 2 | 0), h2 = h1 + 2 + (Math.random() * 2 | 0); // up to 11, so every time on the picture is said as it reads
  const v = what || pick(['上課', '上班', '念書', '睡覺', '工作']);
  const f = (a, b) => tagBox(`${a}:00 → ${b}:00`, 1.05);
  return lq(`${WHO()}從${hourZh(h1)}點到${hourZh(h2)}點${v}。`, [[f(h1, h2), `${h1}–${h2}`], [f(h1, h2 + 1), `${h1}–${h2 + 1}`], [f(h1 + 1, h2), `${h1 + 1}–${h2}`]]);
}
function qCompare() { // 比 / 一樣 / 最: two drinks with price tags
  const [a, b] = sampleN(LD.drink, 2), lo = pick([25, 30, 35, 40]), hi = lo + pick([10, 20, 30, 45]);
  const two = (pa, pb) => `<span style="display:inline-flex;gap:8px;align-items:center">${bigPic(a[1], 1.7)}<b class="nums" style="font:800 .95rem var(--f-disp)">$${pa}</b>${bigPic(b[1], 1.7)}<b class="nums" style="font:800 .95rem var(--f-disp)">$${pb}</b></span>`;
  const r = Math.random();
  if (r < .33) return lq(`${a[0]}跟${b[0]}一樣貴。`, [[two(lo, lo), 'same'], [two(hi, lo), a[0] + ' dearer'], [two(lo, hi), b[0] + ' dearer']]);
  if (r < .66) return lq(`${a[0]}比${b[0]}貴。`, [[two(hi, lo), a[0] + ' dearer'], [two(lo, hi), b[0] + ' dearer'], [two(lo, lo), 'same']]);
  return lq(`${a[0]}比${b[0]}便宜。`, [[two(lo, hi), a[0] + ' cheaper'], [two(hi, lo), b[0] + ' cheaper'], [two(lo, lo), 'same']]);
}
function qAct9() { const [a, b, c] = sampleN(LD.act9, 3); return lq(`${WHO()}${pick(['正在', '在'])}${a[0]}${pick(['呢', ''])}。`, abcOf('', [a, b, c])); }
function qSick() { const [a, b, c] = sampleN(LD.sick, 3); return lq(pick([`${WHO()}${a[0]}，${pick(['想去看醫生', '今天不能去上課', '在家休息'])}。`, `醫生，我${a[0]}${/痛|服/.test(a[0]) ? '' : '了'}。`]), abcOf('', [a, b, c])); }
function qWear() {
  const [a, b, c] = sampleN(LD.wear, 3);
  return lq(pick([`${WHO()}今天${a[0]}。`, `出門要記得${a[0]}。`, `${WHO()}每天都${a[0]}。`]), abcOf('', [a, b, c]));
}
function qTemp() {
  const n = pick([37, 38, 39, 40]), alt = sampleN([36, 37, 38, 39, 40, 41].filter(x => x !== n), 2);
  const t = x => tagBox(`🌡️ ${x}°C`, 1.1);
  return lq(`${WHO()}發燒了，${pick(['體溫', ''])}${numZh(n)}度。`, [[t(n), n + '°'], [t(alt[0]), alt[0] + '°'], [t(alt[1]), alt[1] + '°']]);
}
function qPhone() {
  const d = () => Math.random() * 10 | 0, mob = Math.random() < .5;
  const raw = mob ? '09' + Array.from({ length: 8 }, d).join('') : String(2 + (Math.random() * 7 | 0)) + Array.from({ length: 7 }, d).join('');
  const fmt = s => mob ? `${s.slice(0, 4)}-${s.slice(4, 7)}-${s.slice(7)}` : `${s.slice(0, 4)}-${s.slice(4)}`;
  const sw = (s, i) => s.slice(0, i) + s[i + 1] + s[i] + s.slice(i + 2);
  const alts = uniq([sw(raw, 2 + (Math.random() * 4 | 0)), raw.slice(0, -1) + ((+raw.slice(-1) + 3) % 10), sw(raw, 5 + (Math.random() * 2 | 0)), raw.slice(0, 3) + ((+raw[3] + 5) % 10) + raw.slice(4)]).filter(x => x !== raw);
  const say = mob ? `${digZh(raw.slice(0, 4))}，${digZh(raw.slice(4, 7))}，${digZh(raw.slice(7))}` : `${digZh(raw.slice(0, 4))}，${digZh(raw.slice(4))}`;
  return lq(`${pick(['我的電話號碼是', '他的手機號碼是', '請打這個號碼：'])}${say}。`, [[tagBox('☎️ ' + fmt(raw), .95), fmt(raw)], [tagBox('☎️ ' + fmt(alts[0]), .95), fmt(alts[0])], [tagBox('☎️ ' + fmt(alts[1]), .95), fmt(alts[1])]]);
}
function qDateL() {
  const m = 1 + (Math.random() * 12 | 0), d = 2 + (Math.random() * 26 | 0);
  const say = pick([`今天是${numZh(m)}月${numZh(d)}號。`, `我的生日是${numZh(m)}月${numZh(d)}號。`, `我們${numZh(m)}月${numZh(d)}號見面吧！`, `期末考是${numZh(m)}月${numZh(d)}號。`]);
  return lq(say, [[calCard(m, d), `${m}/${d}`], [calCard(m, d - 1), `${m}/${d - 1}`], [calCard(m, d + 1), `${m}/${d + 1}`]]);
}
function qDish() { const [a, b, c] = sampleN(LD.dish, 3); return lq(pick([`服務生，請給我${a[0]}。`, `我想點${a[0]}。`, `我們再要${a[0]}，好嗎？`]), abcOf('', [a, b, c])); }
function qAct11() { const [a, b, c] = sampleN(LD.act11, 3); return lq(pick([`${WHO()}昨天${a[0]}了。`, `週末我們一起去${a[0]}吧！`, `${WHO()}在${a[0]}。`].filter(s => !/去(寫|寄|照|上網|打|點|送|見)|在見面/.test(s))), abcOf('', [a, b, c])); }
function qJob() { const [a, b, c] = sampleN(LD.job, 3); return lq(pick([`${WHO()}是${a[0]}。`, `${WHO()}以後想當${a[0]}。`, `我姊姊畢業以後要當${a[0]}。`]), abcOf('', [a, b, c])); }
function qWork() { const [a, b, c] = sampleN(LD.work, 3); return lq(pick([`${WHO()}在${a[0]}工作。`, `我爸爸每天去${a[0]}上班。`, `${WHO()}想去${a[0]}工作。`]), abcOf('', [a, b, c])); }
const LGEN_L = { L7: [qListenTrans], L8: [qListenCloth], L9: [qAct9, () => qFromTo(), qCompare], L10: [qSick, qWear, qTemp, qPhone], L11: [qDateL, qDish, qAct11], L12: [qJob, qWork, () => qFromTo(pick(['上班', '工作']))] };
function lessonListen(L) { const g = LGEN_L[L]; return g ? pick(g)() : qListenPic(); }
function listenSet(ls, n) { // lesson pictures, with a general one (time, prices, numbers…) every 4th, like the real test
  const gens = shuffle(ls.flatMap(l => LGEN_L[l] || [])), out = [];
  for (let i = 0; i < n; i++) out.push(!gens.length || i % 4 === 3 ? qListenPic() : gens[i % gens.length]());
  return out;
}

/* ---- listening part 2: one picture, hear A, B and C, choose the sentence that is true */
function qListen2(it, label = '聽力 2 · Look at the picture, listen to A, B and C — which one is true?') {
  const q = mcq({ kind: 'mc', cat: 'listen', qtype: 'listen2', abc: true, l2: true, noPeek: true, label, sig: 'l2|' + it.s[0],
    prompt: `<div class="l2pic" role="img" aria-label="Picture">${esc(it.pic)}</div><button class="btn sm" data-l2all>${IC.sound}<span>Play A, B, C</span></button>`,
    opts: it.s.slice(), optHTML: it.s.map(() => `<span class="l2o">${IC.sound}</span>`), ans: [0] });
  q.explain = q.opts.map((s, i) => `<div class="l2x ${q.ans.includes(i) ? 'ok' : ''}"><b>${'ABC'[i]}</b><span class="zh">${ruby(tokenizeLoose(s))}</span>${q.ans.includes(i) ? '<span class="l2ok">✓</span>' : ''}</div>`).join('');
  return q;
}
function listen2Set(ls, n) { return sampleN(UT.listen2.filter(x => ls.includes(x.L)), n).map(it => qListen2(it)); }

/* ---- the tests */
function pickSpread(arr, n) { // one from each lesson first, then the rest
  const by = {}; shuffle(arr).forEach(x => (by[x.L] = by[x.L] || []).push(x));
  const out = [];
  while (out.length < n && Object.values(by).some(a => a.length)) for (const L of Object.keys(by)) if (out.length < n && by[L].length) out.push(by[L].shift());
  return out;
}
function unitTest2(ls, o = {}) {
  const short = !!o.short, only = x => ls.includes(x.L), qs = [];
  if (ttsOK()) { qs.push(...listenSet(ls, short ? 5 : 10)); qs.push(...listen2Set(ls, short ? 5 : 10)); }
  const banks = pickSpread(UT.banks.filter(only), short ? 2 : 3);
  banks.forEach(b => qs.push(qBank(b, { shuffleBank: true })));
  if (banks.length < (short ? 2 : 3)) { const gb = genBank({ n: 6, only: ls }); if (gb) qs.push(genBankQ(gb, { num: 'III.' })); }
  pickSpread(UT.clauses.filter(only), short ? 1 : 2).forEach(c => qs.push(qBank(c, { shuffleBank: true })));
  return qs.filter(Boolean);
}
/* the real Lessons 9–10 test. The listening part is rebuilt from the pictures on the paper (the teacher read the sentences
   aloud, so these are our best guess); the reading part is exactly as written. */
function lqFixed(say, opts, ai, label) { return { kind: 'mc', cat: 'listen', abc: true, label: label || '聽力 1 · Listen, then choose A, B or C', say, prompt: `<button class="btn big" data-say="${esc(say)}" style="border-radius:50%;width:84px;height:84px;padding:0" aria-label="Play again">${IC.sound}</button><span class="small faint">Tap to hear it again</span>`, opts: opts.map(o => o[1]), optHTML: opts.map(o => o[0]), ans: [ai], explain: `<div class="zh">${ruby(tokenizeLoose(say))}</div>` }; }
const T910_L1 = () => [
  lqFixed('服務生，請給我們一壺茶。', [[bigPic('🍉🍇'), 'fruit'], [bigPic('🫖🍵'), 'tea'], [bigPic('🥢'), 'chopsticks']], 1),
  lqFixed('我忘了帶筆記本。', [[bigPic('🖊️'), 'pen'], [bigPic('👓'), 'glasses'], [bigPic('📒'), 'notebook']], 2),
  lqFixed('我明天早上十點去看醫生。', [[clockSVG(8, 0), '8:00'], [clockSVG(9, 0), '9:00'], [clockSVG(10, 0), '10:00']], 2),
  lqFixed('他今天穿褲子和襯衫。', [[bigPic('👖'), 'trousers'], [bigPic('👖👔'), 'trousers + shirt'], [bigPic('👖👗'), 'trousers + skirt']], 1),
  lqFixed('我想喝三杯水。', [[rep('🥛', 1), '1'], [rep('🥛', 2), '2'], [rep('🥛', 3), '3']], 2),
  lqFixed('七月十一號是我的生日。', [[calCard(7, 9), '7/9'], [calCard(7, 10), '7/10'], [calCard(7, 11), '7/11']], 2),
  lqFixed('他在穿褲子。', [[bigPic('👟'), 'shoes'], [bigPic('👖'), 'trousers'], [bigPic('🧥'), 'jacket']], 1),
  lqFixed('我家有一隻狗。', [[bigPic('🐶'), 'dog'], [bigPic('🍎'), 'apple'], [bigPic('🧃'), 'juice']], 0),
  lqFixed('她每天開車去上班。', [[bigPic('🚶‍♀️'), 'walk'], [bigPic('🚗'), 'drive'], [bigPic('🚌'), 'bus']], 1),
  lqFixed('她在店裡買漢堡。', [[bigPic('📚🧑‍💼'), 'library'], [bigPic('🍔🍟'), 'fast food'], [bigPic('🧑‍⚕️👦'), 'doctor']], 1)];
function t910Test() {
  const T = UT.t910, qs = [];
  if (ttsOK()) {
    qs.push(...T910_L1());
    const paper = UT.listen2.filter(x => x.t910).sort((a, b) => a.t910 - b.t910);
    const rest = sampleN(UT.listen2.filter(x => !x.t910 && ['L9', 'L10'].includes(x.L)), 11 - paper.length);
    qs.push(...paper.concat(rest).map(it => qListen2(it)));
  }
  T.banks.forEach(b => qs.push(qBank(b)));
  T.clauses.forEach(c => qs.push(qBank(c)));
  return qs;
}

/* ---- drills for the new parts */
DRILL_SETS.unshift(
  { id: 'l2', zh: '聽力判斷', en: 'Listening: one picture, three sentences', d: 'Look at a picture, hear A, B and C, choose the true sentence — Part 2 of your Lessons 9–10 test.', make: () => sampleN(UT.listen2, 8).map(it => qListen2(it)) },
  { id: 'clause', zh: '選句子', en: 'Passages with sentence parts', d: 'Fill a passage with parts of sentences A–H; one part does not fit — Part IV of your Lessons 9–10 test.', make: () => sampleN(UT.clauses.concat(UT.t910.clauses), 2).map(c => qBank(c, { shuffleBank: true })) },
  { id: 'ubank', zh: '課文詞庫', en: 'Book-dialogue word banks', d: 'The book\'s dialogues with a word bank A–M — Part III of your Lessons 9–10 test.', make: () => sampleN(UT.banks.concat(UT.t910.banks), 2).map(b => qBank(b, { shuffleBank: true })) });
QTI.listen2 = ['聽力判斷', 'Listening: picture + 3 sentences', 'l2'];
QTI.clause = ['選句子', 'Passages with sentence parts', 'clause'];
QTIP.listen2 = 'Look at the picture first and name what you see in Chinese (who, where, how many, what time). Then listen for the one detail that is different in A, B and C.';
QTIP.clause = 'Read the whole passage first. Look at the words right before and after each blank: 所以, 因為, 但是, 然後 and a comma or 。 tell you which part fits. One part does not fit anywhere.';
TYPE_Q.listen2 = () => ttsOK() ? qListen2(pick(UT.listen2)) : null;
TYPE_Q.clause = () => qBank(pick(UT.clauses.concat(UT.t910.clauses)), { shuffleBank: true });

/* ============================================================ TOCFL A2 (Band A, Level 2)
   The class prepares for the TOCFL A2. a2Test() is a mock in its shape: listening (pictures, picture + three sentences,
   short dialogues with a printed question), reading (picture → sentence, a gap-filled passage, conjunctions and
   prepositions, real-world texts: notices, menus, messages, timetables). Grammar points with a2: true (content9.py) are the
   conjunctions and prepositions from the class sheets; their drills carry set 'conj' / 'prep'. */
const A2 = TT.a2;
function qA2Dialog(d) {
  const say = d.d.join('　') + '　問題：' + d.q;
  const q = mcq({ kind: 'mc', cat: 'listen', qtype: 'a2dlg', abc: true, han: true, label: '聽力 3 · Listen to the dialogue, then answer the question', say, sig: 'a2d|' + d.q,
    prompt: `<button class="btn big" data-say="${esc(say)}" style="border-radius:50%;width:84px;height:84px;padding:0" aria-label="Play again">${IC.sound}</button><div class="qmid han">${esc(d.q)}</div>`,
    opts: d.o.slice(), ans: [0] });
  q.explain = d.d.map((s, i) => `<div class="zh"><b class="small faint">${'AB'[i % 2]}：</b>${ruby(tokenizeLoose(s))}</div>`).join('');
  return q;
}
function qA2Read(r, qi) {
  const [qq, o] = r.qs[qi];
  return mcq({ kind: 'mc', cat: 'reading', qtype: 'a2read', abc: true, han: true, label: `閱讀 4 · ${r.title} — read and answer`, sig: `a2r|${r.title}|${qi}`,
    prompt: `<div class="a2text han">${esc(r.text)}</div><div class="qmid han">${esc(qq)}</div>`, opts: o.slice(), ans: [0], explain: '' });
}
function qRead2(it) {
  return mcq({ kind: 'mc', cat: 'reading', qtype: 'a2pic', abc: true, han: true, label: '閱讀 1 · Which sentence matches the picture?', sig: 'a2p|' + it.s[0],
    prompt: `<div class="l2pic" role="img" aria-label="Picture">${esc(it.pic)}</div>`, opts: it.s.slice(), ans: [0], explain: '' });
}
const a2Drills = (set, n) => sampleN(DRILLS.filter(d => d.set === set), n).map(qFromDrill);
function a2Test(o = {}) {
  const short = !!o.short, qs = [], ALL = ['L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7', 'L8', 'L9', 'L10', 'L11', 'L12'];
  const pics = shuffle(UT.listen2), half = Math.floor(pics.length / 2);
  if (ttsOK()) {
    qs.push(...listenSet(sampleN(ALL, 6), short ? 5 : 10));
    qs.push(...pics.slice(0, short ? 4 : 8).map(it => qListen2(it, '聽力 2 · Look at the picture, listen to A, B and C — which one is true?')));
    qs.push(...sampleN(A2.dialogs, short ? 4 : 8).map(qA2Dialog));
  }
  qs.push(...pics.slice(half, half + (short ? 3 : 6)).map(qRead2));
  const pg = genPassage({ n: short ? 6 : 10, label: '閱讀 3 · Read the passage and fill in the blanks' });
  qs.push(pg || Object.assign(qBank(pick(TT.cloze), { shuffleBank: true }), { label: '閱讀 3 · Read the passage and fill in the blanks' }));
  qs.push(...shuffle([...a2Drills('conj', short ? 3 : 5), ...a2Drills('prep', short ? 2 : 3), ...a2Drills('part', short ? 1 : 2)]));
  sampleN(A2.read, short ? 1 : 3).forEach(r => r.qs.forEach((_, i) => qs.push(qA2Read(r, i))));
  return qs.filter(Boolean);
}
DRILL_SETS.unshift(
  { id: 'conj', zh: '連接詞', en: 'Conjunctions (TOCFL A2)', d: '雖然…但是, 不但…而且, 只要…就, 只有…才, 不管…都, 一…就… — the fill-ins from your conjunction sheet.', make: () => a2Drills('conj', 12) },
  { id: 'prep', zh: '介系詞', en: 'Prepositions (TOCFL A2)', d: '在 從 到 跟 對 給 為了 向 往 離 比 除了 用 把 — the fill-ins from your preposition sheet.', make: () => a2Drills('prep', 12) },
  { id: 'part', zh: '語助詞', en: 'Particles 吧 了 呢 的 得 嗎 啊', d: 'Which little word ends the sentence? The 14 fill-ins from your practice sheet.', make: () => a2Drills('part', 14) },
  { id: 'a2dlg', zh: '聽對話', en: 'Listening: short dialogues (A2)', d: 'Hear a short dialogue and a question, choose the printed answer — like the TOCFL listening.', make: () => sampleN(A2.dialogs, 8).map(qA2Dialog) },
  { id: 'a2read', zh: '讀告示', en: 'Reading notices, menus, messages (A2)', d: 'Read a notice, a menu, a message or a timetable and answer — like the TOCFL reading.', make: () => sampleN(A2.read, 2).flatMap(r => r.qs.map((_, i) => qA2Read(r, i))) },
  { id: 'a2pic', zh: '看圖選句', en: 'Picture → sentence (A2)', d: 'Look at a picture and choose the sentence that matches it.', make: () => sampleN(UT.listen2, 8).map(qRead2) });
Object.assign(QTI, { a2dlg: ['聽對話', 'Listening: dialogue + question', 'a2dlg'], a2read: ['讀告示', 'Reading notices, menus, messages', 'a2read'], a2pic: ['看圖選句', 'Picture → sentence', 'a2pic'] });
Object.assign(QTIP, {
  a2dlg: 'Read the question and the three answers BEFORE the dialogue plays, so you know what to listen for (a time, a place, a reason).',
  a2read: 'Read the question first, then look for its key word in the text (a day, a price, a time). Notices and menus hide the answer in one line.',
  a2pic: 'Name what you see in the picture first (who, what, how many), then find the one sentence that says exactly that.' });
Object.assign(TYPE_Q, { a2dlg: () => ttsOK() ? qA2Dialog(pick(A2.dialogs)) : null, a2read: () => { const r = pick(A2.read); return qA2Read(r, Math.random() * r.qs.length | 0); }, a2pic: () => qRead2(pick(UT.listen2)) });
