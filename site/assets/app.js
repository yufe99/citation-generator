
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
