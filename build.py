#!/usr/bin/env python3
import os, json, html
ROOT=os.path.join(os.path.dirname(__file__),'site')
BASE='https://chicagocitation.online'
CSS="""*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#faf7f2;color:#1c2420;line-height:1.55}
header{background:#fff;border-bottom:1px solid #e2e5df;padding:14px 20px;display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;z-index:5}
.logo{font-weight:800;font-size:20px;color:#b3402a;font-family:Newsreader,Georgia,serif;text-decoration:none}nav a{margin-left:16px;color:#374151;text-decoration:none;font-size:15px}
main{max-width:880px;margin:0 auto;padding:28px 18px 60px}h1{font-family:Newsreader,Georgia,serif;font-size:42px;line-height:1.15;margin:10px 0}h2{margin-top:36px}.sub{color:#4b5563;font-size:18px}
.card{background:#fff;border:1px solid #e2e5df;border-radius:14px;padding:22px;margin:20px 0}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}.tabs button{padding:9px 16px;border:1px solid #cbd5c9;background:#fff;border-radius:999px;cursor:pointer;font-size:15px}
.tabs button.on{background:#b3402a;color:#fff;border-color:#b3402a}
label{display:block;font-size:13px;font-weight:600;color:#374151;margin:12px 0 4px}input,select{width:100%;padding:11px;border:1px solid #cbd5c9;border-radius:9px;font-size:16px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}@media(max-width:640px){.grid{grid-template-columns:1fr}h1{font-size:32px}}
.btn{background:#b3402a;color:#fff;border:0;padding:13px 22px;border-radius:10px;font-size:16px;font-weight:700;cursor:pointer;margin:16px 8px 0 0}
.btn2{background:#fff;color:#b3402a;border:1px solid #b3402a;padding:12px 20px;border-radius:10px;font-size:15px;cursor:pointer;margin:16px 8px 0 0}
.out{background:#fffdf8;font-family:Newsreader,Georgia,serif;font-size:18px;border:1px solid #e2e5df;border-radius:10px;padding:16px;margin-top:16px;min-height:60px}
.out .lbl{font-size:12px;font-weight:700;color:#b3402a;text-transform:uppercase;letter-spacing:.05em}
#list li{margin:8px 0}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}@media(max-width:720px){.cards{grid-template-columns:1fr}}
.price{font-size:36px;font-weight:800}.badge{background:#b3402a;color:#fff;font-size:12px;padding:3px 9px;border-radius:999px;vertical-align:middle}
footer{background:#fff;border-top:1px solid #e2e5df;padding:28px 20px;margin-top:40px}footer .cols{max-width:880px;margin:0 auto;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
footer a{display:block;color:#4b5563;text-decoration:none;margin:6px 0;font-size:14px}@media(max-width:640px){footer .cols{grid-template-columns:1fr 1fr}}
[hidden]{display:none!important}.copybtn{float:right;background:#fff;border:1px solid #cbd5c9;border-radius:999px;padding:4px 12px;cursor:pointer;font-size:13px;color:#b3402a}.status{margin-top:8px;font-size:14px}.hint{color:#6b7280;font-size:13px;margin-top:6px}.proof{border-left:3px solid #b3402a}.missing{color:#b3402a;font-weight:700}.basis{font-size:13px;color:#6b7280;font-family:system-ui;margin-top:12px;border-top:1px dashed #ddd;padding-top:8px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #e2e5df;padding:9px;text-align:left;background:#fff}
#accountSlot{margin-left:16px;font-size:15px}.avatar{width:28px;height:28px;border-radius:50%;vertical-align:middle;margin-right:6px}
.planpill{background:#b3402a;color:#fff;font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;margin-left:6px;vertical-align:middle}
.planpill.free{background:#e2e5df;color:#374151}textarea{width:100%;padding:11px;border:1px solid #cbd5c9;border-radius:9px;font-size:15px;font-family:inherit}
button[disabled]{opacity:.55;cursor:not-allowed}.proj{border:1px solid #e2e5df;border-radius:10px;padding:14px;margin:10px 0;background:#fff}
.trust{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;background:#fff;border:1px solid #e2e5df;border-radius:10px;padding:10px 14px;margin:14px 0;font-size:14px;color:#374151}.trust a{color:#b3402a;font-weight:600;text-decoration:none}.trust b{color:#1c2420}
.cta-row{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 4px}.cta-row .btn,.cta-row .btn2{margin:0;text-decoration:none;display:inline-block}
.leadbox{max-width:880px;margin:24px auto 0;background:#fffdf8;border:1px solid #e2e5df;border-radius:12px;padding:16px}.leadbox form{display:flex;gap:8px;flex-wrap:wrap}.leadbox input{flex:1;min-width:220px}.leadbox .btn{margin:0}
@media(max-width:720px){header{flex-wrap:wrap;padding:10px 14px;gap:6px}nav{display:flex;overflow-x:auto;white-space:nowrap;width:100%;padding-bottom:4px;-webkit-overflow-scrolling:touch}nav a{margin:0 14px 0 0;font-size:14px}#accountSlot{margin-left:0}main{padding:18px 14px 48px}.sub{font-size:16px}.card{padding:16px}}"""
JS=r"""
const $=id=>document.getElementById(id);
let style=window.DEFAULT_STYLE||'chicago';
function setStyle(s){style=s;document.querySelectorAll('.tabs button').forEach(b=>b.classList.toggle('on',b.dataset.s===s));const c=$('chicagoControls');if(c)c.hidden=s!=='chicago';gen();}
function esc(x){return String(x||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
function plain(h){return String(h||'').replace(/<[^>]+>/g,'').replace(/&quot;/g,'"').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&')}
function authors(){return $('authors').value.split(';').map(a=>a.trim()).filter(Boolean).map(a=>{let p=a.split(',').map(x=>x.trim());return{last:p[0]||'',first:p.slice(1).join(', ')||''}})}
function initials(f){return f.split(/\s+/).filter(Boolean).map(w=>w[0].toUpperCase()+'.').join(' ')}
function sentence(t){return t?t.charAt(0).toUpperCase()+t.slice(1):t}
function joinAnd(list){if(list.length<2)return list[0]||'';if(list.length===2)return list[0]+' and '+list[1];return list.slice(0,-1).join(', ')+', and '+list[list.length-1]}
function natural(a){return esc((a.first?a.first+' ':'')+a.last)}
function inverted(a){return esc(a.last+(a.first?', '+a.first:''))}
// Chicago author thresholds: 17th notes/text up to 3, bibliography up to 10 (then first 7 + et al.);
// 18th notes/text up to 2, bibliography/reference list up to 6 (then first 3 + et al.).
function bibAuthors(A,ed){if(!A.length)return'';let list=A,etal=false;const cap=ed==='18'?6:10,keep=ed==='18'?3:7;if(A.length>cap){list=A.slice(0,keep);etal=true}const names=list.map((a,i)=>i?natural(a):inverted(a));return etal?names.join(', ')+', et al.':(names.length===2?names[0]+', and '+names[1]:joinAnd(names))}
function noteAuthors(A,ed){if(!A.length)return'';const cap=ed==='18'?2:3;if(A.length>cap)return natural(A[0])+' et al.';return joinAnd(A.map(natural))}
function shortAuthors(A,ed){if(!A.length)return'';const cap=ed==='18'?2:3;if(A.length>cap)return esc(A[0].last)+' et al.';return joinAnd(A.map(a=>esc(a.last)))}
function shortTitle(t){let main=String(t||'').split(':')[0].trim().replace(/^(the|a|an)\s+/i,'');let w=main.split(/\s+/).filter(Boolean);if(w.length<=4)return main;w=w.slice(0,4);while(w.length>1&&/^(a|an|the|of|and|or|to|in|on|for)$/i.test(w[w.length-1]))w.pop();return w.join(' ')}
function chicago(f){
 const ed=f.edition,sys=f.system,A=f.A,t=esc(f.t),st=esc(f.shortTitle||shortTitle(f.t)),site=esc(f.site),y=esc(f.y),date=esc(f.date),pub=esc(f.pub),place=esc(f.place),vol=esc(f.vol),issue=esc(f.issue),pages=esc(f.pages),cited=esc(f.cited);
 const doiUrl=f.doi?(f.doi.startsWith('http')?f.doi:'https://doi.org/'+f.doi.replace(/^doi:\s*/i,'')):'';
 const loc=esc(doiUrl||f.url);
 const bibAu=bibAuthors(A,ed),noteAu=noteAuthors(A,ed),shortAu=shortAuthors(A,ed);
 const auDot=bibAu?(bibAu.endsWith('.')?bibAu+' ':bibAu+'. '):'';
 const page=cited||'[page]';
 // 17th: Place: Publisher. 18th: place omitted for books (post-1900 rule applied generally here).
 const pubPart=pub?((ed==='17'&&place)?place+': '+pub:pub):'';
 const pubYear=pubPart?(y?pubPart+', '+y:pubPart):y;
 const dateFull=date&&y?date+', '+y:(date||y);
 let full='',short='',bib='',ref='',intext='';
 if(f.src==='book'||f.src==='thesis'){
   const paren=pubYear?' ('+pubYear+')':'';
   full=(noteAu?noteAu+', ':'')+'<i>'+t+'</i>'+paren+', '+page+'.'+(loc?' '+loc+'.':'');
   short=(shortAu?shortAu+', ':'')+'<i>'+st+'</i>, '+page+'.';
   bib=auDot+['<i>'+t+'</i>',pubYear,loc].filter(Boolean).join('. ')+'.';
   ref=auDot+[y,'<i>'+t+'</i>',pubPart,loc].filter(Boolean).join('. ')+'.';
 }else if(['journal','magazine','conference','chapter'].includes(f.src)){
   const jBib='<i>'+site+'</i>'+(vol?' '+vol:'')+(issue?', no. '+issue:'')+(y?' ('+y+')':'')+(pages?': '+pages:'');
   const jRef='<i>'+site+'</i>'+(vol?' '+vol:'')+(issue?' ('+issue+')':'')+(pages?': '+pages:'');
   const jNote='<i>'+site+'</i>'+(vol?' '+vol:'')+(issue?', no. '+issue:'')+(y?' ('+y+')':'')+': '+(cited||pages||'[page]');
   full=(noteAu?noteAu+', ':'')+'"'+t+'," '+(site?jNote:(cited||pages||'[page]'))+(loc?', '+loc:'')+'.';
   short=(shortAu?shortAu+', ':'')+'"'+st+'," '+page+'.';
   bib=(auDot+'"'+t+'." '+[site?jBib:'',loc].filter(Boolean).join('. ')).trim();if(!bib.endsWith('.'))bib+='.';
   ref=(auDot+(y?y+'. ':'')+'"'+t+'." '+[site?jRef:'',loc].filter(Boolean).join('. ')).trim();if(!ref.endsWith('.'))ref+='.';
 }else{ // website
   full=(noteAu?noteAu+', ':'')+'"'+t+'," '+[site,dateFull,loc].filter(Boolean).join(', ')+'.';
   short=(shortAu?shortAu+', ':'')+'"'+st+'."';
   bib=(auDot+'"'+t+'." '+[site,dateFull,loc].filter(Boolean).join('. ')).trim();if(!bib.endsWith('.'))bib+='.';
   ref=(auDot+(y?y+'. ':'')+'"'+t+'." '+[site,date,loc].filter(Boolean).join('. ')).trim();if(!ref.endsWith('.'))ref+='.';
 }
 const who=shortAu||(f.src==='book'?'<i>'+st+'</i>':'"'+st+'"');
 intext='('+who+(y?' '+y:'')+(cited?', '+cited:'')+')';
 return{full:full,short:short,bib:sys==='author-date'?ref:bib,intext:intext};
}
function gen(){
 if(!$('title'))return; // guide/legal pages have no tool
 const f={A:authors(),t:$('title').value.trim(),site:$('site').value.trim(),y:$('year').value.trim(),date:$('date').value.trim(),url:$('url').value.trim(),pub:$('publisher').value.trim(),place:$('place').value.trim(),vol:$('volume').value.trim(),issue:$('issue').value.trim(),pages:$('pages').value.trim(),cited:$('citedPage').value.trim(),doi:$('doi').value.trim(),shortTitle:$('shortTitle').value.trim(),src:$('src').value,system:$('chiSystem').value,edition:$('chiEdition').value};
 const A=f.A,t=esc(f.t),site=esc(f.site),y=esc(f.y),date=esc(f.date),url=esc(f.url),pub=esc(f.pub),vol=esc(f.vol),pages=esc(f.pages),src=f.src;
 let bib='',intext='',full='',short='';
 const last=A[0]?esc(A[0].last):'';
 if(!f.t&&!A.length){bib='Fill in the fields above to generate your citation.';}
 else if(style==='apa'){
   let parts=A.map(a=>esc(a.last)+(a.first?', '+initials(a.first):''));let au=parts.length>1?parts.slice(0,-1).join(', ')+', &amp; '+parts[parts.length-1]:parts[0]||'';
   const doiUrl=f.doi?'https://doi.org/'+esc(f.doi.replace(/^doi:\s*/i,'')):'';
   const pg=pages?pages.replace('-','\u2013'):'';
   let container='';
   if(src==='journal'||src==='conference')container='<i>'+site+'</i>'+(vol?', <i>'+vol+'</i>'+(f.issue?'('+esc(f.issue)+')':''):'')+(pg?', '+pg:'')+'.';
   else if(src==='book')container=pub?pub+'.':'';
   else if(src==='chapter')container=(site?'In <i>'+site+'</i>'+(pg?' (pp. '+pg+')':'')+'. ':'')+(pub?pub+'.':'');
   else container=site?site+'.':'';
   const titlePart=(src==='book')?'<i>'+sentence(t)+'</i>.':sentence(t)+(t?'.':'');
   bib=(au?au+' ':'')+'('+(y||'n.d.')+(date?', '+date:'')+'). '+titlePart+' '+container+((doiUrl||url)?' '+(doiUrl||url):'');
   bib=bib.replace(/\s+/g,' ').trim();
   const etal=A.length>=3?' et al.':A.length===2?' &amp; '+esc(A[1].last):'';
   intext=last?'Parenthetical: ('+last+etal+', '+(y||'n.d.')+(f.cited?', p. '+esc(f.cited):'')+') \u00b7 Narrative: '+last+(A.length===2?' and '+esc(A[1].last):etal)+' ('+(y||'n.d.')+')':'';
 }else if(style==='mla'){
   let au=A.length>2?esc(A[0].last)+', '+esc(A[0].first)+', et al.':A.map((a,i)=>i===0?inverted(a):natural(a)).join(', and ');
   bib=(au?au+'. ':'')+(src==='book'?'<i>'+t+'</i>. '+pub+(pub&&y?', ':'')+y+'.':'"'+t+'." <i>'+site+'</i>'+(src==='journal'&&vol?', vol. '+vol:'')+(src==='journal'&&pages?', pp. '+pages:'')+', '+(date?date+' ':'')+y+(url?', '+url.replace(/^https?:\/\//,''):'')+'.');
   intext=last?'('+last+(f.cited?' '+esc(f.cited):pages?' '+esc(pages.split('-')[0]):'')+')':'';
 }else if(style==='harvard'){
   let au=A.map(a=>esc(a.last)+', '+initials(a.first)).join(' and ');
   bib=(au?au+' ':'')+'('+(y||'n.d.')+') '+(src==='book'?'<i>'+t+'</i>. '+pub+'.':"'"+t+"', <i>"+site+'</i>'+(vol?', '+vol:'')+(pages?', pp. '+pages:'')+'. '+(url?'Available at: '+url:''));bib=bib.trim();
   intext=last?'('+last+', '+(y||'n.d.')+')':'';
 }else if(['ieee','ama','acs','asa','cse','turabian','bluebook','vancouver'].includes(style)){
   const doi=f.doi?f.doi.replace(/^doi:\s*/i,''):'';
   const auInit=A.map(a=>initials(a.first)+' '+esc(a.last)).join(' and '); // J. Smith
   const auInitComma=A.map(a=>esc(a.last)+' '+initials(a.first).replace(/\./g,'')).join(', '); // Smith J (AMA/CSE)
   const auAcs=A.map(a=>esc(a.last)+', '+initials(a.first)).join('; '); // Smith, J.
   const auFull=A.map((a,i)=>i===0?inverted(a):natural(a)).join(', and '); // Smith, Jane, and John Doe
   const auNatural=joinAnd(A.map(natural));
   const pg=pages?pages.replace('-','–'):'';
   if(style==='ieee'){
     if(src==='journal'||src==='conference')bib='[1] '+(auInit?auInit+', ':'')+'"'+t+'," <i>'+site+'</i>'+(vol?', vol. '+vol:'')+(f.issue?', no. '+f.issue:'')+(pg?', pp. '+pg:'')+(y?', '+y:'')+(doi?', doi: '+esc(doi):'')+'.';
     else if(src==='book')bib='[1] '+(auInit?auInit+', ':'')+'<i>'+t+'</i>. '+(pub?pub+', ':'')+y+'.';
     else bib='[1] '+(auInit?auInit+', ':'')+'"'+t+'," '+(site?site+'. ':'')+(url?'[Online]. Available: '+url:'');
     intext='[1]';
   }else if(style==='ama'){
     if(src==='journal')bib=(auInitComma?auInitComma+'. ':'')+sentence(t)+'. <i>'+site+'</i>. '+(y||'')+(vol?';'+vol:'')+(f.issue?'('+f.issue+')':'')+(pages?':'+pages:'')+'.'+(doi?' doi:'+esc(doi):'');
     else if(src==='book')bib=(auInitComma?auInitComma+'. ':'')+'<i>'+t+'</i>. '+(pub?pub+'; ':'')+y+'.';
     else bib=(auInitComma?auInitComma+'. ':'')+sentence(t)+'. '+(site?site+'. ':'')+(date?'Published '+date+(y?', '+y:'')+'. ':'')+(url?url:'');
     intext='¹ (superscript number, in order of first mention)';
   }else if(style==='acs'){
     if(src==='journal')bib=(auAcs?auAcs+' ':'')+sentence(t)+'. <i>'+site+'</i> <b>'+y+'</b>'+(vol?', <i>'+vol+'</i>':'')+(f.issue?' ('+f.issue+')':'')+(pg?', '+pg:'')+'.'+(doi?' DOI: '+esc(doi)+'.':'');
     else if(src==='book')bib=(auAcs?auAcs+' ':'')+'<i>'+t+'</i>; '+(pub?pub+(f.place?': '+esc(f.place):'')+', ':'')+y+'.';
     else bib=(auAcs?auAcs+' ':'')+sentence(t)+'. '+(site?site+'. ':'')+(url?url+' (accessed '+(date?date+', ':'')+y+').':'');
     intext=last?'('+last+', '+(y||'')+') — or superscript number, per journal':'';
   }else if(style==='asa'){
     if(src==='journal')bib=(auFull?auFull+'. ':'')+(y?y+'. ':'')+'"'+t+'." <i>'+site+'</i>'+(vol?' '+vol:'')+(f.issue?'('+f.issue+')':'')+(pages?':'+pages:'')+'.'+(doi?' doi: '+esc(doi)+'.':'');
     else if(src==='book')bib=(auFull?auFull+'. ':'')+(y?y+'. ':'')+'<i>'+t+'</i>. '+(f.place?esc(f.place)+': ':'')+pub+'.';
     else bib=(auFull?auFull+'. ':'')+(y?y+'. ':'')+'"'+t+'." '+(site?site+'. ':'')+(url?'Retrieved '+(date?date+', ':'')+y+' ('+url+').':'');
     intext=last?'('+last+' '+(y||'')+(f.cited?':'+esc(f.cited):'')+')':'';
   }else if(style==='cse'){
     if(src==='journal')bib=(auInitComma?auInitComma+'. ':'')+(y?y+'. ':'')+sentence(t)+'. <i>'+site+'</i>. '+(vol?vol:'')+(f.issue?'('+f.issue+')':'')+(pages?':'+pages:'')+'.'+(doi?' doi:'+esc(doi):'');
     else if(src==='book')bib=(auInitComma?auInitComma+'. ':'')+(y?y+'. ':'')+'<i>'+t+'</i>. '+(f.place?esc(f.place)+': ':'')+pub+'.';
     else bib=(auInitComma?auInitComma+'. ':'')+(y?y+'. ':'')+sentence(t)+'. '+(site?site+'; ':'')+(url?'[accessed '+(date?date+' ':'')+y+']. '+url:'');
     intext=last?'('+last+' '+(y||'')+') — name-year system':'';
   }else if(style==='turabian'){
     if(src==='journal')bib=(auFull?auFull+'. ':'')+'"'+t+'." <i>'+site+'</i>'+(vol?' '+vol:'')+(f.issue?', no. '+f.issue:'')+(y?' ('+y+')':'')+(pages?': '+pages:'')+'.'+(doi?' https://doi.org/'+esc(doi)+'.':url?' '+url+'.':'');
     else if(src==='book')bib=(auFull?auFull+'. ':'')+'<i>'+t+'</i>. '+(pub?pub+', ':'')+y+'.';
     else bib=(auFull?auFull+'. ':'')+'"'+t+'." '+(site?site+'. ':'')+(date?date+', ':'')+(y?y+'. ':'')+(url?url+'.':'');
     intext=(auNatural?auNatural+', ':'')+(src==='book'?'<i>'+t+'</i>':'"'+t+'"')+(pub||y?' ('+[pub,y].filter(Boolean).join(', ')+')':'')+(f.cited?', '+esc(f.cited):'')+'. — footnote form';
   }else if(style==='vancouver'){
     if(src==='journal')bib='1. '+(auInitComma?auInitComma+'. ':'')+sentence(t)+'. '+site+'. '+(y||'')+(vol?';'+vol:'')+(f.issue?'('+f.issue+')':'')+(pages?':'+pages:'')+'.'+(doi?' doi:'+esc(doi):'');
     else if(src==='book')bib='1. '+(auInitComma?auInitComma+'. ':'')+t+'. '+(f.place?esc(f.place)+': ':'')+(pub?pub+'; ':'')+y+'.';
     else bib='1. '+(auInitComma?auInitComma+'. ':'')+sentence(t)+' [Internet]. '+(site?site+'; ':'')+(y?y+' ':'')+(date?'[cited '+date+']. ':'')+(url?'Available from: '+url:'');
     intext='(1) — numbered in order of first mention';
   }else{ // bluebook
     if(src==='journal')bib=(auNatural?auNatural+', ':'')+'<i>'+t+'</i>'+(vol?', '+vol:'')+' '+(site?site:'')+(pages?' '+pages.split('-')[0]:'')+(y?' ('+y+')':'')+'.';
     else if(src==='book')bib=(auNatural?auNatural+', ':'')+'<i>'+t+'</i>'+(f.cited?' '+esc(f.cited):'')+(y?' ('+y+')':'')+'.';
     else bib=(auNatural?auNatural+', ':'')+'<i>'+t+'</i>'+(site?', '+site:'')+(date||y?' ('+[date,y].filter(Boolean).join(', ')+')':'')+(url?', '+url:'')+'.';
     intext=last?last+', <i>supra</i> note [n]':'';
   }
 }else{
   const c=chicago(f);bib=c.bib;intext=c.intext;full=c.full;short=c.short;
 }
 const isNotes=style==='chicago'&&f.system==='notes';
 $('fullWrap').hidden=!isNotes;$('shortWrap').hidden=!isNotes;$('intextWrap').hidden=isNotes;
 $('bibLabel').textContent=style==='chicago'?(f.system==='author-date'?'Reference list entry':'Bibliography entry'):style==='apa'?'Reference list entry':style==='mla'?'Works Cited entry':['ieee','ama','vancouver'].includes(style)?'References entry':['asa','turabian'].includes(style)?'Bibliography / reference entry':'Reference list entry';
 $('fullnote').innerHTML=full;$('shortnote').innerHTML=short;
 $('bib').innerHTML=bib;$('intext').innerHTML=intext;
 const req={book:['authors','title','publisher','year'],journal:['authors','title','site','year'],website:['title','site','url'],chapter:['authors','title','site','publisher','year','pages'],newspaper:['title','site','date','year'],magazine:['authors','title','site','year'],thesis:['authors','title','publisher','year'],conference:['authors','title','site','year']}[src]||['title'];
 const vals={authors:f.A.length?'x':'',title:f.t,site:f.site,publisher:f.pub,year:f.y,date:f.date,url:f.url||f.doi,pages:f.pages};
 const miss=req.filter(k=>!vals[k]);
 if($('missing'))$('missing').textContent=miss.length?('Missing — not guessed: '+miss.join(', ')):'';
 if($('basis'))$('basis').textContent='Rule basis: '+(style==='chicago'?('Chicago '+(f.edition==='18'?'18th (2024)':'17th (2017)')+' · '+(f.system==='notes'?'Notes & Bibliography':'Author-Date')):style.toUpperCase())+' · '+src+' · Verify against your institution guide.';
 window._outs={full:plain(full),short:plain(short),bib:plain(bib),intext:plain(intext)};
 window._bib=window._outs.bib;
}
async function copyOut(key){
 const text=(window._outs&&window._outs[key])||'';
 if(!text){$('msg').textContent='Nothing to copy yet — fill in the source first.';return}
 try{await navigator.clipboard.writeText(text);$('msg').textContent='Copied!';}
 catch(e){const ta=document.createElement('textarea');ta.value=text;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');$('msg').textContent='Copied!';}catch(e2){$('msg').textContent='Copy failed — select the text and copy manually.';}ta.remove();}
}
function copyBib(){copyOut('bib')}
function addToList(){let l=JSON.parse(localStorage.getItem('cites')||'[]');if(window._bib&&!window._bib.startsWith('Fill in'))l.push(window._bib);localStorage.setItem('cites',JSON.stringify(l));renderList();}
function renderList(){if(!$('list'))return;let l=JSON.parse(localStorage.getItem('cites')||'[]');$('list').innerHTML=l.map(c=>'<li>'+esc(c)+'</li>').join('')||'<li>No saved citations yet.</li>';}
function exportTxt(){let l=JSON.parse(localStorage.getItem('cites')||'[]');let b=new Blob([l.join('\n\n')],{type:'text/plain'});let a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='bibliography.txt';a.click();}
function clearList(){localStorage.removeItem('cites');renderList();}
// --- DOI / ISBN / URL auto-fill ---
function setStatus(msg,isErr){const el=$('autofillStatus');el.textContent=msg;el.style.color=isErr?'#b3122b':'#b3402a';}
function setField(id,v){if(v!==undefined&&v!==null&&String(v).trim()!=='')$(id).value=String(v).trim();}
function clearSource(){['authors','title','shortTitle','site','publisher','place','year','date','volume','issue','pages','url','doi'].forEach(id=>{$(id).value=''});}
async function fetchJson(url){
 const ctl=new AbortController();const timer=setTimeout(()=>ctl.abort(),12000);
 try{const r=await fetch(url,{signal:ctl.signal,headers:{'Accept':'application/json'}});
   if(r.status===404)return{notFound:true};
   if(!r.ok)throw new Error('HTTP '+r.status);
   return{data:await r.json()};}
 finally{clearTimeout(timer);}
}
const MONTHS=['January','February','March','April','May','June','July','August','September','October','November','December'];
async function fillFromDoi(doi){
 setStatus('Looking up DOI '+doi+' on Crossref…');
 const res=await fetchJson('https://api.crossref.org/works/'+encodeURIComponent(doi)+'?mailto=hello@chicagocitation.online');
 if(res.notFound){setStatus('Crossref has no record for DOI '+doi+'. Check the DOI, or enter the details manually.',true);return}
 const m=res.data&&res.data.message;
 if(!m){setStatus('Crossref returned no usable metadata for that DOI. Please enter the details manually.',true);return}
 clearSource();
 const type=m.type||'';
 $('src').value=type.includes('journal')?'journal':(type.includes('book')||type==='monograph')?'book':(m['container-title']&&m['container-title'][0]?'journal':'website');
 setField('authors',(m.author||[]).map(a=>a.family?(a.family+(a.given?', '+a.given:'')):(a.name||'')).filter(Boolean).join('; '));
 setField('title',[m.title&&m.title[0],m.subtitle&&m.subtitle[0]].filter(Boolean).join(': '));
 setField('site',m['container-title']&&m['container-title'][0]);
 setField('publisher',m.publisher);
 setField('volume',m.volume);setField('issue',m.issue);setField('pages',m.page);
 setField('doi',m.DOI||doi);setField('url',m.URL);
 const dp=((m.issued||m.published||m['published-print']||m['published-online']||{})['date-parts']||[])[0]||[];
 if(dp[0])setField('year',dp[0]);
 if(dp[1]&&dp[2])setField('date',MONTHS[dp[1]-1]+' '+dp[2]);
 gen();
 const warn=(type&&!type.includes('journal')&&!type.includes('book')&&type!=='monograph')?' Crossref type is "'+type+'", which we mapped to the closest source type — check it.':'';
 setStatus('Filled from Crossref. Please check every field against the source before citing.'+warn);
}
async function fillFromIsbn(isbn){
 setStatus('Looking up ISBN '+isbn+' on Open Library…');
 const res=await fetchJson('https://openlibrary.org/isbn/'+encodeURIComponent(isbn)+'.json');
 if(res.notFound){setStatus('Open Library has no record for ISBN '+isbn+'. Check the ISBN, or enter the book details manually.',true);return}
 const m=res.data;
 if(!m||!m.title){setStatus('Open Library returned no usable metadata for that ISBN. Please enter the details manually.',true);return}
 clearSource();$('src').value='book';
 setField('title',[m.title,m.subtitle].filter(Boolean).join(': '));
 setField('publisher',m.publishers&&m.publishers[0]);
 setField('place',m.publish_places&&m.publish_places[0]);
 const yr=String(m.publish_date||'').match(/\d{4}/);if(yr)setField('year',yr[0]);
 let names=[],authorFailed=false;
 const keys=(m.authors||[]).map(a=>a.key).filter(Boolean).slice(0,10);
 const results=await Promise.all(keys.map(k=>fetchJson('https://openlibrary.org'+k+'.json').catch(()=>{authorFailed=true;return{}})));
 results.forEach(r=>{const n=r.data&&r.data.name;if(n){if(n.includes(','))names.push(n);else{const w=n.trim().split(/\s+/);names.push(w.length>1?w[w.length-1]+', '+w.slice(0,-1).join(' '):n);}}});
 setField('authors',names.join('; '));
 gen();
 setStatus('Filled from Open Library. Please check every field against the title page.'+(authorFailed||!names.length?' Author lookup was incomplete — add the author manually.':''));
}
function fillFromUrl(raw){
 let u=raw;if(!/^https?:\/\//i.test(u))u='https://'+u;
 let host='';try{host=new URL(u).hostname.replace(/^www\./,'');}catch(e){setStatus('That does not look like a valid URL, DOI or ISBN. Check it and try again.',true);return}
 clearSource();$('src').value='website';
 setField('url',u);setField('site',host);gen();
 setStatus('URL filled and site name guessed from the domain ('+host+'). Browsers cannot fetch the page title from another site, so please add the page title, author and date manually — and check the site name.',true);
}
async function autofill(){
 const raw=$('autofill').value.trim();
 if(!raw){setStatus('Paste a DOI, ISBN or URL first.',true);return}
 const doiMatch=raw.match(/10\.\d{4,9}\/[^\s]+/i);
 try{
   if(doiMatch){await fillFromDoi(doiMatch[0].replace(/[.,;]+$/,''));return}
   const isbn=raw.replace(/^isbn[:\s]*/i,'').replace(/[-\s]/g,'').toUpperCase();
   if(/^\d{9}[\dX]$/.test(isbn)||/^97[89]\d{10}$/.test(isbn)){await fillFromIsbn(isbn);return}
   if(/^https?:\/\//i.test(raw)||/^[\w-]+(\.[\w-]+)+(\/\S*)?$/.test(raw)){fillFromUrl(raw);return}
   setStatus('Could not recognize that as a DOI, ISBN or URL. Paste one of those, or enter the details manually.',true);
 }catch(e){
   setStatus('Lookup failed ('+(e&&e.name==='AbortError'?'timed out':(e&&e.message)||'network error')+'). Nothing was filled — check your connection and try again, or enter the details manually.',true);
 }
}

// --- Account / Pro ----------------------------------------------------------
window._me=null;
async function initAccount(){
 const slot=$('accountSlot');
 try{
  const r=await fetch('/api/auth/me');
  if(r.ok){window._me=await r.json();}
 }catch(e){}
 if(slot){
  if(window._me){
   const plan=window._me.plan==='pro'?('Pro '+(window._me.tier==='yearly'?'Yearly':'Monthly')):'Free';
   slot.innerHTML='<a href="/account/">'+(window._me.picture?'<img class="avatar" src="'+esc(window._me.picture)+'" alt="">':'')+esc(window._me.name||window._me.email)+'<span class="planpill'+(window._me.plan==='pro'?'':' free')+'">'+plan+'</span></a>';
  }else{
   slot.innerHTML='<a href="/api/auth/google/start?returnTo='+encodeURIComponent(location.pathname)+'">Sign in</a>';
  }
 }
 initPricing();
 if($('accountPanel'))loadAccount();
}
async function initPricing(){
 const buyM=$('buy-monthly'),buyY=$('buy-yearly');
 if(buyM&&buyY){
  try{
   const st=await (await fetch('/api/pay/status',{cache:'no-store'})).json();
   if(st.ready){
    buyM.disabled=false;buyY.disabled=false;
    buyM.textContent='Upgrade — $4.99/mo';buyY.textContent='Upgrade — $39/yr';
    if($('payStatus'))$('payStatus').textContent=st.test_mode?'Checkout is in test mode while payment review completes.':'Secure checkout by Waffo. Cancel anytime; access continues to the end of the paid period.';
   }else if($('payStatus')){$('payStatus').textContent='Pro checkout is temporarily unavailable — generation stays free and unlimited meanwhile. Please try again later.';}
  }catch(e){}
 }
}
async function checkout(plan){
 if(!window._me){location.href='/api/auth/google/start?returnTo=/pricing/';return}
 const btn=$('buy-'+plan);if(btn){btn.disabled=true;btn.textContent='Opening checkout…';}
 try{
  const r=await fetch('/api/waffo/checkout',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({plan})});
  const d=await r.json().catch(()=>({}));
  if(r.ok&&d.checkout_url){location.href=d.checkout_url;return}
  alert(d.error==='test_mode_owner_only'?'Checkout is in test mode while payment review completes. Please check back soon.':'Checkout is temporarily unavailable. Please try again later.');
 }catch(e){alert('Checkout could not be reached. Please try again.');}
 if(btn){btn.disabled=false;btn.textContent=plan==='monthly'?'Upgrade — $4.99/mo':'Upgrade — $39/yr';}
}
function requirePro(){
 if(!window._me){location.href='/api/auth/google/start?returnTo='+encodeURIComponent(location.pathname);return false}
 if(window._me.plan!=='pro'){location.href='/pricing/';return false}
 return true;
}
async function saveProject(){
 if(!requirePro())return;
 const cites=JSON.parse(localStorage.getItem('cites')||'[]');
 if(!cites.length){alert('Add at least one citation to your bibliography first.');return}
 const name=prompt('Project name');if(!name)return;
 const r=await fetch('/api/projects',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name,citations:cites})});
 const d=await r.json().catch(()=>({}));
 alert(r.ok?'Project saved to your account.':(d.hint||'Could not save the project.'));
}
function bibtexEntry(){
 const A=authors();const src=$('src').value;
 const type={book:'book',journal:'article',magazine:'article',newspaper:'article',website:'online',chapter:'incollection',thesis:'phdthesis',conference:'inproceedings'}[src]||'misc';
 const key=((A[0]?A[0].last:'source')+($('year').value||'')).replace(/[^A-Za-z0-9]/g,'')||'source';
 const f=[];
 if(A.length)f.push('  author = {'+A.map(a=>a.last+(a.first?', '+a.first:'')).join(' and ')+'}');
 if($('title').value.trim())f.push('  title = {'+$('title').value.trim()+'}');
 if(src==='journal'||src==='magazine'||src==='newspaper'){if($('site').value.trim())f.push('  journal = {'+$('site').value.trim()+'}');}
 else if(src==='chapter'||src==='conference'){if($('site').value.trim())f.push('  booktitle = {'+$('site').value.trim()+'}');}
 else if($('site').value.trim())f.push('  howpublished = {'+$('site').value.trim()+'}');
 if($('publisher').value.trim())f.push('  publisher = {'+$('publisher').value.trim()+'}');
 if($('place').value.trim())f.push('  address = {'+$('place').value.trim()+'}');
 if($('year').value.trim())f.push('  year = {'+$('year').value.trim()+'}');
 if($('volume').value.trim())f.push('  volume = {'+$('volume').value.trim()+'}');
 if($('issue').value.trim())f.push('  number = {'+$('issue').value.trim()+'}');
 if($('pages').value.trim())f.push('  pages = {'+$('pages').value.trim().replace(/-/g,'--')+'}');
 if($('doi').value.trim())f.push('  doi = {'+$('doi').value.trim()+'}');
 if($('url').value.trim())f.push('  url = {'+$('url').value.trim()+'}');
 return '@'+type+'{'+key+',\n'+f.join(',\n')+'\n}';
}
function exportBibtex(){
 if(!requirePro())return;
 if(!$('title').value.trim()){alert('Fill in or auto-fill a source first.');return}
 const b=new Blob([bibtexEntry()+'\n'],{type:'text/plain'});const a=document.createElement('a');
 a.href=URL.createObjectURL(b);a.download='citation.bib';a.click();
}
async function runBatch(){
 if(!requirePro())return;
 const lines=$('batchInput').value.split('\n').map(x=>x.trim()).filter(Boolean);
 const cap=window._me.batch_limit||0;
 if(!lines.length){alert('Paste one DOI, ISBN or URL per line first.');return}
 if(lines.length>cap){alert('Your plan batches up to '+cap+' sources at a time.');return}
 const btn=$('batchBtn');btn.disabled=true;
 let added=0;
 for(const line of lines){
  $('autofill').value=line;
  await autofill();
  if($('title').value.trim()){addToList();added++;}
 }
 btn.disabled=false;
 setStatus('Batch done: '+added+' of '+lines.length+' sources added to your bibliography. Check every entry before submitting.');
}
async function loadAccount(){
 const panel=$('accountPanel');if(!panel)return;
 if(!window._me){panel.innerHTML='<p>You are not signed in.</p><p><a class="btn" style="display:inline-block;text-decoration:none" href="/api/auth/google/start?returnTo=/account/">Sign in with Google</a></p>';return}
 const me=window._me;
 const plan=me.plan==='pro'?('Pro '+(me.tier==='yearly'?'Yearly — $39/yr':'Monthly — $4.99/mo')):'Free — $0';
 const expiry=me.pro_until_iso?new Date(me.pro_until_iso).toLocaleDateString(undefined,{year:'numeric',month:'long',day:'numeric'}):null;
 const limit=me.project_limit===null?'unlimited':me.project_limit;
 panel.innerHTML='<p>'+(me.picture?'<img class="avatar" src="'+esc(me.picture)+'" alt="">':'')+'<strong>'+esc(me.name||'')+'</strong> '+esc(me.email)+'</p>'
  +'<p>Plan: <strong>'+plan+'</strong>'+(expiry?' · renews / expires '+expiry:'')+'</p>'
  +'<p>Cloud projects: '+me.projects_used+' / '+limit+' · Batch limit: '+(me.batch_limit||0)+' sources · BibTeX export: '+(me.bibtex_export?'included':'Pro')+'</p>'
  +(me.plan==='pro'?'<p><a href="/pricing/">Manage plan</a></p>':'<p><a href="/pricing/">Upgrade to Pro</a> for cloud projects, batch auto-fill and BibTeX export.</p>')
  +'<p><a href="/api/auth/logout">Sign out</a></p><h2>Your cloud projects</h2><div id="projectList">Loading…</div>';
 try{
  const d=await (await fetch('/api/projects')).json();
  const list=$('projectList');
  if(!d.projects||!d.projects.length){list.innerHTML='<p>No cloud projects yet. Generate citations, add them to your bibliography, then “Save as project”.</p>';return}
  list.innerHTML=d.projects.map(p=>'<div class="proj"><strong>'+esc(p.name)+'</strong> <span class="hint">'+p.citations.length+' citations · updated '+esc(String(p.updated_at||'').slice(0,10))+'</span><ol>'+p.citations.map(c=>'<li>'+esc(c)+'</li>').join('')+'</ol><button class="btn2" onclick="loadProject(\''+p.id+'\')">Load into bibliography</button><button class="btn2" onclick="deleteProject(\''+p.id+'\')">Delete</button></div>').join('');
  window._projects=d.projects;
 }catch(e){$('projectList').textContent='Could not load projects.';}
}
function loadProject(id){
 const p=(window._projects||[]).find(x=>x.id===id);if(!p)return;
 localStorage.setItem('cites',JSON.stringify(p.citations));location.href='/bibliography-generator/';
}
async function deleteProject(id){
 if(!confirm('Delete this project?'))return;
 await fetch('/api/projects?id='+encodeURIComponent(id),{method:'DELETE'});location.reload();
}

async function shareCitation(){gen();const t=(window._bib||'').trim();if(!t||t.startsWith('Fill in')){$('msg').textContent='Fill in a source first, then share.';return}const data={title:document.title,text:t,url:location.href};if(navigator.share){try{await navigator.share(data)}catch(e){}}else if(navigator.clipboard){await navigator.clipboard.writeText(t+'\n'+location.href);$('msg').textContent='Citation + link copied — paste it anywhere to share.';}}
async function submitLead(ev){ev.preventDefault();const f=ev.target,st=f.querySelector('.status');st.textContent='Saving…';try{const r=await fetch('/api/lead',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:f.email.value,source:location.pathname})});const d=await r.json();st.textContent=r.ok?'Saved — thank you. Unsubscribe anytime via hello@chicagocitation.online.':(d.error||'Could not save, please retry.');if(r.ok)f.reset();}catch(e){st.textContent='Network error, please retry.'}return false;}
async function submitContact(ev){ev.preventDefault();const f=ev.target,st=$('contactStatus');st.textContent='Sending…';try{const r=await fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:f.name.value,email:f.email.value,message:f.message.value,website:f.website.value})});const d=await r.json();st.textContent=r.ok?('Message saved (ref '+d.id+'). We reply from hello@chicagocitation.online.'):(d.error||'Could not send, please retry or email hello@chicagocitation.online.');if(r.ok)f.reset();}catch(e){st.textContent='Network error — please email hello@chicagocitation.online.'}return false;}
document.addEventListener('input',gen);document.addEventListener('DOMContentLoaded',()=>{if($('title'))setStyle(style);if($('list'))renderList();initAccount();});
"""
def tool(default):
    tabs=''.join(f'<button data-s="{s}" onclick="setStyle(\'{s}\')">{n}</button>' for s,n in [('chicago','Chicago'),('mla','MLA'),('apa','APA'),('ieee','IEEE'),('ama','AMA'),('acs','ACS'),('asa','ASA'),('cse','CSE'),('turabian','Turabian'),('bluebook','Bluebook'),('vancouver','Vancouver'),('harvard','Harvard')])
    chi_hidden='' if default=='chicago' else ' hidden'
    intext_hidden=' hidden' if default=='chicago' else ''
    return f"""<div class="card" id="tool"><div class="tabs">{tabs}</div>
<label>Auto-fill from DOI, ISBN or URL</label>
<div style="display:flex;gap:8px"><input id="autofill" placeholder="10.1000/xyz123 · 978-0-226-10389-4 · https://example.com/article" onkeydown="if(event.key==='Enter'){{event.preventDefault();autofill();}}">
<button class="btn2" style="margin:0;white-space:nowrap" onclick="autofill()">Auto-fill</button></div>
<div class="hint">A DOI is sent to Crossref and an ISBN to Open Library to fetch metadata. A URL is only parsed in your browser (URL + domain as site name) — page title, author and date still need manual entry.</div>
<div id="autofillStatus" class="status" aria-live="polite"></div>
<div id="chicagoControls"{chi_hidden}>
<div class="grid"><div><label>Chicago system</label><select id="chiSystem"><option value="notes">Notes &amp; Bibliography (footnotes)</option><option value="author-date">Author-Date (in-text)</option></select></div>
<div><label>Chicago edition</label><select id="chiEdition"><option value="18">18th edition (2024)</option><option value="17">17th edition (2017)</option></select></div></div>
<div class="hint">Notes &amp; Bibliography gives you the full note, shortened note and bibliography entry together. The 17th/18th switch applies the book place-of-publication rule (17th includes it, 18th omits it) and each edition's et al. author thresholds.</div>
</div>
<label>Source type</label><select id="src"><option value="website">Website</option><option value="book">Book</option><option value="journal">Journal article</option><option value="chapter">Book chapter</option><option value="newspaper">Newspaper article</option><option value="magazine">Magazine article</option><option value="thesis">Thesis / dissertation</option><option value="conference">Conference paper</option></select>
<label>Author(s) — Last, First; separate multiple with ;</label><input id="authors" placeholder="Smith, Jane; Doe, John">
<label>Title of page / article / book</label><input id="title" placeholder="How to Cite a Website">
<label>Short title for shortened notes (optional — auto-derived if blank)</label><input id="shortTitle" placeholder="How to Cite">
<div class="grid"><div><label>Website / journal name</label><input id="site" placeholder="Example Journal"></div>
<div><label>Publisher (books)</label><input id="publisher" placeholder="University Press"></div>
<div><label>Place of publication (Chicago 17th books)</label><input id="place" placeholder="Chicago, IL"></div>
<div><label>Year</label><input id="year" placeholder="2026"></div>
<div><label>Date (e.g. December 15)</label><input id="date" placeholder="December 15"></div>
<div><label>Volume</label><input id="volume" placeholder="12"></div>
<div><label>Issue</label><input id="issue" placeholder="3"></div>
<div><label>Page range (journal)</label><input id="pages" placeholder="45-67"></div>
<div><label>Page cited (for notes / in-text)</label><input id="citedPage" placeholder="23"></div>
<div><label>DOI (optional)</label><input id="doi" placeholder="10.1000/xyz123"></div></div>
<label>URL</label><input id="url" placeholder="https://example.com/article">
<button class="btn" onclick="copyBib()">Copy bibliography entry</button><button class="btn2" onclick="addToList()">Add to bibliography</button><button class="btn2" onclick="shareCitation()">Share citation</button><span id="msg"></span>
<div class="out proof"><div class="lbl">Proof — check before you submit</div><div id="missing" class="missing"></div>
<div id="fullWrap"{chi_hidden}><button class="copybtn" onclick="copyOut('full')">Copy</button><div class="lbl">Full note — first citation</div><div id="fullnote"></div></div>
<div id="shortWrap"{chi_hidden} style="margin-top:12px"><button class="copybtn" onclick="copyOut('short')">Copy</button><div class="lbl">Shortened note — later citations</div><div id="shortnote"></div></div>
<div style="margin-top:12px"><button class="copybtn" onclick="copyOut('bib')">Copy</button><div class="lbl" id="bibLabel">Bibliography entry</div><div id="bib"></div></div>
<div id="basis" class="basis"></div><div id="intextWrap"{intext_hidden} style="margin-top:12px"><button class="copybtn" onclick="copyOut('intext')">Copy</button><div class="lbl">In-text citation</div><div id="intext"></div></div>
</div></div>
<div class="card"><h2 style="margin-top:0">Your bibliography</h2><ol id="list"></ol>
<button class="btn2" onclick="exportTxt()">Export .txt</button><button class="btn2" onclick="clearList()">Clear list</button>
<p>Saved in your browser on this device. No sign-up needed — generation is free and unlimited.</p>
<h3>Pro tools</h3>
<p>Save this bibliography as a cloud project, batch auto-fill sources, and export BibTeX. <a href="/pricing/">See Pro plans</a>.</p>
<button class="btn2" onclick="saveProject()">Save as project (Pro)</button><button class="btn2" onclick="exportBibtex()">Export BibTeX (Pro)</button>
<label>Batch auto-fill — one DOI, ISBN or URL per line (Pro)</label>
<textarea id="batchInput" rows="4" placeholder="10.1038/nature12373&#10;9780140449136"></textarea>
<button class="btn2" id="batchBtn" onclick="runBatch()">Batch add to bibliography (Pro)</button></div>
<script>window.DEFAULT_STYLE='{default}';</script>"""
PAGES=[
 ('','Chicago Citation Generator — Free Notes, Bibliography & Author-Date','Free Chicago citation generator: paste a DOI, ISBN or URL and get a checkable Chicago citation — full note, shortened note and bibliography, or Author-Date reference, in the 17th or 18th edition. MLA, APA and Harvard built in.','chicago',
  '<h2>Chicago citation generator — paste a source, check every rule</h2><p>This Chicago citation generator is built for the main Chicago keyword task: turn one source into a citation you can submit with confidence. Enter a book, journal article, website, chapter, newspaper, magazine, thesis or conference paper — or auto-fill it from a DOI (Crossref) or ISBN (Open Library) — and the Chicago citation generator returns every form Chicago asks for.</p><h2>What this Chicago citation generator gives you</h2><ul><li><strong>Notes &amp; Bibliography:</strong> full note, shortened note and bibliography entry from one form, each with its own copy button.</li><li><strong>Author-Date:</strong> in-text citation plus reference list entry.</li><li><strong>17th and 18th editions:</strong> switch editions and the place-of-publication and et al. rules follow.</li><li><strong>Checkable output:</strong> every entry shows its Chicago rule basis and flags missing fields instead of guessing.</li></ul><p>MLA, APA and Harvard are built in as secondary styles, but Chicago is the specialty — that is why this site is ChicagoCitation.</p><h2>Paste a source. Check every rule.</h2><p>Every entry shows its rule basis and flags missing details instead of guessing — a citation you can verify, not just copy.</p><h2>Chicago first, four styles in one tool</h2><p>Chicago is our specialty: both systems (Notes &amp; Bibliography and Author-Date), the full note + shortened note + bibliography trio from one form, 17th/18th edition switching, and DOI/ISBN auto-fill. MLA, APA and Harvard are built in too — switch styles above and your source details carry over.</p>'),
 ('chicago-citation-generator/','Chicago Citation Generator — Notes, Bibliography & Author-Date','Free Chicago citation generator for both systems: Notes & Bibliography (full note, shortened note, bibliography) and Author-Date, in the 17th or 18th edition, with DOI/ISBN auto-fill.','chicago',
  '<h2>Two Chicago systems, one generator</h2><p>Chicago has two parallel systems and departments rarely accept the wrong one. <strong>Notes &amp; Bibliography</strong> (history, literature, arts) uses footnotes or endnotes plus a bibliography; <strong>Author-Date</strong> (sciences, social sciences) uses (Author Year, page) in the text plus a reference list. Pick your system above — in Notes mode you get all three forms of the same source at once: the full note for the first citation, the shortened note for later ones, and the bibliography entry, each with its own copy button. The shortened title is derived automatically and can be overridden in the short-title field.</p><h2>17th or 18th edition?</h2><p>The 18th edition (2024) dropped the place of publication for books and tightened the et al. author thresholds; the 17th (2017) still includes the place. Switch editions above and the output follows — book entries show the difference immediately.</p><h2>Example (book, Notes &amp; Bibliography, 18th)</h2><p>Full note: Jane Smith, <i>The Craft of Citation</i> (University Press, 2026), 23.<br>Shortened note: Smith, <i>Craft of Citation</i>, 23.<br>Bibliography: Smith, Jane. <i>The Craft of Citation</i>. University Press, 2026.</p><p>Paste a DOI or ISBN into auto-fill to pull author, title and publication details from Crossref or Open Library instead of typing them; always check the filled fields against your source. Writing footnotes specifically? The <a href="/chicago-footnote-generator/">Chicago footnote generator</a> focuses on full and shortened footnote format. For the style rules themselves \u2014 which system to pick and what changed in the 18th edition \u2014 see the <a href="/chicago-style-citation-generator/">Chicago style citation generator</a> guide.</p>'),
 ('mla-citation-generator/','MLA Citation Generator — Works Cited in Seconds','Free MLA 9 citation generator. Create Works Cited entries and in-text citations for websites, books and journal articles — no sign-up, copy and paste.','mla',
  '<h2>MLA 9 Works Cited</h2><p>MLA entries start with the author, put the source title in quotation marks (or italics for books), then the container — website or journal — followed by publication details and URL without https://.</p>'),
 ('apa-citation-generator/','APA Citation Generator — APA 7 References','Free APA 7 citation generator. Format reference list entries and in-text citations for websites, books and journal articles instantly.','apa',
  '<h2>APA 7 reference list</h2><p>APA references use author initials, the year in parentheses, sentence-case article titles, and DOIs or URLs at the end. In-text citations follow the (Author, Year) pattern. Need the edition-specific rules \u2014 DOI format, et al. thresholds, what changed from APA 6? Use the <a href="/apa-7th-edition-citation-generator/">APA 7th edition citation generator</a>.</p>'),
 ('harvard-referencing-generator/','Harvard Referencing Generator','Free Harvard referencing generator for websites, books and journal articles, with author-date in-text citations.','harvard',
  '<h2>Harvard author-date</h2><p>Harvard references combine author initials, year in parentheses, and "Available at" URLs for online sources.</p>'),
 ('bibliography-generator/','Bibliography Generator — Build a Full Reference List','Free bibliography generator: add citations in Chicago, MLA, APA or Harvard, build your reference list in the browser and export it as a text file.','chicago',
  '<h2>Build the whole list</h2><p>Generate each entry — in Chicago Notes mode the bibliography entry is added, in Author-Date the reference list entry — click "Add to bibliography", and export the finished list. Your list is saved in your browser between visits. Citing in footnotes as well? Generate the matching full and shortened notes with the <a href="/chicago-footnote-generator/">Chicago footnote generator</a>.</p>'),
 ('works-cited-generator/','Works Cited Generator — MLA Bibliography Builder','Free Works Cited generator for MLA papers. Add sources, build your Works Cited page and export it.','mla',
  '<h2>Your Works Cited page</h2><p>MLA Works Cited entries are alphabetized by author surname. Add each source above and export the list for your paper.</p>'),
 ('website-citation-generator/','Website Citation Generator — Cite Any Web Page','Free website citation generator. Enter the author, page title, site name and URL to get Chicago, MLA, APA or Harvard citations for any web page.','chicago',
  '<h2>Citing websites</h2><p>For web pages, include the author if shown, the page title, the site name, the publication date and the full URL. No author? Start with the page title. Pasting a URL into auto-fill fills the URL and guesses the site name from the domain; the page title, author and date are yours to add, since browsers cannot read other sites\' pages.</p>'),
 ('ieee-citation-generator/','IEEE Citation Generator — Numbered References','Free IEEE citation generator. Format numbered IEEE references for journal articles, conference papers, books and websites with DOIs — copy and paste, no sign-up.','ieee',
  '<h2>IEEE references are numbered, in order of first mention</h2><p>IEEE style (used across engineering, computer science and electronics) does not alphabetize: references are numbered [1], [2], [3] in the order they are first cited in your text, and the in-text citation is just that bracketed number. Author names are initials first — J. Smith — article titles go in quotation marks with sentence case, and journal names are italic and usually abbreviated. Volume, issue, page range and DOI all belong in a journal reference.</p><h2>Example (journal article)</h2><p>[1] J. Smith and J. Doe, "Deep learning for citation formatting," <i>IEEE Transactions on Examples</i>, vol. 12, no. 3, pp. 45-67, 2026, doi: 10.1000/xyz123.</p><p>Conference papers follow the same pattern with the proceedings name in place of the journal. For websites, IEEE adds [Online]. Available: before the URL. Paste a DOI into auto-fill above to pull the metadata from Crossref, then check the fields before copying. Writing for a humanities course instead? See the <a href="/chicago-citation-generator/">Chicago</a> and <a href="/mla-citation-generator/">MLA</a> generators; medical papers usually need <a href="/ama-citation-generator/">AMA</a>.</p>'),
 ('ama-citation-generator/','AMA Citation Generator — AMA 11 References','Free AMA citation generator for medical and health-science papers: AMA 11th edition reference list entries with superscript in-text numbers, DOIs and journal abbreviations.','ama',
  '<h2>AMA 11: superscript numbers, abbreviated journals</h2><p>The AMA Manual of Style (11th edition) is the standard for medicine and health sciences. In-text citations are superscript Arabic numerals in order of first mention, and the reference list is numbered to match — never alphabetized. Authors are surname plus initials with no periods (Smith J), article titles use sentence case, and journal names are abbreviated per the NLM catalog. The year, volume, issue and pages run together: 2026;12(3):45-67, followed by the DOI.</p><h2>Example (journal article)</h2><p>Smith J, Doe J. Deep learning for citation formatting. <i>JAMA</i>. 2026;12(3):45-67. doi:10.1000/xyz123</p><p>Books take the publisher and year separated by a semicolon; websites need the published date and URL. Auto-fill from a DOI above to fetch the metadata, then verify the journal abbreviation against the NLM catalog. Biology and life-science courses often use <a href="/cse-citation-generator/">CSE</a> instead, and psychology uses <a href="/apa-citation-generator/">APA</a>.</p>'),
 ('acs-citation-generator/','ACS Citation Generator — Chemistry References','Free ACS citation generator. Format American Chemical Society references for journal articles, books and websites with bold year, italic volume and DOI.','acs',
  '<h2>ACS style: bold year, italic volume</h2><p>The ACS Style Guide governs chemistry writing. References list authors as surname, initials separated by semicolons (Smith, J.; Doe, J.), the article title in sentence case, the abbreviated journal name in italics, then the year in bold, the volume in italics, the issue in parentheses and the page range. ACS allows three in-text systems — superscript numbers, italic numbers in parentheses, or author-date — so check which your journal or instructor requires; this generator shows the author-date form and the full reference.</p><h2>Example (journal article)</h2><p>Smith, J.; Doe, J. Deep Learning for Citation Formatting. <i>J. Am. Chem. Soc.</i> <b>2026</b>, <i>12</i> (3), 45-67. DOI: 10.1000/xyz123.</p><p>For books, ACS puts the publisher and place before the year; for websites it asks for the URL and the date you accessed it. Paste a DOI into auto-fill to fetch metadata from Crossref. Related science styles: <a href="/cse-citation-generator/">CSE</a> for biology and <a href="/ieee-citation-generator/">IEEE</a> for engineering.</p>'),
 ('asa-citation-generator/','ASA Citation Generator — Sociology References','Free ASA citation generator. Format American Sociological Association references and author-date in-text citations for journals, books and websites.','asa',
  '<h2>ASA: author-date, year right after the author</h2><p>ASA style (American Sociological Association) is an author-date system close to Chicago Author-Date, with its own details: the year follows the author immediately, article titles are in quotation marks with headline case, journal volume and issue run together as 12(3), and page ranges follow a colon with no space. In-text citations are (Smith 2026) or (Smith 2026:23) with a page. The reference list is alphabetical by author surname.</p><h2>Example (journal article)</h2><p>Smith, Jane, and John Doe. 2026. "Deep Learning for Citation Formatting." <i>American Journal of Sociology</i> 12(3):45-67. doi: 10.1000/xyz123.</p><p>Books include place and publisher; websites add a Retrieved date with the URL in parentheses. If your department actually follows Chicago, compare with the <a href="/chicago-citation-generator/">Chicago generator</a> — the two are easy to confuse. Psychology and education courses usually want <a href="/apa-citation-generator/">APA</a>.</p>'),
 ('cse-citation-generator/','CSE Citation Generator — Scientific Style References','Free CSE citation generator. Format Council of Science Editors references in the name-year system for journal articles, books and websites.','cse',
  '<h2>CSE Scientific Style: three systems, name-year shown here</h2><p>The CSE manual (Scientific Style and Format) is standard in biology and the life sciences and offers three citation systems: citation-sequence (numbered in order of mention), citation-name (numbered alphabetically) and name-year (author-date). This generator formats the name-year system: authors as surname plus initials, year after the authors, sentence-case article title, abbreviated journal name, then volume(issue):pages and DOI. If your course uses a numbered system, the same reference entries are simply reordered and numbered.</p><h2>Example (journal article, name-year)</h2><p>Smith J, Doe J. 2026. Deep learning for citation formatting. <i>J Exp Biol</i>. 12(3):45-67. doi:10.1000/xyz123</p><p>Websites in CSE carry an accessed date in brackets before the URL. Paste a DOI into auto-fill above to fetch the metadata, and confirm the journal abbreviation. Chemistry uses <a href="/acs-citation-generator/">ACS</a> and medicine uses <a href="/ama-citation-generator/">AMA</a> — both look similar but differ in punctuation.</p>'),
 ('turabian-citation-generator/','Turabian Citation Generator — Notes & Bibliography','Free Turabian citation generator for student papers: bibliography entries and footnote forms in Turabian (Chicago-based) style for books, journals and websites.','turabian',
  '<h2>Turabian is Chicago, adapted for student papers</h2><p>Kate Turabian\'s manual adapts The Chicago Manual of Style for theses, dissertations and student papers, so Turabian bibliography entries look like Chicago Notes &amp; Bibliography entries: author inverted, book titles italic, article titles in quotation marks, journal volume and issue, year in parentheses, page range. The difference is in the details your instructor checks — title-page format, footnote numbering and bibliography spacing — not in the entry itself. This generator gives you the bibliography entry plus the footnote form for the same source.</p><h2>Example (book)</h2><p>Bibliography: Smith, Jane. <i>The Craft of Citation</i>. University Press, 2026.<br>Footnote: Jane Smith, <i>The Craft of Citation</i> (University Press, 2026), 23.</p><p>If your department cites the Chicago Manual directly rather than Turabian, use the <a href="/chicago-citation-generator/">Chicago generator</a> with its 17th/18th edition switch and shortened-note output. See also <a href="/chicago-citation-examples/">Chicago citation examples</a> for side-by-side forms.</p>'),
 ('bluebook-citation-generator/','Bluebook Citation Generator — Legal Citations','Free Bluebook citation generator. Format law review and legal citations for journal articles, books and websites in Bluebook (21st edition) style.','bluebook',
  '<h2>Bluebook: the legal citation standard</h2><p>The Bluebook (21st edition) governs legal writing in US law reviews and courts. Law review articles cite as author, italic title, volume, abbreviated journal name, first page, and year in parentheses: Jane Smith, <i>Deep Learning for Citation Formatting</i>, 12 Harv. L. Rev. 45 (2026). Books add the pinpoint page before the year; websites add the site name, date and URL. Later citations use the short form with <i>supra</i> note or <i>id.</i> — this generator shows the supra form as the in-text output.</p><h2>Example (law review article)</h2><p>Jane Smith, <i>Deep Learning for Citation Formatting</i>, 12 Harv. L. Rev. 45 (2026).</p><p>Journal names must be abbreviated per Bluebook Table T13, and case names, statutes and court documents follow their own rules — always check the current Bluebook and your journal\'s local rules before submitting. For non-legal academic work, see <a href="/chicago-citation-generator/">Chicago</a> or <a href="/apa-citation-generator/">APA</a>.</p>'),

 ('chicago-style-citation-generator/','Chicago Style Citation Generator — Notes, Bibliography & Author-Date','Free Chicago style citation generator for The Chicago Manual of Style (18th/17th edition): Notes & Bibliography full/shortened notes plus bibliography, or Author-Date references, with DOI/ISBN auto-fill.','chicago',
  '<h2>What "Chicago style" means — and which system you need</h2>\n<p>Chicago style is the citation system of <i>The Chicago Manual of Style</i>, now in its 18th edition (2024). Unlike MLA or APA, Chicago style is not one format but two parallel systems, and using the wrong one is the most common Chicago mistake. <strong>Notes &amp; Bibliography</strong> — footnotes or endnotes plus a bibliography — is standard in history, literature and the arts. <strong>Author-Date</strong> — (Author Year, page) in the text plus a reference list — is standard in the sciences and social sciences. This Chicago style citation generator produces both from the same form: pick your system above and you get the full note, shortened note and bibliography entry, or the in-text citation and reference list entry, each with its own copy button.</p>\n<h2>Chicago style rules that decide your grade</h2>\n<ul>\n<li><strong>First citation full, later citations shortened.</strong> In Notes &amp; Bibliography, the first note for a source gives complete publication details and the exact page cited; every later note shrinks to surname, short title, page. The bibliography entry is a third form again — first author inverted, periods instead of commas.</li>\n<li><strong>Book and journal titles are italic; article and chapter titles are quoted.</strong> Headline-style capitalization throughout.</li>\n<li><strong>18th edition dropped the place of publication</strong> for books — (University Press, 2026), not (Chicago: University Press, 2026) — and tightened when you may use et al. in notes. If your course still requires the 17th edition, switch editions above and the output follows.</li>\n<li><strong>DOIs beat URLs</strong> for journal articles, written as https://doi.org/… in bibliography and reference list entries.</li>\n<li><strong>Author-Date moves the year</strong> to right after the author in the reference list, and page numbers in text follow a comma: (Smith 2026, 23).</li>\n</ul>\n<h2>Chicago style examples</h2>\n<div class="card"><p><strong>Book, Notes &amp; Bibliography (18th):</strong><br>Full note: Jane Smith, <i>The Craft of Citation</i> (University Press, 2026), 23.<br>Shortened note: Smith, <i>Craft of Citation</i>, 23.<br>Bibliography: Smith, Jane. <i>The Craft of Citation</i>. University Press, 2026.</p>\n<p><strong>Journal article, Author-Date:</strong><br>In-text: (Smith 2026, 51)<br>Reference list: Smith, Jane. 2026. "Citation Practices in the Humanities." <i>Journal of Scholarly Writing</i> 12 (3): 45-67. https://doi.org/10.1000/xyz123.</p></div>\n<h2>Chicago style vs Turabian vs MLA</h2>\n<p>Turabian is Chicago adapted for student papers — entries look nearly identical, the differences are paper formatting. MLA is a different system entirely (author-page, Works Cited, containers). If your syllabus says "Chicago style" without naming a system, humanities courses almost always mean Notes &amp; Bibliography; check for the words "footnotes" (Notes) or "in-text" (Author-Date) in the assignment. Compare formats in our <a href="/guides/chicago-vs-mla/">Chicago vs MLA guide</a>, generate footnotes specifically with the <a href="/chicago-footnote-generator/">Chicago footnote generator</a>, or see more worked forms in <a href="/chicago-citation-examples/">Chicago citation examples</a>. The general <a href="/chicago-citation-generator/">Chicago citation generator</a> covers the same tool with DOI/ISBN auto-fill.</p>\n<h2>FAQ</h2>\n<h3>Is Chicago style the same as Turabian?</h3><p>Almost — Turabian adapts Chicago for student papers, so citation entries match in nearly all cases. Use the <a href="/turabian-citation-generator/">Turabian generator</a> if your school names Turabian.</p>\n<h3>Which Chicago edition should I use?</h3><p>The 18th (2024) unless your instructor specifies the 17th. The visible difference is the book place of publication and et al. thresholds; this generator switches both.</p>'),
 ('apa-7th-edition-citation-generator/','APA 7th Edition Citation Generator — APA 7 References & In-Text','Free APA 7th edition citation generator: APA 7 reference list entries and parenthetical/narrative in-text citations for journals, books and websites, with DOI/ISBN auto-fill.','apa',
  '<h2>APA 7th edition, formatted for you</h2>\n<p>The APA 7th edition (2019) is the current APA style — if your course says "APA format" today, it means APA 7. This generator applies the 7th-edition rules directly: author surnames with initials, year in parentheses, <strong>sentence-case</strong> article and book titles, italic journal name and volume with the issue in parentheses, page range with an en dash, and the DOI as a live https://doi.org/ link. Paste a DOI or ISBN into auto-fill to pull metadata from Crossref or Open Library, then check the fields — auto-fill is only as good as the publisher\'s metadata.</p>\n<h2>APA 7 reference examples</h2>\n<div class="card"><p><strong>Journal article:</strong> Smith, J., &amp; Doe, J. (2026). Deep learning for citation formatting. <i>Journal of Examples</i>, <i>12</i>(3), 45–67. https://doi.org/10.1000/xyz123</p>\n<p><strong>Book:</strong> Smith, J. (2026). <i>The craft of citation</i>. University Press.</p>\n<p><strong>Website:</strong> Smith, J. (2026, December 15). How to cite a website. ChicagoCitation. https://chicagocitation.online/guides/how-to-cite-a-website/</p>\n<p><strong>In-text:</strong> parenthetical (Smith &amp; Doe, 2026) or narrative Smith and Doe (2026); three or more authors shorten to (Smith et al., 2026) from the first citation.</p></div>\n<h2>What changed in APA 7 (vs APA 6)</h2>\n<ul>\n<li><strong>DOIs are URLs now:</strong> https://doi.org/10.xxxx, never "doi:10.xxxx", and no period after the DOI or URL.</li>\n<li><strong>et al. from the first citation</strong> for three or more authors in text (APA 6 listed up to five the first time).</li>\n<li><strong>Up to 20 authors</strong> in the reference list before using an ellipsis (APA 6 stopped at seven).</li>\n<li><strong>No publisher location</strong> for books — publisher name only.</li>\n<li><strong>"Retrieved from" is gone</strong> for ordinary URLs; retrieval dates only for pages that change over time.</li>\n<li><strong>Running head</strong> is no longer required on student papers.</li>\n</ul>\n<h2>APA 7 details this generator handles</h2>\n<p>Sentence case means only the first word, proper nouns and the word after a colon are capitalized in article and book titles — journal names stay in title case and italics, with the volume italic but the issue not. Author lists use an ampersand before the last author in references and parenthetical citations, but "and" in narrative citations. No date? APA 7 uses (n.d.). Missing author? The title moves to the author position. For the general tool with all styles side by side, see the <a href="/apa-citation-generator/">APA citation generator</a>; comparing systems, see <a href="/guides/in-text-citations/">in-text citations explained</a> and the <a href="/chicago-style-citation-generator/">Chicago style generator</a>.</p>\n<h2>FAQ</h2>\n<h3>Is APA 7 the latest edition?</h3><p>Yes — the 7th edition (2019) is current. Papers formatted to APA 6 will differ in DOI format, et al. use and publisher location.</p>\n<h3>How many authors before et al. in APA 7?</h3><p>In text, three or more authors become first author + et al. from the first citation. In the reference list, list up to 20 authors in full.</p>'),

 ('vancouver-citation-generator/','Vancouver Citation Generator — Numbered Medical References','Free Vancouver citation generator. Format numbered Vancouver references for journal articles, books and websites with DOIs — copy and paste, no sign-up.','vancouver',
  '<h2>Vancouver: numbered references for medicine and health sciences</h2><p>Vancouver style (the ICMJE / NLM numbered system) is standard in medicine, nursing and health-science journals. References are numbered in the order they are first cited — never alphabetized — and the in-text citation is that number in parentheses or superscript. Authors are surname plus initials with no periods (Smith J), article titles use sentence case, and journal names are abbreviated per the NLM catalog. Year, volume, issue and pages run together: 2026;12(3):45-67, followed by the DOI where available.</p><h2>Example (journal article)</h2><p>1. Smith J, Doe J. Deep learning for citation formatting. J Med Educ. 2026;12(3):45-67. doi:10.1000/xyz123</p><p>Books give place, publisher and year; websites are marked [Internet] with a cited date and Available from: URL. List up to six authors in full, then et al. Paste a DOI into auto-fill above to pull metadata from Crossref, then check the journal abbreviation before copying. AMA is the close cousin used by JAMA-network journals — compare with the <a href="/ama-citation-generator/">AMA citation generator</a>; biology courses may want <a href="/cse-citation-generator/">CSE</a> instead.</p>'),
]
GUIDES=[
 ('guides/chicago-vs-mla/','Chicago vs MLA: Which Citation Style Do You Need?','Chicago is common in history and publishing; MLA in literature and humanities courses. Compare bibliography formats side by side with examples.'),
 ('guides/how-to-cite-a-website/','How to Cite a Website in Chicago, MLA and APA','Step-by-step: what to include when citing a website in Chicago, MLA 9 and APA 7, with formatted examples for each style.'),
 ('guides/in-text-citations/','In-Text Citations Explained: Chicago, MLA, APA, Harvard','Author-date vs author-page: how in-text citations differ across Chicago, MLA, APA and Harvard, with examples.'),
]
TRUST='<div class="trust"><span><b>Free &amp; unlimited</b> generation</span><span>No sign-up needed</span><span>Secure checkout by Waffo</span><a href="/refund/">14-day refunds</a><a href="/privacy/">Privacy</a><a href="/pricing/">Pro $4.99/mo · $39/yr</a></div>'
def page(path,title,desc,body,default=None,faq=False):
    canon=BASE+'/'+path
    graph=[{"@type":"Organization","name":"ChicagoCitation","url":BASE+"/","email":"hello@chicagocitation.online"},
     {"@type":"WebSite","name":"ChicagoCitation","url":BASE+"/"},
     {"@type":"WebApplication","name":title,"url":canon,"description":desc,"applicationCategory":"EducationApplication","operatingSystem":"Web","offers":[{"@type":"Offer","name":"Free","price":"0","priceCurrency":"USD"},{"@type":"Offer","name":"Pro Monthly","price":"4.99","priceCurrency":"USD"},{"@type":"Offer","name":"Pro Yearly","price":"39","priceCurrency":"USD"}]}]
    if faq:
        graph.append({"@type":"FAQPage","mainEntity":[
         {"@type":"Question","name":"Is this citation generator free?","acceptedAnswer":{"@type":"Answer","text":"Yes — generating, copying and TXT export are free and unlimited with no sign-up. Pro ($4.99/mo or $39/yr) adds cloud projects, batch auto-fill and BibTeX export."}},
         {"@type":"Question","name":"Which styles are supported?","acceptedAnswer":{"@type":"Answer","text":"Chicago (Notes & Bibliography and Author-Date, 17th and 18th editions), MLA 9, APA 7, IEEE, AMA, ACS, ASA, CSE, Turabian, Bluebook, Vancouver and Harvard, for websites, books and journal articles."}},
         {"@type":"Question","name":"What does DOI/ISBN auto-fill do?","acceptedAnswer":{"@type":"Answer","text":"Paste a DOI and we fetch its metadata from Crossref; paste an ISBN and we fetch it from Open Library. Pasting a URL fills the URL and site name only — add the page title, author and date manually. Always verify filled fields against your source."}}]})
    ld={"@context":"https://schema.org","@graph":graph}
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="/favicon.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="ChicagoCitation"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}/favicon.png"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}">
<meta name="robots" content="index, follow"><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,700;1,6..72,400&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps(ld)}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-QCTFMSPPRS"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-QCTFMSPPRS');</script>
<script type="text/javascript">(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zudqdlzjkv");</script>
</head><body>
<header><a class="logo" href="/">ChicagoCitation</a><nav><a href="/chicago-citation-generator/">Chicago</a><a href="/chicago-footnote-generator/">Footnotes</a><a href="/mla-citation-generator/">MLA</a><a href="/apa-citation-generator/">APA</a><a href="/chicago-style-citation-generator/">Chicago Style</a><a href="/apa-7th-edition-citation-generator/">APA 7</a><a href="/pricing/">Pricing</a><span id="accountSlot"></span></nav></header>
<main>{body}</main>
<footer><div class="cols"><div><strong>Generators</strong><a href="/chicago-citation-generator/">Chicago citation generator</a><a href="/mla-citation-generator/">MLA citation generator</a><a href="/apa-citation-generator/">APA citation generator</a><a href="/harvard-referencing-generator/">Harvard referencing</a><a href="/ieee-citation-generator/">IEEE citation generator</a><a href="/ama-citation-generator/">AMA citation generator</a><a href="/acs-citation-generator/">ACS citation generator</a><a href="/asa-citation-generator/">ASA citation generator</a><a href="/cse-citation-generator/">CSE citation generator</a><a href="/turabian-citation-generator/">Turabian citation generator</a><a href="/bluebook-citation-generator/">Bluebook citation generator</a><a href="/chicago-style-citation-generator/">Chicago style citation generator</a><a href="/apa-7th-edition-citation-generator/">APA 7th edition citation generator</a><a href="/vancouver-citation-generator/">Vancouver citation generator</a></div>
<div><strong>Build a list</strong><a href="/chicago-footnote-generator/">Chicago footnote generator</a><a href="/bibliography-generator/">Bibliography generator</a><a href="/works-cited-generator/">Works cited generator</a><a href="/website-citation-generator/">Website citation generator</a><a href="/annotated-bibliography-generator/">Annotated bibliography generator</a></div>
<div><strong>Guides</strong><a href="/guides/chicago-vs-mla/">Chicago vs MLA</a><a href="/guides/how-to-cite-a-website/">How to cite a website</a><a href="/guides/in-text-citations/">In-text citations</a><a href="/chicago-citation-examples/">Chicago citation examples</a></div>
<div><strong>Company</strong><a href="/pricing/">Pricing</a><a href="/terms/">Terms</a><a href="/privacy/">Privacy</a><a href="/refund/">Refund policy</a><a href="/contact/">Contact</a></div></div>
<div class="leadbox"><strong>Citation-format updates, by email</strong><p style="margin:6px 0 10px;color:#4b5563;font-size:14px">Occasional notes when Chicago/MLA/APA rules or this tool change. No spam; unsubscribe anytime via hello@chicagocitation.online. See <a href="/privacy/">privacy</a>.</p><form onsubmit="return submitLead(event)"><input type="email" name="email" required placeholder="you@university.edu" aria-label="Email address"><button class="btn" type="submit">Email me updates</button><span class="status" aria-live="polite"></span></form></div>
<p style="max-width:880px;margin:20px auto 0;color:#6b7280;font-size:13px">Always check citations against your institution's style guide before submitting.</p></footer>
<script src="/assets/app.js?v=20261218a"></script></body></html>"""
os.makedirs(ROOT+'/assets',exist_ok=True)
open(ROOT+'/assets/style.css','w').write(CSS); open(ROOT+'/assets/app.js','w').write(JS)
urls=[]
for path,title,desc,default,extra in PAGES:
    h1=title.split('—')[0].strip()
    body=f"<h1>{h1}</h1><p class='sub'>{desc}</p><div class='cta-row'><a class='btn' href='#tool'>Start citing — free</a><a class='btn2' href='/pricing/'>See Pro — $4.99/mo</a></div>"+TRUST+tool(default)+extra+"""<h2>FAQ</h2><h3>Is this citation generator free?</h3><p>Yes — generating, copying and TXT export are free and unlimited with no sign-up. Pro ($4.99/mo or $39/yr) adds cloud projects, batch auto-fill and BibTeX export; see <a href="/pricing/">pricing</a>.</p><h3>Which styles are supported?</h3><p>Chicago (Notes &amp; Bibliography and Author-Date, 17th and 18th editions), MLA 9, APA 7, IEEE, AMA, ACS, ASA, CSE, Turabian, Bluebook, Vancouver and Harvard, for websites, books and journal articles.</p><h3>What does DOI/ISBN auto-fill do?</h3><p>Paste a DOI and we fetch its metadata from Crossref; paste an ISBN and we fetch it from Open Library. Pasting a URL fills the URL and site name only — add the page title, author and date manually. Always verify filled fields against your source.</p>"""
    d=os.path.join(ROOT,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(page(path,title,desc,body,faq=True)); urls.append(path)
for path,title,desc in GUIDES:
    body=f"<h1>{title}</h1><p class='sub'>{desc}</p><div class='card'><p>Use the free generator to format your sources:</p><p><a href='/chicago-citation-generator/'>Chicago</a> · <a href='/mla-citation-generator/'>MLA</a> · <a href='/apa-citation-generator/'>APA</a> · <a href='/harvard-referencing-generator/'>Harvard</a></p></div>"
    d=os.path.join(ROOT,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(page(path,title,desc,body)); urls.append(path)

# --- Annotated bibliography + Chicago examples (2026-12-24) ---
_annot_tool = tool('chicago').replace(
 '<button class="btn" onclick="copyBib()">Copy bibliography entry</button>',
 """<label>Your annotation (2-5 sentences: summarize, evaluate, say how you will use this source)</label>
<textarea id="annotation" rows="4" placeholder="This source argues that... It is useful for my paper because..."></textarea>
<div class="hint">The annotation is your own writing — this tool formats the entry, it does not write the annotation for you.</div>
<button class="btn" onclick="makeAnnotated()">Generate annotated entry</button><button class="btn2" onclick="copyAnnotated()">Copy annotated entry</button><button class="btn2" onclick="addAnnotated()">Add to bibliography</button>
<div class="out" id="annotatedOut" aria-live="polite"><div class="lbl">Annotated bibliography entry</div><div id="annotatedEntry">Fill in the source and your annotation above, then generate.</div></div>
<button class="btn" onclick="copyBib()">Copy bibliography entry</button>""")
_annot_script = """<script>
function annotatedText(){var bib=(window._outs&&window._outs.bib)||'';var ann=document.getElementById('annotation').value.trim();if(!bib||bib.indexOf('Fill in')===0)return '';return bib+(ann?' '+ann:'');}
function makeAnnotated(){gen();var txt=annotatedText();var el=document.getElementById('annotatedEntry');if(!txt){el.textContent='Fill in the source first — the citation above is still empty.';return}if(!document.getElementById('annotation').value.trim()){el.textContent=txt+' [Add your annotation above — an annotated entry needs your summary/evaluation after the citation.]';return}el.textContent=txt;}
function copyAnnotated(){makeAnnotated();var txt=annotatedText();if(!txt)return;if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(function(){document.getElementById('msg').textContent='Copied!';});}else{var ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();document.getElementById('msg').textContent='Copied!';}}
function addAnnotated(){makeAnnotated();var txt=annotatedText();if(!txt)return;var l=JSON.parse(localStorage.getItem('cites')||'[]');l.push(txt);localStorage.setItem('cites',JSON.stringify(l));renderList();}
document.addEventListener('input',function(e){if(e.target&&e.target.id==='annotation')makeAnnotated();});
</script>"""
_annot_body = ("<h1>Annotated Bibliography Generator</h1>"
 "<p class='sub'>Enter a source, write your annotation, and get a formatted annotated bibliography entry in Chicago, MLA or APA — free, no sign-up.</p>"+TRUST
 + _annot_tool + _annot_script +
 """<h2>What an annotated bibliography entry looks like</h2>
