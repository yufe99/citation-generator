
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
