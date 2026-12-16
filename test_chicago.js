#!/usr/bin/env node
// Extracts the shipped generator logic from site/assets/app.js and asserts
// Chicago output across source type x system x edition, plus auto-fill
// mapping with a mocked fetch (no real network calls).
const fs = require('fs'), vm = require('vm'), assert = require('assert');
const js = fs.readFileSync(__dirname + '/site/assets/app.js', 'utf8');

const els = {};
function el(id) {
  if (!els[id]) els[id] = { id, value: '', innerHTML: '', textContent: '', hidden: false,
    style: {}, dataset: {}, classList: { toggle() {} }, remove() {}, select() {} };
  return els[id];
}
el('chiSystem').value = 'notes'; el('chiEdition').value = '18'; el('src').value = 'website';
let fetchImpl = async () => { throw new Error('no fetch stub'); };
const ctx = {
  console, setTimeout, clearTimeout, AbortController, URL, Blob: class {},
  window: {}, navigator: { clipboard: { writeText: async () => {} } },
  localStorage: { _v: {}, getItem(k) { return this._v[k] || null; },
    setItem(k, v) { this._v[k] = v; }, removeItem(k) { delete this._v[k]; } },
  document: { getElementById: el, querySelectorAll: () => [],
    addEventListener() {}, createElement: () => el('tmp'), body: { appendChild() {} } },
  fetch: (...a) => fetchImpl(...a),
};
ctx.window = ctx; ctx.globalThis = ctx;
vm.createContext(ctx);
vm.runInContext(js + '\n;globalThis.__api={gen,setStyle,autofill};', ctx);
const { gen, setStyle, autofill } = ctx.__api;

function set(fields) {
  const d = { authors: '', title: '', site: '', publisher: '', place: '', year: '', date: '',
    volume: '', issue: '', pages: '', citedPage: '', doi: '', url: '', shortTitle: '', src: 'website',
    chiSystem: 'notes', chiEdition: '18' };
  Object.assign(d, fields);
  for (const k in d) el(k).value = d[k];
  setStyle('chicago'); gen();
  return ctx._outs;
}
const book = { src: 'book', authors: 'Smith, Jane', title: 'The Craft of Citation: A Practical Guide',
  publisher: 'University Press', place: 'Chicago, IL', year: '2026', citedPage: '23' };
const journal = { src: 'journal', authors: 'Smith, Jane; Doe, John',
  title: 'Citation Practices in Digital Humanities', site: 'Example Journal', volume: '12',
  issue: '3', pages: '45-67', year: '2026', citedPage: '50', doi: '10.1000/xyz123' };
const web = { src: 'website', authors: 'Smith, Jane', title: 'How to Cite a Website',
  site: 'Example Site', date: 'December 15', year: '2026', url: 'https://example.com/article' };

let o;
// Book x Notes x 18th (default): no place
o = set(book);
assert.strictEqual(o.full, 'Jane Smith, The Craft of Citation: A Practical Guide (University Press, 2026), 23.');
assert.strictEqual(o.short, 'Smith, Craft of Citation, 23.');
assert.strictEqual(o.bib, 'Smith, Jane. The Craft of Citation: A Practical Guide. University Press, 2026.');
assert.ok(!o.full.includes('Chicago, IL') && !o.bib.includes('Chicago, IL'));
console.log('book/notes/18 full :', o.full); console.log('book/notes/18 short:', o.short);
console.log('book/notes/18 bib  :', o.bib);
// Book x Notes x 17th: place included
o = set({ ...book, chiEdition: '17' });
assert.ok(o.full.includes('(Chicago, IL: University Press, 2026)'), o.full);
assert.ok(o.bib.includes('Chicago, IL: University Press, 2026'), o.bib);
console.log('book/notes/17 full :', o.full); console.log('book/notes/17 bib  :', o.bib);
// Book x Author-Date x 18/17
o = set({ ...book, chiSystem: 'author-date' });
assert.strictEqual(o.bib, 'Smith, Jane. 2026. The Craft of Citation: A Practical Guide. University Press.');
assert.strictEqual(o.intext, '(Smith 2026, 23)');
o = set({ ...book, chiSystem: 'author-date', chiEdition: '17' });
assert.ok(o.bib.includes('Chicago, IL: University Press'), o.bib);
console.log('book/authordate ref:', o.bib, '| in-text:', o.intext);
// Journal x Notes
o = set(journal);
assert.strictEqual(o.full, 'Jane Smith and John Doe, "Citation Practices in Digital Humanities," Example Journal 12, no. 3 (2026): 50, https://doi.org/10.1000/xyz123.');
assert.strictEqual(o.short, 'Smith and Doe, "Citation Practices in Digital," 50.');
o = set({ ...journal, shortTitle: 'Citation Practices' });
assert.strictEqual(o.short, 'Smith and Doe, "Citation Practices," 50.'); o = set(journal);
assert.strictEqual(o.bib, 'Smith, Jane, and John Doe. "Citation Practices in Digital Humanities." Example Journal 12, no. 3 (2026): 45-67. https://doi.org/10.1000/xyz123.');
console.log('journal/notes full :', o.full); console.log('journal/notes short:', o.short);
console.log('journal/notes bib  :', o.bib);
// Journal x Author-Date
o = set({ ...journal, chiSystem: 'author-date' });
assert.ok(o.bib.startsWith('Smith, Jane, and John Doe. 2026. "Citation Practices'), o.bib);
assert.ok(o.bib.includes('Example Journal 12 (3): 45-67'), o.bib);
assert.strictEqual(o.intext, '(Smith and Doe 2026, 50)');
console.log('journal/authordate :', o.bib, '| in-text:', o.intext);
// Website x Notes / Author-Date
o = set(web);
assert.strictEqual(o.full, 'Jane Smith, "How to Cite a Website," Example Site, December 15, 2026, https://example.com/article.');
assert.strictEqual(o.short, 'Smith, "How to Cite."');
assert.strictEqual(o.bib, 'Smith, Jane. "How to Cite a Website." Example Site. December 15, 2026. https://example.com/article.');
o = set({ ...web, chiSystem: 'author-date' });
assert.strictEqual(o.bib, 'Smith, Jane. 2026. "How to Cite a Website." Example Site. December 15. https://example.com/article.');
assert.strictEqual(o.intext, '(Smith 2026)');
console.log('website/notes bib  :', set(web).bib); console.log('website/authordate :', o.bib);
// Page placeholder when no cited page
o = set({ ...book, citedPage: '' });
assert.ok(o.short.endsWith('[page].'), o.short);
// et al. thresholds: 3 authors -> 18th note et al., 17th lists all; 7 authors -> 18th bib first 3 + et al.
const three = 'Smith, Jane; Doe, John; Lee, Kim';
o = set({ ...book, authors: three });
assert.ok(o.full.startsWith('Jane Smith et al.,'), o.full);
assert.ok(o.bib.startsWith('Smith, Jane, John Doe, and Kim Lee.'), o.bib);
o = set({ ...book, authors: three, chiEdition: '17' });
assert.ok(o.full.startsWith('Jane Smith, John Doe, and Kim Lee,'), o.full);
const seven = three + '; Park, Ana; Garcia, Luis; Chen, Wei; Novak, Petr';
o = set({ ...book, authors: seven });
assert.ok(o.bib.startsWith('Smith, Jane, John Doe, Kim Lee, et al.'), o.bib);
o = set({ ...book, authors: seven, chiEdition: '17' });
assert.ok(o.bib.includes('Petr Novak'), o.bib);
console.log('et al. thresholds OK');
// Other styles still generate (regression)
set(web); setStyle('mla'); assert.ok(ctx._outs.bib.includes('Works') === false && ctx._outs.bib.includes('Smith, Jane.'));
setStyle('apa'); assert.ok(ctx._outs.bib.includes('(2026, December 15)'), ctx._outs.bib);
setStyle('harvard'); assert.ok(ctx._outs.bib.includes('(2026)'), ctx._outs.bib);
console.log('MLA/APA/Harvard regression OK:', ctx._outs.bib);

