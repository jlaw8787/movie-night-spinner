/* Saved drinks and drinks orders (Refreshment Station), for My card. Loaded by index.html and refreshments.html.
   Kept on the phone as rd-saved-drinks and saved with the member card as data.drinks (app.js syncPayload and applyRemote).
   No pictures are kept: a drink is its short code, so the cup is drawn again from that.
   {v:1, l:[item], x:{id: when it was taken off}}
   item: {id, k:'d' drink or 'o' order, t: when, u: film id, r:[[code, who, cups, name, colour, off a grown-up menu 0/1]], f:{code: recipe, for a drink off a film's own menu}} */
(function () {
  'use strict';
  const KEY = 'rd-saved-drinks', MAXD = 40, MAXO = 15, MAXX = 80, MAXB = 48000;
  const obj = v => v && typeof v === 'object' && !Array.isArray(v), str = (v, n) => typeof v === 'string' ? v.slice(0, n) : '';
  const hash = s => { let h = 5381; for (let i = 0; i < s.length; i++) h = (h * 33 ^ s.charCodeAt(i)) >>> 0; return h.toString(36) + s.length.toString(36) };
  function row(r) {
    if (!Array.isArray(r) || typeof r[0] !== 'string' || !r[0]) return null;
    return [str(r[0], 180), str(r[1], 20), Math.min(12, Math.max(1, parseInt(r[2], 10) || 1)), str(r[3], 60) || 'Drink', /^#[0-9a-f]{3,8}$/i.test(r[4]) ? r[4] : '#cc1016', r[5] ? 1 : 0];
  }
  function recipe(f) {
    if (!obj(f) || !Array.isArray(f.ing) || !Array.isArray(f.steps)) return null;
    return { ing: f.ing.filter(Array.isArray).slice(0, 20).map(i => [+i[0] || 0, str(i[1], 12), str(i[2], 90)]), steps: f.steps.slice(0, 12).map(s => str(s, 400)).filter(Boolean) };
  }
  /* the same drink or the same order always gets the same id, so two phones never make doubles */
  const idOf = it => it.k + hash(it.k === 'd' ? it.r[0][0] : JSON.stringify([it.u, it.r.map(r => r.slice(0, 3))]));
  function item(i) {
    if (!obj(i) || !Array.isArray(i.r)) return null;
    const k = i.k === 'o' ? 'o' : 'd', r = i.r.slice(0, k === 'd' ? 1 : 20).map(row).filter(Boolean); if (!r.length) return null;
    const o = { k, t: +i.t > 0 ? Math.min(+i.t, Date.now() + 864e5) : 1, u: str(i.u, 90), r };
    if (obj(i.f)) { const f = {}; for (const c of new Set(r.map(x => x[0]))) { const q = Object.prototype.hasOwnProperty.call(i.f, c) && recipe(i.f[c]); if (q) f[c] = q } if (Object.keys(f).length) o.f = f }
    o.id = idOf(o); return o;
  }
  function clean(d) {
    d = obj(d) ? d : {}; const x = {}, by = {};
    Object.entries(obj(d.x) ? d.x : {}).filter(([k, t]) => /^[do][0-9a-z]{2,20}$/.test(k) && +t > 0).sort((a, b) => b[1] - a[1]).slice(0, MAXX).forEach(([k, t]) => { x[k] = +t });
    for (const raw of Array.isArray(d.l) ? d.l : []) { const i = item(raw); if (i && !(x[i.id] >= i.t) && !(by[i.id] && by[i.id].t >= i.t)) by[i.id] = i }
    let l = Object.values(by).sort((a, b) => b.t - a.t), nd = 0, no = 0;
    l = l.filter(i => i.k === 'd' ? ++nd <= MAXD : ++no <= MAXO);
    /* the member card has a size limit, so the oldest film recipes go first. Those drinks still point at their film's menu */
    for (let n = l.length - 1; n >= 0 && JSON.stringify(l).length > MAXB; n--) delete l[n].f;
    while (l.length > 1 && JSON.stringify(l).length > MAXB) l.pop();
    return { v: 1, l, x };
  }
  function read() { try { return clean(JSON.parse(localStorage.getItem(KEY) || 'null')) } catch (e) { return clean(null) } }
  function write(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); return true } catch (e) { return false } }
  /* two copies into one: everything on either, except what has been taken off since */
  function join(a, b) {
    a = clean(a); b = clean(b); const x = Object.assign({}, a.x); for (const k in b.x) x[k] = Math.max(x[k] || 0, b.x[k]);
    return clean({ l: a.l.concat(b.l), x });
  }
  const acct = () => !!(window.RDAuth && RDAuth.signedIn());
  let t = 0, run = null;
  async function syncNow() {
    if (!acct() || navigator.onLine === false) return false;
    const r = await RDAuth.rpc('member_load');
    if (!r || r.status !== 'ok' || !obj(r.data) || !r.data.member) return false; /* no card yet: the main site makes it */
    const was = JSON.stringify(clean(r.data.drinks)), now = join(r.data.drinks, read());
    if (!acct()) return false; write(now);
    if (JSON.stringify(now) === was) return true;
    const s = await RDAuth.rpc('member_save', { p_no: r.no, p_data: Object.assign({}, r.data, { drinks: now }) });
    return !!(s && s.status === 'ok');
  }
  window.RDDrinks = {
    KEY, clean, join, read,
    list: k => read().l.filter(i => !k || i.k === k),
    get: id => read().l.find(i => i.id === id) || null,
    idFor: i => { const c = item(Object.assign({ t: 1 }, i)); return c ? c.id : '' },
    has(i) { const id = this.idFor(i); return !!id && read().l.some(x => x.id === id) },
    add(i) { const c = item(Object.assign({}, i, { t: Date.now() })); if (!c) return null; const d = read(); delete d.x[c.id]; d.l = d.l.filter(x => x.id !== c.id).concat(c); return write(clean(d)) ? c : null },
    remove(id) { const d = read(), i = d.l.find(x => x.id === id); if (!i) return null; d.l = d.l.filter(x => x.id !== id); d.x[id] = Math.max(Date.now(), i.t); return write(d) ? i : null },
    payload: () => { const d = read(); return d.l.length || Object.keys(d.x).length ? d : undefined },
    merge(d) { if (!obj(d)) return; write(join(d, read())); try { window.dispatchEvent(new Event('rd-drinks')) } catch (e) { } },
    member: acct,
    /* the Refreshment Station has no app.js, so it reads the card, changes only the drinks and puts it back */
    sync() { clearTimeout(t); return new Promise(ok => { t = setTimeout(() => { run = (run || Promise.resolve()).then(syncNow).catch(() => false).then(v => { ok(v); return v }) }, 250) }) }
  };
})();
