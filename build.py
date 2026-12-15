#!/usr/bin/env python3
import os, json, html
ROOT=os.path.join(os.path.dirname(__file__),'site')
BASE='https://citation-generator-88s.pages.dev'  # placeholder until domain chosen
CSS="""*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f3f4f1;color:#1c2420;line-height:1.55}
header{background:#fff;border-bottom:1px solid #e2e5df;padding:14px 20px;display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;z-index:5}
.logo{font-weight:800;font-size:20px;color:#14532d;text-decoration:none}nav a{margin-left:16px;color:#374151;text-decoration:none;font-size:15px}
main{max-width:880px;margin:0 auto;padding:28px 18px 60px}h1{font-size:40px;line-height:1.15;margin:10px 0}h2{margin-top:36px}.sub{color:#4b5563;font-size:18px}
.card{background:#fff;border:1px solid #e2e5df;border-radius:14px;padding:22px;margin:20px 0}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}.tabs button{padding:9px 16px;border:1px solid #cbd5c9;background:#fff;border-radius:999px;cursor:pointer;font-size:15px}
.tabs button.on{background:#14532d;color:#fff;border-color:#14532d}
label{display:block;font-size:13px;font-weight:600;color:#374151;margin:12px 0 4px}input,select{width:100%;padding:11px;border:1px solid #cbd5c9;border-radius:9px;font-size:16px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}@media(max-width:640px){.grid{grid-template-columns:1fr}h1{font-size:32px}}
.btn{background:#14532d;color:#fff;border:0;padding:13px 22px;border-radius:10px;font-size:16px;font-weight:700;cursor:pointer;margin:16px 8px 0 0}
.btn2{background:#fff;color:#14532d;border:1px solid #14532d;padding:12px 20px;border-radius:10px;font-size:15px;cursor:pointer;margin:16px 8px 0 0}
.out{background:#f8faf7;border:1px solid #e2e5df;border-radius:10px;padding:16px;margin-top:16px;min-height:60px}
.out .lbl{font-size:12px;font-weight:700;color:#6b7280;text-transform:uppercase;letter-spacing:.05em}
#list li{margin:8px 0}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}@media(max-width:720px){.cards{grid-template-columns:1fr}}
.price{font-size:36px;font-weight:800}.badge{background:#14532d;color:#fff;font-size:12px;padding:3px 9px;border-radius:999px;vertical-align:middle}
footer{background:#fff;border-top:1px solid #e2e5df;padding:28px 20px;margin-top:40px}footer .cols{max-width:880px;margin:0 auto;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
footer a{display:block;color:#4b5563;text-decoration:none;margin:6px 0;font-size:14px}@media(max-width:640px){footer .cols{grid-template-columns:1fr 1fr}}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #e2e5df;padding:9px;text-align:left;background:#fff}"""
JS=r"""
const $=id=>document.getElementById(id);
let style=window.DEFAULT_STYLE||'chicago';
function setStyle(s){style=s;document.querySelectorAll('.tabs button').forEach(b=>b.classList.toggle('on',b.dataset.s===s));gen();}
function authors(){return $('authors').value.split(';').map(a=>a.trim()).filter(Boolean).map(a=>{let p=a.split(',').map(x=>x.trim());return{last:p[0]||'',first:p[1]||''}})}
function initials(f){return f.split(/\s+/).filter(Boolean).map(w=>w[0].toUpperCase()+'.').join(' ')}
function sentence(t){return t?t.charAt(0).toUpperCase()+t.slice(1):t}
function gen(){
 const A=authors(),t=$('title').value.trim(),site=$('site').value.trim(),y=$('year').value.trim(),date=$('date').value.trim(),url=$('url').value.trim(),pub=$('publisher').value.trim(),vol=$('volume').value.trim(),pages=$('pages').value.trim(),src=$('src').value;
 let bib='',intext='';
 const last=A[0]?A[0].last:'';
 if(style==='apa'){
   let parts=A.map(a=>a.last+(a.first?', '+initials(a.first):''));let au=parts.length>1?parts.slice(0,-1).join(', ')+', & '+parts[parts.length-1]:parts[0]||'';
   if(A.length===1)au=A[0].last+(A[0].first?', '+initials(A[0].first):'');
   bib=(au?au+' ':'')+`(${y||'n.d.'}${date?', '+date:''}). ${sentence(t)}${t?'.':''} ${src==='journal'?site+(vol?', '+vol:'')+(pages?', '+pages:''):src==='book'?pub:site}${url?' '+url:''}`;
   intext=last?`(${last}, ${y||'n.d.'})`:'';
 }else if(style==='mla'){
   let au=A.length>2?A[0].last+', '+A[0].first+', et al.':A.map((a,i)=>i===0?a.last+', '+a.first:a.first+' '+a.last).join(', and ');
   bib=(au?au+'. ':'')+(src==='book'?`<i>${t}</i>. ${pub}, ${y}.`:`"${t}." <i>${site}</i>${src==='journal'&&vol?', vol. '+vol:''}${src==='journal'&&pages?', pp. '+pages:''}, ${date?date+' ':''}${y}${url?', '+url.replace(/^https?:\/\//,''):''}.`);
   intext=last?`(${last}${pages?' '+pages.split('-')[0]:''})`:'';
 }else if(style==='harvard'){
   let au=A.map(a=>a.last+', '+initials(a.first)).join(' and ');
   bib=(au?au+' ':'')+`(${y||'n.d.'}) ${src==='book'?`<i>${t}</i>. ${pub}.`:`'${t}', <i>${site}</i>${vol?', '+vol:''}${pages?', pp. '+pages:''}. ${url?'Available at: '+url:''}`}`;
   intext=last?`(${last}, ${y||'n.d.'})`:'';
 }else{ // chicago bibliography
   let au=A.map((a,i)=>i===0?a.last+', '+a.first:a.first+' '+a.last).join(', and ');
   bib=(au?au+'. ':'')+(src==='book'?`<i>${t}</i>. ${pub}, ${y}.`:src==='journal'?`"${t}." <i>${site}</i> ${vol} (${y})${pages?': '+pages:''}.${url?' '+url+'.':''}`:`"${t}." ${site}. ${date?date+', ':''}${y}.${url?' '+url+'.':''}`);
   intext=last?`(${last} ${y})`:'';
 }
 $('bib').innerHTML=bib||'Fill in the fields above to generate your citation.';
 $('intext').textContent=intext;
 window._bib=bib.replace(/<[^>]+>/g,'');
}
function copyBib(){navigator.clipboard.writeText(window._bib||'');$('msg').textContent='Copied!';}
function addToList(){let l=JSON.parse(localStorage.getItem('cites')||'[]');if(window._bib)l.push(window._bib);localStorage.setItem('cites',JSON.stringify(l));renderList();}
function renderList(){let l=JSON.parse(localStorage.getItem('cites')||'[]');$('list').innerHTML=l.map(c=>'<li>'+c.replace(/</g,'&lt;')+'</li>').join('')||'<li>No saved citations yet.</li>';}
function exportTxt(){let l=JSON.parse(localStorage.getItem('cites')||'[]');let b=new Blob([l.join('\n\n')],{type:'text/plain'});let a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='bibliography.txt';a.click();}
function clearList(){localStorage.removeItem('cites');renderList();}
document.addEventListener('input',gen);document.addEventListener('DOMContentLoaded',()=>{setStyle(style);renderList();});
"""
def tool(default):
    tabs=''.join(f'<button data-s="{s}" onclick="setStyle(\'{s}\')">{n}</button>' for s,n in [('chicago','Chicago'),('mla','MLA'),('apa','APA'),('harvard','Harvard')])
    return f"""<div class="card"><div class="tabs">{tabs}</div>
<label>Source type</label><select id="src"><option value="website">Website</option><option value="book">Book</option><option value="journal">Journal article</option></select>
<label>Author(s) — Last, First; separate multiple with ;</label><input id="authors" placeholder="Smith, Jane; Doe, John">
<label>Title of page / article / book</label><input id="title" placeholder="How to Cite a Website">
<div class="grid"><div><label>Website / journal name</label><input id="site" placeholder="Example Journal"></div>
<div><label>Publisher (books)</label><input id="publisher" placeholder="University Press"></div>
<div><label>Year</label><input id="year" placeholder="2026"></div>
<div><label>Date (e.g. December 15)</label><input id="date" placeholder="December 15"></div>
<div><label>Volume</label><input id="volume" placeholder="12"></div>
<div><label>Pages</label><input id="pages" placeholder="45-67"></div></div>
<label>URL</label><input id="url" placeholder="https://example.com/article">
<button class="btn" onclick="copyBib()">Copy citation</button><button class="btn2" onclick="addToList()">Add to bibliography</button><span id="msg"></span>
<div class="out"><div class="lbl">Bibliography entry</div><div id="bib"></div><div class="lbl" style="margin-top:12px">In-text citation</div><div id="intext"></div></div></div>
<div class="card"><h2 style="margin-top:0">Your bibliography</h2><ol id="list"></ol>
<button class="btn2" onclick="exportTxt()">Export .txt</button><button class="btn2" onclick="clearList()">Clear list</button>
<p>Saved in your browser on this device. No sign-up needed.</p></div>
<script>window.DEFAULT_STYLE='{default}';</script>"""
PAGES=[
 ('','Citation Generator — Chicago, MLA, APA & Harvard','Free citation generator for Chicago, MLA, APA and Harvard styles. Cite websites, books and journal articles, copy the bibliography entry and in-text citation instantly.','chicago',
  '<h2>One tool, four styles</h2><p>Chicago is our specialty, with full MLA, APA and Harvard support. Switch styles above — your source details carry over, so converting a bibliography between styles takes seconds.</p>'),
 ('chicago-citation-generator/','Chicago Citation Generator — Free Bibliography & Notes','Free Chicago citation generator (17th/18th edition bibliography style). Generate Chicago bibliography entries and author-date in-text citations for websites, books and journals.','chicago',
  '<h2>Chicago style, done right</h2><p>Chicago bibliography entries list the author surname first, put article and page titles in quotation marks, and italicize book and journal titles. Our generator follows the Chicago Manual of Style bibliography format for websites, books and journal articles.</p><h2>Example</h2><p>Smith, Jane. "How to Cite a Website." Example Journal. December 15, 2026. https://example.com/article.</p>'),
 ('mla-citation-generator/','MLA Citation Generator — Works Cited in Seconds','Free MLA 9 citation generator. Create Works Cited entries and in-text citations for websites, books and journal articles — no sign-up, copy and paste.','mla',
  '<h2>MLA 9 Works Cited</h2><p>MLA entries start with the author, put the source title in quotation marks (or italics for books), then the container — website or journal — followed by publication details and URL without https://.</p>'),
 ('apa-citation-generator/','APA Citation Generator — APA 7 References','Free APA 7 citation generator. Format reference list entries and in-text citations for websites, books and journal articles instantly.','apa',
  '<h2>APA 7 reference list</h2><p>APA references use author initials, the year in parentheses, sentence-case article titles, and DOIs or URLs at the end. In-text citations follow the (Author, Year) pattern.</p>'),
 ('harvard-referencing-generator/','Harvard Referencing Generator','Free Harvard referencing generator for websites, books and journal articles, with author-date in-text citations.','harvard',
  '<h2>Harvard author-date</h2><p>Harvard references combine author initials, year in parentheses, and "Available at" URLs for online sources.</p>'),
 ('bibliography-generator/','Bibliography Generator — Build a Full Reference List','Free bibliography generator: add citations in Chicago, MLA, APA or Harvard, build your reference list in the browser and export it as a text file.','chicago',
  '<h2>Build the whole list</h2><p>Generate each entry, click "Add to bibliography", and export the finished list. Your list is saved in your browser between visits.</p>'),
 ('works-cited-generator/','Works Cited Generator — MLA Bibliography Builder','Free Works Cited generator for MLA papers. Add sources, build your Works Cited page and export it.','mla',
  '<h2>Your Works Cited page</h2><p>MLA Works Cited entries are alphabetized by author surname. Add each source above and export the list for your paper.</p>'),
 ('website-citation-generator/','Website Citation Generator — Cite Any Web Page','Free website citation generator. Enter the author, page title, site name and URL to get Chicago, MLA, APA or Harvard citations for any web page.','chicago',
  '<h2>Citing websites</h2><p>For web pages, include the author if shown, the page title, the site name, the publication date and the full URL. No author? Start with the page title.</p>'),
]
GUIDES=[
 ('guides/chicago-vs-mla/','Chicago vs MLA: Which Citation Style Do You Need?','Chicago is common in history and publishing; MLA in literature and humanities courses. Compare bibliography formats side by side with examples.'),
 ('guides/how-to-cite-a-website/','How to Cite a Website in Chicago, MLA and APA','Step-by-step: what to include when citing a website in Chicago, MLA 9 and APA 7, with formatted examples for each style.'),
 ('guides/in-text-citations/','In-Text Citations Explained: Chicago, MLA, APA, Harvard','Author-date vs author-page: how in-text citations differ across Chicago, MLA, APA and Harvard, with examples.'),
]
def page(path,title,desc,body,default=None):
    canon=BASE+'/'+path
    ld={"@context":"https://schema.org","@type":"WebApplication","name":title,"url":canon,"applicationCategory":"EducationApplication","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}}
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow"><link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps(ld)}</script></head><body>
<header><a class="logo" href="/">CiteMaker</a><nav><a href="/chicago-citation-generator/">Chicago</a><a href="/mla-citation-generator/">MLA</a><a href="/apa-citation-generator/">APA</a><a href="/pricing/">Pricing</a></nav></header>
<main>{body}</main>
<footer><div class="cols"><div><strong>Generators</strong><a href="/chicago-citation-generator/">Chicago citation generator</a><a href="/mla-citation-generator/">MLA citation generator</a><a href="/apa-citation-generator/">APA citation generator</a><a href="/harvard-referencing-generator/">Harvard referencing</a></div>
<div><strong>Build a list</strong><a href="/bibliography-generator/">Bibliography generator</a><a href="/works-cited-generator/">Works cited generator</a><a href="/website-citation-generator/">Website citation generator</a></div>
<div><strong>Guides</strong><a href="/guides/chicago-vs-mla/">Chicago vs MLA</a><a href="/guides/how-to-cite-a-website/">How to cite a website</a><a href="/guides/in-text-citations/">In-text citations</a></div>
<div><strong>Company</strong><a href="/pricing/">Pricing</a><a href="/terms/">Terms</a><a href="/privacy/">Privacy</a><a href="/refund/">Refund policy</a><a href="/contact/">Contact</a></div></div>
<p style="max-width:880px;margin:20px auto 0;color:#6b7280;font-size:13px">Always check citations against your institution's style guide before submitting.</p></footer>
<script src="/assets/app.js"></script></body></html>"""
os.makedirs(ROOT+'/assets',exist_ok=True)
open(ROOT+'/assets/style.css','w').write(CSS); open(ROOT+'/assets/app.js','w').write(JS)
urls=[]
for path,title,desc,default,extra in PAGES:
    h1=title.split('—')[0].strip()
    body=f"<h1>{h1}</h1><p class='sub'>{desc}</p>"+tool(default)+extra+"""<h2>FAQ</h2><h3>Is this citation generator free?</h3><p>Yes — generating, copying and exporting citations is free with no sign-up.</p><h3>Which styles are supported?</h3><p>Chicago, MLA 9, APA 7 and Harvard, for websites, books and journal articles.</p>"""
    d=os.path.join(ROOT,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(page(path,title,desc,body)); urls.append(path)
for path,title,desc in GUIDES:
    body=f"<h1>{title}</h1><p class='sub'>{desc}</p><div class='card'><p>Use the free generator to format your sources:</p><p><a href='/chicago-citation-generator/'>Chicago</a> · <a href='/mla-citation-generator/'>MLA</a> · <a href='/apa-citation-generator/'>APA</a> · <a href='/harvard-referencing-generator/'>Harvard</a></p></div>"
    d=os.path.join(ROOT,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(page(path,title,desc,body)); urls.append(path)
pricing="""<h1>Pricing</h1><p class="sub">Generating citations is free. Paid plans for cloud saving and Word export are planned — coming soon.</p>
<div class="cards"><div class="card"><h3>Free</h3><div class="price">$0</div><ul><li>Unlimited Chicago / MLA / APA / Harvard citations</li><li>Bibliography list saved in your browser</li><li>Copy + TXT export</li></ul></div>
<div class="card"><h3>Monthly</h3><div class="price">$3.99<span style="font-size:16px">/mo</span></div><ul><li>Everything in Free</li><li>Cloud projects across devices (planned)</li><li>Word export (planned)</li></ul><p>Coming soon</p></div>
<div class="card"><h3>Yearly <span class="badge">Best value</span></h3><div class="price">$29<span style="font-size:16px">/yr</span></div><ul><li>Everything in Monthly</li><li>More projects (planned)</li><li>Priority support (planned)</li></ul><p>Coming soon</p></div></div>"""
for path,title,body in [('pricing/','Pricing',pricing),
 ('terms/','Terms of Service','<h1>Terms of Service</h1><p>CiteMaker provides a free citation formatting tool. Paid plans are planned and not yet available for purchase. Citations are generated from details you enter; verify formatting against your institution guide before submission. The service is provided as-is without warranty.</p>'),
 ('privacy/','Privacy Policy','<h1>Privacy Policy</h1><p>Citations you generate and save are stored only in your browser (localStorage) on your device. We do not receive or store your source details. Clearing your browser data deletes your saved list.</p>'),
 ('refund/','Refund Policy','<h1>Refund Policy</h1><p>Paid plans are planned and not yet sold, so no charges exist to refund. When paid plans launch, this policy will describe refund terms before any purchase is possible.</p>'),
 ('contact/','Contact','<h1>Contact</h1><p>Email us at hello@citationmaker.io for questions or corrections.</p>')]:
    d=os.path.join(ROOT,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(page(path,title+' — CiteMaker',title,body)); urls.append(path)
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'<url><loc>{BASE}/{u}</loc></url>' for u in urls)+'\n</urlset>'
open(ROOT+'/sitemap.xml','w').write(sm)
open(ROOT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
open(ROOT+'/llms.txt','w').write('# CiteMaker\nFree Chicago, MLA, APA and Harvard citation generator.\n'+'\n'.join(BASE+'/'+u for u in urls)+'\n')
print('pages',len(urls))