<p>An annotated bibliography entry is a normal bibliography / Works Cited / reference-list citation followed by a short paragraph — the annotation — usually 100-200 words or 2-5 sentences. A strong annotation does three things: <strong>summarizes</strong> the source's argument or findings, <strong>evaluates</strong> its credibility and limits, and <strong>reflects</strong> on how you will use it in your own work. Your instructor may ask for only one of the three; check the assignment sheet.</p>
<h2>Annotation format by style</h2>
<table><tr><th>Style</th><th>Citation part</th><th>Annotation placement</th></tr>
<tr><td>Chicago (Notes &amp; Bibliography)</td><td>Bibliography entry (author inverted, title italic/quoted, publication details)</td><td>New paragraph after the entry, or same paragraph after the citation if your instructor allows; entries alphabetized by author</td></tr>
<tr><td>Chicago (Author-Date)</td><td>Reference list entry (author, year, title)</td><td>After the reference entry, indented or as a following paragraph per your guide</td></tr>
<tr><td>MLA 9</td><td>Works Cited entry</td><td>Annotation follows the entry, typically indented 0.5 inch further or starting on the next line; whole entry uses hanging indent</td></tr>
<tr><td>APA 7</td><td>Reference list entry</td><td>Annotation starts on a new line after the reference, indented 0.5 inch; double-spaced like the references</td></tr></table>
<p>Switch the style tabs in the tool above and the citation part reformats; your annotation text stays as you wrote it. Use the Chicago system/edition controls for Notes &amp; Bibliography vs Author-Date and 17th vs 18th edition.</p>
<h2>Example annotated entry (Chicago, Notes &amp; Bibliography)</h2>
<div class="card"><p>Smith, Jane. <i>The Craft of Citation</i>. University Press, 2026. Smith surveys how citation systems evolved and argues that consistent attribution is a scholarly-integrity practice, not just formatting. The historical chapters are well sourced, though the survey of non-English styles is brief. I will use chapter 2 to frame my literature review's discussion of Chicago style.</p></div>
<h2>Build the whole annotated bibliography</h2>
<p>Generate each entry above, click "Add to bibliography", and export the list as .txt. Entries are saved in your browser between visits. For plain entries without annotations use the <a href="/bibliography-generator/">bibliography generator</a>; for Chicago format examples see <a href="/chicago-citation-examples/">Chicago citation examples</a>. Pro ($4.99/mo or $39/yr) adds cloud projects, batch auto-fill and BibTeX export — see <a href="/pricing/">pricing</a>.</p>
<h2>FAQ</h2><h3>Does this tool write the annotation for me?</h3><p>No. The annotation is your summary and evaluation of the source, so you write it; this generator formats the citation and combines the two into a copy-ready entry.</p>
<h3>How long should an annotation be?</h3><p>Most assignments ask for 100-200 words per source. If no length is given, 2-5 sentences covering summary, evaluation and use is a safe default.</p>""")
_d=os.path.join(ROOT,'annotated-bibliography-generator'); os.makedirs(_d,exist_ok=True)
open(os.path.join(_d,'index.html'),'w').write(page('annotated-bibliography-generator/','Annotated Bibliography Generator — Chicago, MLA & APA','Free annotated bibliography generator: enter a source, add your annotation, and get a formatted annotated entry in Chicago, MLA or APA. Copy it or build the full list.',_annot_body))
urls.append('annotated-bibliography-generator/')

_examples_body = """<h1>Chicago Citation Examples</h1>
<p class="sub">Worked Chicago style examples for books, journal articles, websites and more — in both Notes &amp; Bibliography and Author-Date. Copy the pattern, or generate your own with the <a href="/chicago-citation-generator/">Chicago citation generator</a>.</p>
<div class="trust"><span><b>Free &amp; unlimited</b> generation</span><span>No sign-up needed</span><span>Secure checkout by Waffo</span><a href="/refund/">14-day refunds</a><a href="/privacy/">Privacy</a><a href="/pricing/">Pro $4.99/mo · $39/yr</a></div>
<h2>Chicago Notes &amp; Bibliography examples</h2>
<p>Notes &amp; Bibliography is used in history, literature and the arts. The first citation of a source is a <strong>full note</strong> (footnote or endnote), later citations are <strong>shortened notes</strong>, and every source also appears in the <strong>bibliography</strong> at the end. Examples below follow the 18th edition (2024); the 17th edition adds the place of publication for books.</p>
<h3>Book — one author</h3>
<div class="card"><p><strong>Full note:</strong> Jane Smith, <i>The Craft of Citation</i> (University Press, 2026), 23.<br>
<strong>Shortened note:</strong> Smith, <i>Craft of Citation</i>, 23.<br>
<strong>Bibliography:</strong> Smith, Jane. <i>The Craft of Citation</i>. University Press, 2026.</p></div>
<h3>Book — two authors</h3>
<div class="card"><p><strong>Full note:</strong> Jane Smith and John Doe, <i>Writing with Sources</i> (University Press, 2025), 41-42.<br>
<strong>Shortened note:</strong> Smith and Doe, <i>Writing with Sources</i>, 45.<br>
<strong>Bibliography:</strong> Smith, Jane, and John Doe. <i>Writing with Sources</i>. University Press, 2025.</p></div>
<h3>Journal article</h3>
<div class="card"><p><strong>Full note:</strong> Jane Smith, "Citation Practices in the Humanities," <i>Journal of Scholarly Writing</i> 12, no. 3 (2026): 51.<br>
<strong>Shortened note:</strong> Smith, "Citation Practices," 53.<br>
<strong>Bibliography:</strong> Smith, Jane. "Citation Practices in the Humanities." <i>Journal of Scholarly Writing</i> 12, no. 3 (2026): 45-67. https://doi.org/10.1000/xyz123.</p></div>
<h3>Website / web page</h3>
<div class="card"><p><strong>Full note:</strong> Jane Smith, "How to Cite a Website," ChicagoCitation, December 15, 2026, https://chicagocitation.online/guides/how-to-cite-a-website/.<br>
<strong>Shortened note:</strong> Smith, "How to Cite a Website."<br>
<strong>Bibliography:</strong> Smith, Jane. "How to Cite a Website." ChicagoCitation. December 15, 2026. https://chicagocitation.online/guides/how-to-cite-a-website/.</p></div>
<h3>Chapter in an edited book</h3>
<div class="card"><p><strong>Full note:</strong> Jane Smith, "Notes and Bibliographies," in <i>The Scholarly Apparatus</i>, ed. John Doe (University Press, 2024), 88.<br>
<strong>Shortened note:</strong> Smith, "Notes and Bibliographies," 90.<br>
<strong>Bibliography:</strong> Smith, Jane. "Notes and Bibliographies." In <i>The Scholarly Apparatus</i>, edited by John Doe, 80-102. University Press, 2024.</p></div>
<h3>Newspaper / magazine article</h3>
<div class="card"><p><strong>Full note:</strong> Jane Smith, "The Footnote Fights Back," <i>Daily Scholar</i>, December 10, 2026.<br>
<strong>Shortened note:</strong> Smith, "Footnote Fights Back."<br>
<strong>Bibliography:</strong> Smith, Jane. "The Footnote Fights Back." <i>Daily Scholar</i>, December 10, 2026.</p></div>
<h2>Chicago Author-Date examples</h2>
<p>Author-Date is used in the sciences and social sciences. Sources are cited in the text as (Author Year, page) and listed alphabetically in a <strong>reference list</strong>, where the year comes right after the author.</p>
<h3>Book</h3>
<div class="card"><p><strong>In-text:</strong> (Smith 2026, 23)<br>
<strong>Reference list:</strong> Smith, Jane. 2026. <i>The Craft of Citation</i>. University Press.</p></div>
<h3>Journal article</h3>
<div class="card"><p><strong>In-text:</strong> (Smith 2026, 51)<br>
<strong>Reference list:</strong> Smith, Jane. 2026. "Citation Practices in the Humanities." <i>Journal of Scholarly Writing</i> 12 (3): 45-67. https://doi.org/10.1000/xyz123.</p></div>
<h3>Website</h3>
<div class="card"><p><strong>In-text:</strong> (Smith 2026)<br>
<strong>Reference list:</strong> Smith, Jane. 2026. "How to Cite a Website." ChicagoCitation. December 15. https://chicagocitation.online/guides/how-to-cite-a-website/.</p></div>
<h2>Patterns to remember</h2>
<ul><li><strong>Bibliography/reference entries invert the first author</strong> (Smith, Jane) so the list alphabetizes by surname; notes use natural order (Jane Smith).</li>
<li><strong>Book and journal titles are italicized;</strong> article, chapter and web-page titles go in quotation marks.</li>
<li><strong>Notes give the exact page cited;</strong> bibliography entries give the article's full page range.</li>
<li><strong>DOIs are preferred over URLs</strong> for journal articles when a DOI exists, written as https://doi.org/…</li>
<li><strong>17th vs 18th edition:</strong> the 17th includes the place of publication for books (Chicago: University Press); the 18th omits it.</li></ul>
<h2>Generate your own Chicago citation</h2>
<p>Paste a DOI, ISBN or URL into the <a href="/chicago-citation-generator/">Chicago citation generator</a> and get the full note, shortened note and bibliography entry — or the Author-Date pair — from one form. Building an annotated bibliography? Use the <a href="/annotated-bibliography-generator/">annotated bibliography generator</a>. Comparing styles? See <a href="/guides/chicago-vs-mla/">Chicago vs MLA</a> and <a href="/guides/in-text-citations/">in-text citations explained</a>.</p>
<h2>FAQ</h2><h3>Which Chicago system should I use?</h3><p>Follow your department or instructor. History, literature and arts usually use Notes &amp; Bibliography; sciences and social sciences usually use Author-Date.</p>
<h3>Do these examples follow the 17th or 18th edition?</h3><p>The 18th edition (2024). The generator can switch to 17th-edition rules (place of publication and et al. thresholds) if your course still requires them.</p>"""
_d=os.path.join(ROOT,'chicago-citation-examples'); os.makedirs(_d,exist_ok=True)
open(os.path.join(_d,'index.html'),'w').write(page('chicago-citation-examples/','Chicago Citation Examples — Notes, Bibliography & Author-Date','Chicago citation examples for books, journal articles, websites and chapters: full notes, shortened notes, bibliography entries and Author-Date references.',_examples_body))
urls.append('chicago-citation-examples/')

# --- Chicago footnote generator (2026-12-25, GSC gap: chicago footnote generator/format/example) ---
_footnote_body = ("<h1>Chicago Footnote Generator</h1>"
 "<p class='sub'>Free Chicago footnote generator: enter a book, journal article or website and get the full footnote, the shortened footnote for later citations, and the matching bibliography entry side by side — Chicago Manual of Style Notes &amp; Bibliography, 17th or 18th edition.</p>"
 + TRUST + tool('chicago') +
 """<script>