// --- Auto-fill mapping with mocked fetch ---
(async () => {
  setStyle('chicago');
  fetchImpl = async (url) => {
    assert.ok(url.startsWith('https://api.crossref.org/works/10.1000%2Fxyz123'), url);
    return { ok: true, status: 200, json: async () => ({ message: {
      type: 'journal-article', title: ['Citation Practices'], subtitle: ['A Study'],
      author: [{ family: 'Smith', given: 'Jane' }], 'container-title': ['Example Journal'],
      volume: '12', issue: '3', page: '45-67', DOI: '10.1000/xyz123',
      URL: 'https://doi.org/10.1000/xyz123', issued: { 'date-parts': [[2026, 12, 15]] } } }) };
  };
  el('autofill').value = 'https://doi.org/10.1000/xyz123';
  await autofill();
  assert.strictEqual(el('src').value, 'journal');
  assert.strictEqual(el('authors').value, 'Smith, Jane');
  assert.strictEqual(el('title').value, 'Citation Practices: A Study');
  assert.strictEqual(el('site').value, 'Example Journal');
  assert.strictEqual(el('year').value, '2026'); assert.strictEqual(el('date').value, 'December 15');
  assert.ok(el('autofillStatus').textContent.includes('Crossref'));
  console.log('DOI auto-fill (mocked Crossref) OK:', el('autofillStatus').textContent);

  fetchImpl = async (url) => {
    if (url.includes('/isbn/')) return { ok: true, status: 200, json: async () => ({
      title: 'The Craft of Citation', publishers: ['University Press'],
      publish_places: ['Chicago, IL'], publish_date: '2026',
      authors: [{ key: '/authors/OL1A' }] }) };
    return { ok: true, status: 200, json: async () => ({ name: 'Jane Smith' }) };
  };
  el('autofill').value = '978-0-226-10389-4';
  await autofill();
  assert.strictEqual(el('src').value, 'book');
  assert.strictEqual(el('authors').value, 'Smith, Jane');
  assert.strictEqual(el('place').value, 'Chicago, IL');
  console.log('ISBN auto-fill (mocked Open Library) OK:', el('autofillStatus').textContent);

  // 404 and network failure must surface, not stay silent
  fetchImpl = async () => ({ ok: false, status: 404, json: async () => ({}) });
  el('autofill').value = '10.9999/notfound'; await autofill();
  assert.ok(el('autofillStatus').textContent.includes('no record'), el('autofillStatus').textContent);
  fetchImpl = async () => { throw new Error('network down'); };
  el('autofill').value = '9780226103894'; await autofill();
  assert.ok(el('autofillStatus').textContent.includes('Lookup failed'), el('autofillStatus').textContent);
  console.log('Auto-fill failure messages OK');

  // URL: fills URL + domain only, says the rest is manual
  el('autofill').value = 'https://www.example.com/some/page'; await autofill();
  assert.strictEqual(el('url').value, 'https://www.example.com/some/page');
  assert.strictEqual(el('site').value, 'example.com');
  assert.strictEqual(el('title').value, '');
  assert.ok(el('autofillStatus').textContent.includes('manually'));
  console.log('URL auto-fill (local parse only) OK:', el('autofillStatus').textContent);
  console.log('\nALL TESTS PASSED');
})().catch(e => { console.error(e); process.exit(1); });