document.addEventListener('DOMContentLoaded',function(){
 var sys=document.getElementById('chiSystem');
 if(sys){sys.value='notes';var wrap=sys.closest('div');if(wrap)wrap.style.display='none';}
 var fl=document.querySelector('#fullWrap .lbl');if(fl)fl.textContent='Full footnote \u2014 first citation';
 var sl=document.querySelector('#shortWrap .lbl');if(sl)sl.textContent='Shortened footnote \u2014 later citations';
 var src=document.getElementById('src');if(src&&!document.getElementById('title').value){
  src.value='book';
  document.getElementById('authors').value='Smith, Jane';
  document.getElementById('title').value='The Craft of Citation';
  document.getElementById('publisher').value='University Press';
  document.getElementById('year').value='2026';
  document.getElementById('citedPage').value='23';
 }
});
</script>
<p class="hint">A worked book example is filled in above so you can see the footnote format immediately \u2014 replace it with your own source, or paste a DOI/ISBN into auto-fill. Switch Source type for journal articles and websites; every form updates as you type and each has its own Copy button.</p>
<h2>Chicago footnote format at a glance</h2>
<p>In Chicago Notes &amp; Bibliography style (history, literature, the arts), sources are cited in <strong>footnotes</strong> (bottom of the page) or <strong>endnotes</strong> (end of the paper) \u2014 the format of the note itself is identical either way. The <strong>first</strong> citation of a source is a <strong>full footnote</strong> with complete publication details and the exact page you cited. Every <strong>later</strong> citation of the same source is a <strong>shortened footnote</strong>: author surname, short title, page. The same source also appears once in the <strong>bibliography</strong> at the end, alphabetized by author. This generator produces all three forms from one form so they always agree.</p>
<table><tr><th></th><th>Full footnote (first citation)</th><th>Shortened footnote (later citations)</th><th>Bibliography entry</th></tr>
<tr><td><strong>Author</strong></td><td>Natural order: Jane Smith</td><td>Surname only: Smith</td><td>Inverted first author: Smith, Jane</td></tr>
<tr><td><strong>Title</strong></td><td>Full title</td><td>Short title (usually up to four words)</td><td>Full title</td></tr>
<tr><td><strong>Publication details</strong></td><td>In parentheses for books; journal volume/issue/year for articles</td><td>Omitted</td><td>Full details, no parentheses</td></tr>
<tr><td><strong>Page</strong></td><td>Exact page cited</td><td>Exact page cited</td><td>Article's full page range (journals/chapters)</td></tr>
<tr><td><strong>Punctuation</strong></td><td>Commas between elements</td><td>Commas between elements</td><td>Periods between elements</td></tr></table>
<h2>Chicago footnote examples</h2>
<h3>Book</h3>
<div class="card"><p><strong>Full footnote:</strong> Jane Smith, <i>The Craft of Citation</i> (University Press, 2026), 23.<br>
<strong>Shortened footnote:</strong> Smith, <i>Craft of Citation</i>, 23.<br>
<strong>Bibliography:</strong> Smith, Jane. <i>The Craft of Citation</i>. University Press, 2026.</p></div>
<h3>Journal article</h3>
<div class="card"><p><strong>Full footnote:</strong> Jane Smith, "Citation Practices in the Humanities," <i>Journal of Scholarly Writing</i> 12, no. 3 (2026): 51, https://doi.org/10.1000/xyz123.<br>
<strong>Shortened footnote:</strong> Smith, "Citation Practices," 53.<br>
<strong>Bibliography:</strong> Smith, Jane. "Citation Practices in the Humanities." <i>Journal of Scholarly Writing</i> 12, no. 3 (2026): 45-67. https://doi.org/10.1000/xyz123.</p></div>
<h3>Website</h3>
<div class="card"><p><strong>Full footnote:</strong> Jane Smith, "How to Cite a Website," ChicagoCitation, December 15, 2026, https://chicagocitation.online/guides/how-to-cite-a-website/.<br>
<strong>Shortened footnote:</strong> Smith, "How to Cite."<br>
<strong>Bibliography:</strong> Smith, Jane. "How to Cite a Website." ChicagoCitation. December 15, 2026. https://chicagocitation.online/guides/how-to-cite-a-website/.</p></div>
<h2>Footnote numbering, shortened notes and ibid.</h2>
<ul>
<li><strong>Numbering:</strong> footnote numbers run consecutively through the paper (1, 2, 3 \u2026), restarting only if your instructor or publisher asks for per-chapter numbering. The superscript number in the text goes after the punctuation of the clause it supports.</li>
<li><strong>First vs later citations:</strong> give the full footnote the first time each source appears, even if that is late in the paper; use the shortened footnote every time after that. If several notes to the same source cluster together, each still gets its own number and shortened form with its own page.</li>
<li><strong>Short title:</strong> shorten the title to its key words (dropping a leading <i>The/A/An</i>), keeping it recognizable \u2014 <i>Craft of Citation</i>, not <i>Craft</i>. The generator derives the short title automatically; override it in the short-title field if your instructor prefers a different form.</li>
<li><strong>Ibid.:</strong> older Chicago style used <i>ibid.</i> ("in the same place") when a note repeated the source in the immediately preceding note. The 17th and 18th editions discourage <i>ibid.</i> in favor of the shortened footnote, which stays clear when notes are moved during editing \u2014 so this generator outputs the shortened form instead. Use <i>ibid.</i> only if your department explicitly requires it.</li>
<li><strong>No author?</strong> Start the footnote with the title (shortened title in later notes) and alphabetize the bibliography entry by title.</li>
<li><strong>17th vs 18th edition:</strong> the 18th edition (2024) omits the place of publication for books and tightens the et al. thresholds in notes; the 17th (2017) includes the place \u2014 (Chicago: University Press, 2026). Switch editions in the tool above and the footnote follows.</li>
</ul>
<h2>Footnote or bibliography \u2014 do you need both?</h2>
<p>Usually yes: Notes &amp; Bibliography papers include a bibliography listing every source cited in the notes, and the generator shows the matching entry next to each footnote so you can copy both. Some instructors accept full footnotes without a separate bibliography, and some short papers use a selected bibliography \u2014 follow your assignment sheet. Building the list itself? Use the <a href="/bibliography-generator/">bibliography generator</a> to collect and export entries, the <a href="/chicago-citation-generator/">Chicago citation generator</a> for Author-Date or other source types, and <a href="/chicago-citation-examples/">Chicago citation examples</a> for chapters, newspapers and more worked forms. For student papers your school may follow Turabian, Chicago's student adaptation \u2014 see the <a href="/turabian-citation-generator/">Turabian citation generator</a>.</p>
<h2>FAQ</h2>
<h3>How do I format a Chicago footnote?</h3><p>Author in natural order, title (italic for books and journals, quotation marks for articles and web pages), publication details, then the exact page cited, with commas between elements and a period at the end: Jane Smith, <i>The Craft of Citation</i> (University Press, 2026), 23. Enter your source above and copy the full footnote; use the shortened footnote for every later citation of the same source.</p>
<h3>What is the difference between a footnote and an endnote in Chicago style?</h3><p>Only placement: footnotes sit at the bottom of the page, endnotes are collected at the end of the paper or chapter. The note format \u2014 full first, shortened after \u2014 is the same, so this generator works for both.</p>
<h3>Should I use ibid. in Chicago footnotes?</h3><p>Generally no. The 17th and 18th editions of the Chicago Manual discourage <i>ibid.</i> and recommend the shortened footnote (surname, short title, page) instead, unless your instructor or publisher specifically asks for <i>ibid.</i></p>
<h3>Is this Chicago footnote generator free?</h3><p>Yes \u2014 generating footnotes, shortened notes and bibliography entries, copying them and TXT export are free and unlimited with no sign-up. Pro ($4.99/mo or $39/yr) adds cloud projects, batch auto-fill and BibTeX export; see <a href="/pricing/">pricing</a>.</p>""")
_d=os.path.join(ROOT,'chicago-footnote-generator'); os.makedirs(_d,exist_ok=True)
open(os.path.join(_d,'index.html'),'w').write(page('chicago-footnote-generator/','Chicago Footnote Generator \u2014 Full & Shortened Notes','Free Chicago footnote generator: full footnote, shortened footnote and matching bibliography entry for books, journal articles and websites, in Chicago Notes & Bibliography (17th/18th edition) with copy buttons.',_footnote_body))
urls.append('chicago-footnote-generator/')


pricing="""<h1>Pricing</h1><p class="sub">Generating citations is free and unlimited. Pro adds cloud projects, batch auto-fill and BibTeX export.</p><div class="trust"><span><b>Free &amp; unlimited</b> generation</span><span>No sign-up needed</span><span>Secure checkout by Waffo</span><a href="/refund/">14-day refunds</a><a href="/privacy/">Privacy</a></div>
<div class="cards"><div class="card"><h3>Free</h3><div class="price">$0</div><ul><li>Unlimited Chicago / MLA / APA / Harvard citations</li><li>DOI / ISBN auto-fill</li><li>Bibliography list saved in your browser</li><li>Copy + TXT export</li></ul><p><a class="btn2" style="display:inline-block;text-decoration:none" href="/chicago-citation-generator/">Start free</a></p></div>
<div class="card"><h3>Pro Monthly</h3><div class="price">$4.99<span style="font-size:16px">/mo</span></div><ul><li>Everything in Free</li><li>20 cloud projects across devices</li><li>Batch auto-fill up to 50 sources</li><li>BibTeX export</li></ul><p><button class="btn" id="buy-monthly" onclick="checkout('monthly')" disabled>Upgrade — $4.99/mo</button></p></div>
<div class="card"><h3>Pro Yearly <span class="badge">Best value</span></h3><div class="price">$39<span style="font-size:16px">/yr</span></div><ul><li>Everything in Pro Monthly</li><li>Unlimited cloud projects</li><li>Batch auto-fill up to 200 sources</li><li>BibTeX export + priority support</li></ul><p><button class="btn" id="buy-yearly" onclick="checkout('yearly')" disabled>Upgrade — $39/yr</button></p></div></div>
<p id="payStatus" class="hint">Secure checkout by Waffo. Cancel anytime; access continues to the end of the paid period.</p>
<p>Subscriptions renew automatically until cancelled. To cancel, email hello@chicagocitation.online from your account email with the subject &quot;Cancel Pro&quot; at least 24 hours before renewal; cancelling stops the next renewal and Pro access continues to the end of the paid period. See the <a href="/refund/">refund policy</a> (14-day refunds).</p>"""
for path,title,body in [('pricing/','Pricing',pricing),
 ('terms/','Terms of Service','''<h1>Terms of Service</h1>
<p>ChicagoCitation provides a citation formatting tool. The Free plan ($0) includes unlimited Chicago, MLA, APA and Harvard citation generation, DOI/ISBN auto-fill, a bibliography list saved in your browser, and TXT export. Pro Monthly ($4.99/month) adds 20 cloud projects, batch auto-fill of up to 50 sources at a time, and BibTeX export. Pro Yearly ($39/year) adds unlimited cloud projects, batch auto-fill of up to 200 sources, BibTeX export and priority support.</p>
<h2>Subscriptions, auto-renewal and cancellation</h2>
<p>Pro subscriptions are billed through Waffo and <strong>renew automatically</strong> at the end of each billing period (monthly or yearly) at the then-current price, charged to your original payment method, until you cancel. <strong>How to cancel:</strong> email <a href="mailto:hello@chicagocitation.online">hello@chicagocitation.online</a> from the email address on your account, with the subject "Cancel Pro", at least 24 hours before your renewal date. We will confirm cancellation by email; cancelling stops the next renewal and Pro access continues to the end of the paid period, after which your account returns to the Free plan. Cancelling does not by itself refund charges already made — see the <a href="/refund/">refund policy</a> (14-day refunds).</p>
<h2>Your responsibilities and liability for breach</h2>
<p>You are responsible for everything done under your account and for the accuracy and legality of the source details you enter. You agree not to: use the service for unlawful purposes or to infringe others' rights; attempt to bypass plan limits, payment, or access controls; scrape, overload, probe, or disrupt the service or the third-party metadata services it calls; resell or share your Pro account; or submit false payment information or dispute a charge you authorized without first contacting us.</p>
<p>If you breach these terms, you are liable for the losses your breach causes us and third parties, and you agree to indemnify and hold ChicagoCitation harmless from claims, damages, and reasonable costs (including payment-processor fees and chargeback costs) arising from your breach or misuse. We may suspend or terminate your account, with or without notice, for material or repeated breach; termination for breach does not entitle you to a refund of the current period except where the law requires one. Amounts you owe us because of your breach remain payable after termination.</p>
<h2>Accuracy and warranty</h2>
<p>Citations are generated from details you enter or fetch with DOI/ISBN auto-fill from Crossref/Open Library; metadata from those services can be incomplete or wrong, so verify details and formatting against your institution guide before submission. The service is provided as-is without warranty. To the extent permitted by law, our total liability to you is limited to the amount you paid us in the 12 months before the claim.</p>
<p>Questions about these terms: hello@chicagocitation.online.</p>'''),
 ('privacy/','Privacy Policy','<h1>Privacy Policy</h1><p>Free citations you generate and save are stored only in your browser (localStorage) on your device. If you sign in with Google, we store your account email, name and profile picture, your plan and subscription expiry, and any cloud projects you save, so Pro features work across devices. Payments are processed by Waffo; we never see or store your card details. Auto-fill you start yourself sends a DOI you paste to Crossref (api.crossref.org) and an ISBN to Open Library (openlibrary.org) to fetch that source metadata, under those services own policies; a pasted URL is parsed only in your browser. We use Google Analytics and Microsoft Clarity to understand aggregate site usage (pages viewed, approximate region, device type, and anonymized interaction patterns); these services set cookies and process usage data under their own privacy policies. If you send the contact form or subscribe for citation-format updates, we store the name, email and message (or email and signup page) you submit so we can reply or send those updates; email hello@chicagocitation.online to delete it or unsubscribe. Email hello@chicagocitation.online to delete your account data.</p>'),
 ('refund/','Refund Policy','<h1>Refund Policy</h1><p>The Free plan costs $0, so there is nothing to refund. Pro Monthly ($4.99/month) and Pro Yearly ($39/year): email hello@chicagocitation.online within 14 days of a charge for a full refund of that charge, no questions asked. After 14 days, yearly plans are refunded pro-rata for unused whole months. Refunds go back to the original payment method, usually within 5-10 business days. To cancel, email hello@chicagocitation.online from your account email with the subject "Cancel Pro" at least 24 hours before renewal; cancelling stops future renewals and Pro access continues to the end of the paid period.</p>'),
 ('contact/','Contact','''<h1>Contact</h1><p>Send a question or correction below — it is saved to our system and we reply by email. You can also email <a href="mailto:hello@chicagocitation.online">hello@chicagocitation.online</a> directly.</p><div class="card"><form onsubmit="return submitContact(event)"><label>Your name</label><input name="name" autocomplete="name" placeholder="Jane Smith"><label>Email (for our reply)</label><input type="email" name="email" required autocomplete="email" placeholder="you@university.edu"><label>Message</label><textarea name="message" rows="6" required placeholder="What should we fix or explain?"></textarea><input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true"><button class="btn" type="submit">Send message</button><div class="status" id="contactStatus" aria-live="polite"></div></form></div>''')]:
    d=os.path.join(ROOT,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(page(path,title+' — ChicagoCitation',title,body)); urls.append(path)
account_body='<h1>Your account</h1><div class="card" id="accountPanel">Loading…</div>'
d=os.path.join(ROOT,'account'); os.makedirs(d,exist_ok=True)
open(os.path.join(d,'index.html'),'w').write(page('account/','Your account — ChicagoCitation','Your ChicagoCitation account, plan and cloud projects.',account_body).replace('<meta name="robots" content="index, follow">','<meta name="robots" content="noindex, follow">'))
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'<url><loc>{BASE}/{u}</loc></url>' for u in urls)+'\n</urlset>'
open(ROOT+'/sitemap.xml','w').write(sm)
open(ROOT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
open(ROOT+'/llms.txt','w').write('# ChicagoCitation\nFree Chicago, MLA, APA and Harvard citation generator.\n'+'\n'.join(BASE+'/'+u for u in urls)+'\n')
import shutil as _sh
for _f in ('favicon.ico','favicon.png','apple-touch-icon.png'): _sh.copy(os.path.join(os.path.dirname(__file__),'static',_f),os.path.join(ROOT,_f))
print('pages',len(urls))
