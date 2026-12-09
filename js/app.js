const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const SYM={USD:'$',EUR:'€',GBP:'£',CAD:'CA$',AUD:'A$'};
let mode='invoice',lblTouched=false;
const LOCK_SVG='<svg class="i-open" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10V7a5 5 0 0 1 9.9-1" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><rect x="4" y="10" width="16" height="10" rx="2.5" fill="none" stroke="currentColor" stroke-width="2.2"/></svg><svg class="i-shut" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10V7a5 5 0 0 1 10 0v3" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><rect x="4" y="10" width="16" height="10" rx="2.5" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>';
const rowT=(d,q,p,lock)=>{const L=!!lock,R=L?' readonly':'';return `<div class="rw${L?' locked':''}"><div class="row"><button class="grip" type="button" aria-label="Reorder item. Drag, or use the up and down arrow keys.">⠿</button><div class="rf"><input class="d" aria-label="Description" placeholder="Description" enterkeyhint="next" autocomplete="off" value="${d}"${R}><div class="rn"><label class="nf"><span class="lb">Qty</span><input class="q" aria-label="Quantity" inputmode="decimal" enterkeyhint="next" autocomplete="off" placeholder="1" value="${q}"${R}></label><label class="nf"><span class="lb">Unit price</span><input class="p" aria-label="Unit price" inputmode="decimal" enterkeyhint="next" autocomplete="off" placeholder="0.00" value="${p}"${R}></label><output class="lt" aria-label="Line amount"></output></div></div><div class="ra"><button class="lk" type="button" aria-label="${L?'Unlock item':'Lock item'}" aria-pressed="${L}">${LOCK_SVG}</button><button class="x" type="button" aria-label="Delete item" aria-disabled="${L}">×</button></div></div></div>`};
$('#rows').innerHTML=rowT('Brand identity refresh',1,1800)+rowT('Packaging illustrations',6,120)+rowT('Website copy edit (hours)',4,85);
let nums={invoice:'INV-0042',receipt:'REC-0019'};let lastTot=0;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const r2=n=>Math.round((n+Number.EPSILON)*100)/100;
const nv=(v,lo=0,hi=Infinity)=>{let n=num(v);if(!isFinite(n))n=0;return Math.min(hi,Math.max(lo,n))};
const markBad=(el,bad)=>{if(el)el.setAttribute('aria-invalid',bad?'true':'false')};
/* Parses "1,234.56" / "1.234,56" / "1 234,56" / "12,5" / ".5" / "(50)".
   Returns NaN for input it cannot read, so callers can flag the field instead of
   silently using 0. Mixed separators: the last one is the decimal point. */
function num(v){
 let s=String(v).replace(/[\s\u00a0\u202f']/g,'');
 if(!s)return 0;
 let neg=false;
 if(/^\(.*\)$/.test(s)){neg=true;s=s.slice(1,-1)}
 if(s[0]==='-'){neg=true;s=s.slice(1)}
 s=s.replace(/^\+/,'');
 if(!/^\d*[.,]?\d*(?:[.,]\d+)*$/.test(s)||!/\d/.test(s))return NaN;
 const seps=s.match(/[.,]/g)||[],d=nf()==='en-US'?'.':',';
 let str;
 if(!seps.length)str=s;
 else if(seps.length===1){
  const i=s.search(/[.,]/),sep=s[i],head=s.slice(0,i),tail=s.slice(i+1);
  if(!head)str='0.'+(tail||'0');
  else if(!tail)str=head;
  else if(tail.length<=2)str=head+'.'+tail;
  else if(tail.length===3)str=sep===d?head+'.'+tail:head+tail;
  else return NaN}
 else{
  const sep=seps[seps.length-1],i=s.lastIndexOf(sep),head=s.slice(0,i),tail=s.slice(i+1),others=[...new Set(head.match(/[.,]/g)||[])];
  if(others.length&&others[0]===sep)str=tail.length===3?head.split(/[.,]/).join('')+tail:null;
  else str=head.split(/[.,]/).join('')+'.'+(tail||'0');
  if(str===null)return NaN}
 const n=parseFloat(str);
 return isFinite(n)?(neg?-n:n):NaN
}
const nf=()=>$('#nfmt').value;
const money=n=>{const sg=n<0?'-':'',c=$('#cur').value,v=Math.abs(n).toLocaleString(nf(),{minimumFractionDigits:2,maximumFractionDigits:2});if(c==='CUSTOM'){const y=$('#csym').value.trim()||$('#ccode').value.trim().toUpperCase()||'¤';return sg+($('#cpos').value==='a'?v+'\u00a0'+y:y+(/[\p{L}\d]$/u.test(y)?'\u00a0':'')+v)}return sg+SYM[c]+v};
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function fd(iso){if(!iso)return'';const[y,m,d]=iso.split('-'),f=$('#dfmt').value;return f==='i'?iso:f==='u'?`${m}/${d}/${y}`:`${+d} ${MON[m-1]} ${y}`}
function onC(h){const n=parseInt(h.slice(1),16),r=n>>16,g=(n>>8)&255,b=n&255;return(0.299*r+0.587*g+0.114*b)>150?'#14160f':'#fff'}
function render(){
 $$('[data-b]').forEach(i=>$$(`[data-o="${i.dataset.b}"]`).forEach(o=>o.textContent=i.value));
 let sub=0,h='';
 $$('.row').forEach(r=>{const qi=r.querySelector('.q'),pi=r.querySelector('.p'),qv=qi.value,pv=pi.value,qe=qv.trim()==='',pe=pv.trim()==='',qn=num(qv),pn=num(pv);
  markBad(qi,!qe&&(!isFinite(qn)||qn<0));markBad(pi,!pe&&(!isFinite(pn)||pn<0));
  const q=qe?1:nv(qv),p=pe?0:nv(pv),t=r2(q*p);sub=r2(sub+t);r.querySelector('.lt').textContent=money(t);
  h+=`<tr><td></td><td class="n">${q}</td><td class="n">${money(p)}</td><td class="n">${money(t)}</td></tr>`});
 $('#dRows').innerHTML=h;$$('#dRows tr').forEach((tr,i)=>tr.firstChild.textContent=$$('.row .d')[i].value);
 const dT=$('#discT').value,dvN=num($('#disc').value),tpN=num($('#taxP').value),shN=num($('#ship').value);
 markBad($('#disc'),!isFinite(dvN)||dvN<0||(dT==='p'&&dvN>100));markBad($('#taxP'),!isFinite(tpN)||tpN<0);markBad($('#ship'),!isFinite(shN)||shN<0);
 const dv=nv($('#disc').value,0,dT==='p'?100:Infinity),disc=r2(Math.min(sub,dT==='p'?sub*dv/100:dv)),tax=r2((sub-disc)*nv($('#taxP').value,0)/100),ship=r2(nv($('#ship').value,0)),tot=r2(sub-disc+tax+ship);
 $('#tS').textContent=money(sub);$('#tD').textContent='−'+money(disc);$('#tT').textContent=money(tax);$('#tH').textContent=money(ship);$('#tG').textContent=money(tot);
 $('#tD').parentNode.classList.toggle('z',disc===0);$('#tT').parentNode.classList.toggle('z',tax===0);$('#tH').parentNode.classList.toggle('z',ship===0);
 $('#tTL').textContent=`${$('#taxL').value||'Tax'} (${nv($('#taxP').value,0)}%)`;$('#grand').textContent=money(tot);lastTot=tot;
 $('#oD1').textContent=fd($('#d1').value);$('#oD2').textContent=fd($('#d2').value);
 $('#dTitle').textContent=$('#lblT').value;
 const rec=mode==='receipt';
 $('#lD2').textContent=rec?'Paid on':'Due';if(rec)$('#oD2').textContent=fd($('#d3').value);
 $('#lSt').textContent=rec?'Method':'Status';$('#oSt').textContent=rec?$('input[name=pm]:checked').value:$('input[name=st]:checked').value;
 $('#lBill').textContent=rec?'Received from':'Bill to';$('#tGL').textContent=rec?'Total paid':'Total due';
 /* the logo slot is empty until something is uploaded: no placeholder ever prints */
 $('#doc').classList.toggle('no-logo',!$('#logo img'));
 paintWm();paintLinks();
 $('#lD2').classList.remove('r-due');$('#oD2').classList.remove('r-due');
 if(!rec){$('#lD2').classList.add('r-due');$('#oD2').classList.add('r-due')}
 $('#lPay').textContent=rec?'Paid with':'Payment details';
 /* the strip that repeats at the foot of every printed page */
 $('#runId').textContent=[$('[data-b=num]').value,$('[data-b=from]').value].filter(Boolean).join(' \u00b7 ');
 autoSave();
 fit();
}
/* Watermark. The opaque-looking layer is one absolutely positioned element behind
   everything (see .wm in the CSS); print switches it to position:fixed so the mark
   repeats on every page instead of only the first. Opacity, size and placement are
   plain numbers, so they ride along in the document snapshot and the brand preset. */
function paintWm(){const w=$('#wm'),op=$('#wmOp'),sz=$('#wmSz'),pos=$('#wmPos');if(!w||!op)return;
 const src=w.querySelector('img');
 w.toggleAttribute('data-on',!!src);
 w.dataset.pos=pos.value;
 w.style.setProperty('--wm-op',String(nv(op.value,0,100)/100));
 w.style.setProperty('--wm-sz',nv(sz.value,10,100)+'%');
 /* the tiled variant paints through background-image, the others through the <img> */
 w.style.backgroundImage=pos.value==='tile'&&src?`url("${src.src}")`:'';
 const v=$('#wmOpV'),z=$('#wmSzV');if(v)v.textContent=nv(op.value,0,100)+'%';if(z)z.textContent=nv(sz.value,10,100)+'%';
 const n=$('#wmName');if(n)n.textContent=src?'Watermark set':'None'}
/* Only http(s), mailto and tel become a live href. Anything else is flagged on the
   field and left out of the document rather than written in as a clickable scheme. */
const safeUrl=v=>{const s=String(v).trim();return /^(https?:\/\/|mailto:|tel:)/i.test(s)?s:''};
function paintLinks(){const box=$('#pays');if(!box)return;const out=[];
 [['payL','payU'],['pay2L','pay2U']].forEach(([lk,uk])=>{const f=$('#'+uk);if(!f)return;
  const raw=f.value.trim(),url=safeUrl(raw),lab=($('#'+lk).value||'').trim();
  markBad(f,!!raw&&!url);
  if(!url)return;
  out.push(`<a href="${esc(url)}" target="_blank" rel="noopener noreferrer"><b>${esc(lab||url)}</b><small>${esc(url)}</small></a>`)});
 box.innerHTML=out.join('')}
/* A typed signature should read as one line above the rule, like a real one: shrink
   it to fit the block rather than letting it wrap to three lines, but never below 16px.
   Below 1024px the preview is display:none while you edit, so a measurement taken
   now reads a zero-width box and "it fits at 24px" — which left the name nowrap and
   running past the right margin on a phone. Skip the measurement while hidden and
   let fit() take it again the moment the sheet is laid out. */
function fitSig(){const n=$('#sigN');if(!n)return;
 n.style.fontSize='';n.style.whiteSpace='nowrap';
 if(!n.textContent.trim()||!n.offsetParent)return;
 const avail=Math.max(80,n.parentElement.clientWidth-16);
 for(let s=24;s>=16;s-=.5){n.style.fontSize=s+'px';if(n.scrollWidth<=avail){n.style.whiteSpace='nowrap';return}}
 n.style.whiteSpace='normal'}
/* Pagination note. The fit itself is the Tight spacing switch: shaving spacing
   automatically means predicting a page count, and two measurements with the real
   paginator over CDP showed why that prediction is not reliable at the boundary —
   the .doc min-height floors the height the screen reports, and the print-only
   running strip is absorbed by that floor on some documents and not others. So the
   switch is explicit and the note just reports the consequence. */
const sheetH=()=>$('#doc').dataset.paper==='letter'?1056:1123;
function pageNote(){const d=$('#doc'),note=$('#fitNote');if(!note)return;
 if(!d.offsetHeight){note.hidden=true;note.textContent='';return}   /* preview hidden */
 const sheet=sheetH(),h=d.offsetHeight,tight=d.classList.contains('tight');
 note.hidden=true;note.textContent='';
 if(tight){note.hidden=false;
  note.textContent=h<=sheet?'Tight spacing: this fits on 1 page.'
   :'Tight spacing is on, but this still runs past one page.';return}
 if(h>sheet){note.hidden=false;
  note.textContent='This runs past one page — turn on Tight spacing in Customise to pull it back onto the sheet.'}}
function fit(){pageNote();fitSig();const st=$('#stage'),d=$('#doc'),w=d.offsetWidth,w2=st.clientWidth-(innerWidth>=1024?48:24);if(w2<=0)return;
 const s=Math.min(innerWidth>=1024?1.1:1,w2/w);d.style.transform=`scale(${s})`;$('#sizer').style.width=w*s+'px';$('#sizer').style.height=d.offsetHeight*s+'px'}
function setMode(m){nums[mode]=$('[data-b=num]').value;mode=m;document.body.dataset.mode=m;$('#mInv').setAttribute('aria-pressed',m==='invoice');$('#mRec').setAttribute('aria-pressed',m==='receipt');
 $('[data-b=num]').value=nums[m];if(!lblTouched)$('#lblT').value=m==='invoice'?'Invoice':'Receipt';
 render()}
$('#mInv').onclick=()=>setMode('invoice');$('#mRec').onclick=()=>setMode('receipt');
document.addEventListener('input',e=>{if(e.target.closest('#editor,#sheet'))render()});document.addEventListener('change',render);
/* rows: add, delete, swipe */
const isLocked=rw=>!!rw&&rw.classList.contains('locked');
function syncLockAll(){const all=$$('.rw'),on=all.length>0&&all.every(isLocked),b=$('#lockAll');
 if(!b)return;b.textContent=on?'Unlock all items':'Lock all items';b.setAttribute('aria-pressed',on?'true':'false');b.hidden=all.length===0}
function lockRow(rw,on){
 rw.classList.toggle('locked',on);
 rw.querySelectorAll('.d,.q,.p').forEach(i=>{i.readOnly=on});
 const lk=rw.querySelector('.lk');lk.setAttribute('aria-pressed',on?'true':'false');lk.setAttribute('aria-label',on?'Unlock item':'Lock item');
 rw.querySelector('.x').setAttribute('aria-disabled',on?'true':'false');
 if(on)rw.querySelector('.row').style.transform='';
 syncLockAll();autoSave()}
$('#lockAll').onclick=()=>{const all=$$('.rw');if(!all.length)return;const on=all.some(rw=>!isLocked(rw));
 all.forEach(rw=>lockRow(rw,on));render();toast(on?'All items locked':'All items unlocked')};
$('#add').onclick=()=>{$('#rows').insertAdjacentHTML('beforeend',rowT('','',''));render();syncLockAll();$$('.row .d').pop().focus()};
$('#rows').addEventListener('click',e=>{
 const lk=e.target.closest('.lk');
 if(lk){const rw=lk.closest('.rw');lockRow(rw,!isLocked(rw));render();toast(isLocked(rw)?'Item locked':'Item unlocked');return}
 if(!e.target.closest('.x'))return;
 const rw=e.target.closest('.rw');
 if(isLocked(rw))return toast('Unlock this item first — it is locked against deletion.');
 delRow(rw)});
function delRow(rw){if(isLocked(rw))return toast('Unlock this item first — it is locked against deletion.');
 const rows=$('#rows'),i=[...rows.children].indexOf(rw);rw.remove();render();syncLockAll();
 toast('Item deleted',()=>{rows.insertBefore(rw,rows.children[i]||null);rw.querySelector('.row').style.transform='';syncLockAll();render()})}
let sx=0,sy=0,sr=null,sdx=0,sdy=0,sw=false;
const swEnd=()=>{if(!sr)return;sr.classList.remove('drag');const rw=sr.closest('.rw');
 if(sw&&sdx<-90)delRow(rw);else sr.style.transform='';sr=null;sdx=0;sdy=0;sw=false};
$('#rows').addEventListener('touchstart',e=>{if(e.target.closest('.grip,.lk,.x'))return;
 const rw=e.target.closest('.rw');if(!rw||isLocked(rw))return;
 sr=e.target.closest('.row');sx=e.touches[0].clientX;sy=e.touches[0].clientY;sdx=0;sdy=0;sw=false},{passive:true});
$('#rows').addEventListener('touchmove',e=>{if(!sr)return;
 const dx=e.touches[0].clientX-sx,dy=e.touches[0].clientY-sy;
 if(!sw){if(Math.abs(dx)<12||Math.abs(dx)<=Math.abs(dy))return;sw=true;sr.classList.add('drag')}
 sdx=Math.min(0,dx);sdy=0;sr.style.transform=`translateX(${sdx}px)`},{passive:true});
$('#rows').addEventListener('touchend',swEnd);$('#rows').addEventListener('touchcancel',swEnd);
const rowsEl=$('#rows');let dg=null,y0=0;
rowsEl.addEventListener('pointerdown',e=>{const g=e.target.closest('.grip');if(!g)return;
 const rw=g.closest('.rw');if(isLocked(rw))return toast('Unlock this item first — it is locked in place.');
 dg=rw;y0=e.clientY;dg.classList.add('lift');g.setPointerCapture(e.pointerId);e.preventDefault()});
rowsEl.addEventListener('pointermove',e=>{if(dg)dg.style.transform=`translateY(${e.clientY-y0}px)`});
rowsEl.addEventListener('pointerup',e=>{if(!dg)return;let ref=null;for(const x of rowsEl.children){if(x===dg)continue;const r=x.getBoundingClientRect();if(e.clientY<r.top+r.height/2){ref=x;break}}dg.style.transform='';dg.classList.remove('lift');rowsEl.insertBefore(dg,ref);dg=null;render()});
rowsEl.addEventListener('pointercancel',()=>{if(dg){dg.style.transform='';dg.classList.remove('lift');dg=null}});
rowsEl.addEventListener('keydown',e=>{const g=e.target.closest('.grip');if(!g||(e.key!=='ArrowUp'&&e.key!=='ArrowDown'))return;e.preventDefault();
 const rw=g.closest('.rw');if(isLocked(rw))return toast('Unlock this item first — it is locked in place.');
 if(e.key==='ArrowUp'&&rw.previousElementSibling)rowsEl.insertBefore(rw,rw.previousElementSibling);else if(e.key==='ArrowDown'&&rw.nextElementSibling)rowsEl.insertBefore(rw.nextElementSibling,rw);rw.querySelector('.grip').focus();render()});
/* logo */
$('#logoIn').onchange=e=>{const f=e.target.files[0];if(!f)return;const r=new FileReader();r.onload=()=>{$('#logo').innerHTML=`<img alt="" src="${r.result}">`;render()};r.readAsDataURL(f)};
/* removing the logo empties the slot: the position stays blank, there is no placeholder */
$('#logoRm').onclick=()=>{const i=$('#logo input,#logo img');if(i)i.remove();$('#logo').innerHTML='';render()};
/* watermark controls */
$('#wmIn').onchange=e=>{const f=e.target.files[0];if(!f)return;const r=new FileReader();r.onload=()=>{$('#wm').innerHTML=`<img alt="" src="${r.result}">`;render()};r.readAsDataURL(f)};
$('#wmRm').onclick=()=>{$('#wm').innerHTML='';render()};
/* signature */
const cv=$('#pad'),cx=cv.getContext('2d');let dr=false;
function sizeCv(){const r=cv.getBoundingClientRect();if(!r.width||cv.width===Math.round(r.width*2))return;const keep=$('#sigI').hidden?null:$('#sigI').src;cv.width=Math.round(r.width*2);cv.height=Math.round(r.height*2);cx.setTransform(2,0,0,2,0,0);cx.lineWidth=2;cx.lineCap='round';if(keep){const im=new Image();im.onload=()=>cx.drawImage(im,0,0,r.width,r.height);im.src=keep}}
const pt=e=>{const r=cv.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
cv.onpointerdown=e=>{sizeCv();dr=true;cv.setPointerCapture(e.pointerId);cx.beginPath();cx.moveTo(...pt(e))};
cv.onpointermove=e=>{if(dr){cx.lineTo(...pt(e));cx.stroke()}};
cv.onpointerup=cv.onpointercancel=()=>{if(!dr)return;dr=false;$('#sigI').src=cv.toDataURL();$('#sigI').hidden=false;$('#sigN').textContent='';autoSave()};
$('#sigT').oninput=e=>{$('#sigN').textContent=e.target.value;$('#sigI').hidden=true;fitSig()};
$('#sigC').onclick=()=>{cx.clearRect(0,0,cv.width,cv.height);$('#sigI').hidden=true;$('#sigN').textContent='';$('#sigT').value='';autoSave()};
/* views */
function go(v){if(v==='custom')opener=$('#menu').contains(document.activeElement)?$('#menuBtn'):document.activeElement;$('#menu').hidden=true;$('#menuBtn').setAttribute('aria-expanded','false');
 if(v==='custom'){$('#sheet').hidden=false;$('#scrim').hidden=false;$('#sheet').focus();return}
 closeSheet();document.body.dataset.view=v;scrollTo(0,0);if(v!=='saved')requestAnimationFrame(fit)}
let opener=null;
function closeSheet(){const was=!$('#sheet').hidden;$('#sheet').hidden=true;$('#scrim').hidden=true;if(was&&opener&&opener.offsetParent!==null)opener.focus()}
$$('[data-go]').forEach(b=>b.onclick=()=>go(b.dataset.go));
$('#bPrev').onclick=()=>go('preview');$('#scrim').onclick=closeSheet;$('#done').onclick=closeSheet;
$('#menuBtn').onclick=()=>{const h=$('#menu').hidden;$('#menu').hidden=!h;$('#menuBtn').setAttribute('aria-expanded',h);if(h)$('#menu button').focus()};
addEventListener('keydown',e=>{
 if(e.key==='Escape'){if(!$('#clrBox').hidden){closeClr();return}if(!$('#impBox').hidden){closeImp();return}
  closeSheet();if(!$('#menu').hidden){$('#menu').hidden=true;$('#menuBtn').focus()}}
 const sh=$('#sheet');
 if(e.key==='Tab'&&!sh.hidden){const f=$$('#sheet button,#sheet input,#sheet select,#sheet textarea').filter(x=>x.offsetParent!==null),a=f[0],z=f[f.length-1],ac=document.activeElement;if(e.shiftKey&&(ac===a||ac===sh)){e.preventDefault();z.focus()}else if(!e.shiftKey&&ac===z){e.preventDefault();a.focus()}}
 if(!$('#menu').hidden&&(e.key==='ArrowDown'||e.key==='ArrowUp')){e.preventDefault();const it=$$('#menu button'),i=it.indexOf(document.activeElement);it[(i+(e.key==='ArrowDown'?1:-1)+it.length)%it.length].focus()}
});
addEventListener('click',e=>{if(!$('#menu').hidden&&!e.target.closest('#menu,#menuBtn')){$('#menu').hidden=true;$('#menuBtn').setAttribute('aria-expanded','false')}});
/* margin:0 is deliberate: it is what stops the browser adding its own header/footer
   (web address, date, page numbers) to the printed page. */
function doPrint(){pageNote();const t=document.title;document.title=docName($('[data-b=num]').value);
 $('#pg').textContent='@page{size:'+($('#doc').dataset.paper==='letter'?'letter':'A4')+';margin:0}';
 if(rd_('billfold.tip')!=='seen'){wr_('billfold.tip','seen');
  toast('In the print dialog keep Margins = None and untick Headers and footers — that keeps the address and date off the page.',null,null,9000)}
 print();document.title=t}
const pdf=()=>{if(innerWidth<1024)go('preview');setTimeout(doPrint,150)};
addEventListener('afterprint',()=>{const n=$('[data-b=num]'),nx=n.value.replace(/(\d+)(?!.*\d)/,m=>String(+m+1).padStart(m.length,'0'));if(nx!==n.value)toast('Next number: '+nx,()=>{n.value=nx;render()},'Use')});
$('#bPdf').onclick=pdf;$('#aPdf').onclick=doPrint;$('#aPrint').onclick=doPrint;
$('#aShare').onclick=()=>{navigator.share?navigator.share({title:$('#dTitle').textContent+' '+$('[data-b=num]').value,text:'Document from Billfold'}).catch(()=>{}):toast('Sharing isn’t available in this browser. Use Download PDF.')};
/* customise */
const SW=['#163300','#1d4ed8','#b4330a','#6d28d9','#0f766e','#111111'];
$('#sw').innerHTML=SW.map((c,i)=>`<label><input type="radio" name="sw" value="${c}" ${i?'':'checked'} aria-label="Accent ${c}"><span style="background:${c}"></span></label>`).join('');
function accent(c){if(!/^#[0-9a-f]{6}$/i.test(c))return;document.documentElement.style.setProperty('--accent',c);document.documentElement.style.setProperty('--on',onC(c))}
$('#sw').onchange=e=>{$('#hex').value=e.target.value;accent(e.target.value)};
$('#hex').oninput=e=>{let v=e.target.value;if(v[0]!=='#')v='#'+v;accent(v)};
$('#tpl').onchange=e=>{const keep=[...$('#doc').classList].filter(c=>/^h-/.test(c)||c==='tight');$('#doc').className=['doc',e.target.value,...keep].join(' ');fit()};
$('#font').onchange=e=>document.documentElement.style.setProperty('--docfont',e.target.value);
function segs(id,fn){$(id).onclick=e=>{const b=e.target.closest('button');if(!b)return;$$(id+' button').forEach(x=>x.setAttribute('aria-pressed',x===b));fn(b.dataset.v);fit()}}
segs('#pos',v=>$('#doc').dataset.pos=v);segs('#lsz',v=>document.documentElement.style.setProperty('--logo',v));
$('#paper').onchange=e=>{$('#doc').dataset.paper=e.target.value;fit()};
const TG=[['logo','Logo'],['wm','Watermark'],['tight','Tight spacing'],['tax','Tax'],['disc','Discount'],['ship','Shipping'],['due','Due date'],['sig','Signature'],['notes','Notes'],['pay','Payment info'],['links','Payment links']];
$('#tgs').innerHTML=TG.map(([k,l])=>`<label class="tg">${l}<input type="checkbox" role="switch" data-k="${k}" checked></label>`).join('');
/* Tight spacing is a real switch, not one of the hide-<section> ones, so it gets a
   plain class rather than the inverted h-<key> form. */
$('#tgs').onchange=e=>{const k=e.target.dataset.k,on=e.target.checked;
 if(k==='tight')$('#doc').classList.toggle('tight',on);else $('#doc').classList.toggle('h-'+k,!on);fit()};
$('#lblT').oninput=()=>lblTouched=true;
$('#preset').onclick=()=>{if(wr_(BKEY,brand()))toast('Brand preset saved on this device')};
function toast(t,fn,lab,ms){const e=$('#toast');e.textContent=t;if(fn){const b=document.createElement('button');b.textContent=lab||'Undo';b.style.cssText='margin-left:14px;min-height:44px;padding:0 8px;background:none;border:0;color:var(--lime);font-weight:600';b.onclick=()=>{fn();e.hidden=true};e.append(b)}e.hidden=false;clearTimeout(toast.t);toast.t=setTimeout(()=>e.hidden=true,ms||(fn?6000:2600))}
const docName=n=>String(n||'document').replace(/[^\w.-]+/g,'-')||'document';
/* storage, saved list, backup */
const KEY='billfold.docs',BKEY='billfold.brand',DKEY='billfold.current',AKEY='billfold.assets',RD=['st','pm','tp','sw'];
let ready=false,asT=0,asWarned=false;
const wrSilent=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));return true}catch(_){return false}};
/* Autosave the document being edited so a reload, a crash or the OS killing the
   tab never loses work. Debounced; silent on success. */
function autoSave(){if(!ready)return;clearTimeout(asT);asT=setTimeout(()=>{if(!wrSilent(DKEY,{s:snap(),nums,ts:Date.now()})&&!asWarned){asWarned=true;toast('Couldn’t autosave. Browser storage is full — export a backup.')}},400)}
const rd_=k=>{try{return JSON.parse(localStorage.getItem(k))}catch(_){return null}};
const wr_=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));return true}catch(_){toast('Couldn’t save. Browser storage is full or blocked.');return false}};
const store=()=>{const a=rd_(KEY);return Array.isArray(a)?a:[]};
const els=()=>$$('#editor [data-b],#editor input[id]:not([type=file]):not(#sigT),#editor select[id],#sheet input[id]:not([type=file]),#sheet select[id]');
const key=e=>e.dataset.b?'b.'+e.dataset.b:e.id;
const nextN=n=>/\d/.test(n)?n.replace(/(\d+)(?!.*\d)/,m=>String(+m+1).padStart(m.length,'0')):n+'-2';
const okImg=v=>typeof v==='string'&&v.startsWith('data:image/');
/* Images live once, under billfold.assets, keyed by their own content, and a snapshot
   holds the key rather than the bytes: a logo on twelve invoices used to be twelve
   copies of the same base64 string against a ~5MB quota, and the watermark alone could
   fill it. putAsset falls back to the inline data URL if the store cannot be written,
   so losing storage space never loses the image, and load() accepts either form —
   which is also what lets a v1 export (images inline) keep importing. */
const assets=()=>{const a=rd_(AKEY);return a&&typeof a==='object'&&!Array.isArray(a)?a:{}};
const idOf=new Map();
function assetId(u){const c=idOf.get(u);if(c)return c;
 let h=0x811c9dc5;for(let i=0;i<u.length;i++){h^=u.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0}
 const id='a'+u.length.toString(36)+h.toString(36);if(idOf.size<24)idOf.set(u,id);return id}
/* snap() runs on every keystroke, so it must not re-parse a multi-megabyte asset map
   just to discover that the logo is already in it. The ids are kept in memory and
   rebuilt whenever the key is rewritten. */
let known=null;
const knownIds=()=>known||(known=new Set(Object.keys(assets())));
function putAsset(v){const s=typeof v==='string'?v:'';if(!s)return '';
 if(!okImg(s))return s;                       /* already a key, or junk load() rejects */
 const id=assetId(s);
 if(knownIds().has(id))return id;
 const a=assets();if(a[id]){knownIds().add(id);return id}
 a[id]=s;
 if(!wrSilent(AKEY,a))return s;               /* nowhere to put it: keep it inline */
 knownIds().add(id);return id}
const getAsset=v=>{const s=typeof v==='string'?v:'';if(!s)return '';if(okImg(s))return s;
 const a=assets();return okImg(a[s])?a[s]:''};
/* inline → key, in place. Used by every path that writes a snapshot into storage. */
function stash(s){if(!s||typeof s!=='object')return s;
 s.logo=putAsset(s.logo);s.wm=putAsset(s.wm);
 if(s.sig&&typeof s.sig==='object')s.sig.i=putAsset(s.sig.i);
 return s}
const needsStash=s=>!!s&&typeof s==='object'&&(okImg(s.logo)||okImg(s.wm)||!!(s.sig&&okImg(s.sig.i)));
/* Drop images nothing refers to any more. The edited document is included in the
   keep set, and a snapshot taken a moment later re-stashes anything this missed,
   so pruning can never be what makes a logo disappear. */
function pruneAssets(){const keep=new Set(),a=assets();
 const visit=s=>{if(!s||typeof s!=='object')return;
  [s.logo,s.wm,s.sig&&s.sig.i].forEach(v=>{if(typeof v==='string'&&v&&!okImg(v))keep.add(v)})};
 store().forEach(d=>visit(d&&d.s));visit(rd_(BKEY));const c=rd_(DKEY);if(c)visit(c.s);
 let dropped=false;Object.keys(a).forEach(k=>{if(!keep.has(k)){delete a[k];dropped=true}});
 if(dropped){known=new Set(Object.keys(a));wrSilent(AKEY,a)}}
function snap(){const f={},rd={},tg={};els().forEach(e=>f[key(e)]=e.value);RD.forEach(n=>{const c=$(`input[name=${n}]:checked`);rd[n]=c?c.value:''});$$('#tgs input').forEach(i=>tg[i.dataset.k]=i.checked);
 return{mode,f,rd,tg,rows:$$('.row').map(r=>[r.querySelector('.d').value,r.querySelector('.q').value,r.querySelector('.p').value,isLocked(r.closest('.rw'))]),pos:$('#pos [aria-pressed=true]').dataset.v,lsz:$('#lsz [aria-pressed=true]').dataset.v,logo:putAsset($('#logo img')?$('#logo img').src:''),wm:putAsset($('#wm img')?$('#wm img').src:''),sig:{i:putAsset($('#sigI').hidden?'':$('#sigI').src),n:$('#sigN').textContent},nums:{...nums}}}
function load(s){try{
 if(s.mode==='invoice'||s.mode==='receipt')setMode(s.mode);
 const rd=s.rd||{},f=s.f||{};
 RD.forEach(n=>{if(!rd[n])return;const r=$(`input[name=${n}][value="${rd[n]}"]`);if(r){r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}))}});
 els().forEach(e=>{const v=f[key(e)];if(v==null)return;e.value=String(v);e.dispatchEvent(new Event(e.tagName==='SELECT'?'change':'input',{bubbles:true}))});
 if(s.tg)$$('#tgs input').forEach(i=>{i.checked=s.tg[i.dataset.k]!==false;i.dispatchEvent(new Event('change',{bubbles:true}))});
 if(Array.isArray(s.rows))$('#rows').innerHTML=s.rows.map(r=>rowT(esc(r[0]),esc(r[1]),esc(r[2]),r[3]===true)).join('');syncLockAll();
 if(typeof s.logo==='string'){const lg=$('#logo'),src=getAsset(s.logo);lg.innerHTML=src?`<img alt="" src="${esc(src)}">`:''}
 if(typeof s.wm==='string'){const w=$('#wm'),src=getAsset(s.wm);w.innerHTML=src?`<img alt="" src="${esc(src)}">`:''}
 if(s.sig){const im=getAsset(s.sig.i),n=String(s.sig.n||'');if(im)$('#sigI').src=im;else $('#sigI').removeAttribute('src');$('#sigI').hidden=!im;$('#sigN').textContent=im?'':n;$('#sigT').value=im?'':n;cx.clearRect(0,0,cv.width,cv.height)}
 if(s.pos)$(`#pos [data-v="${s.pos}"]`).click();
 if(s.lsz)$(`#lsz [data-v="${s.lsz}"]`).click();
  if(s.nums&&typeof s.nums==='object')Object.assign(nums,s.nums);
 if(s.mode==='invoice'||s.mode==='receipt'){const n0=s.f&&s.f['b.num'];if(typeof n0==='string'&&n0)nums[s.mode]=n0}
 lblTouched=!!(s.f&&typeof s.f.lblT==='string'&&s.f.lblT&&s.f.lblT!==(s.mode==='receipt'?'Receipt':'Invoice'));
 render();return true}catch(_){toast('That data couldn’t be read.');return false}}
const BK=['b.from','b.fromAddr','b.fromMail','b.fromTel','b.taxId','lblT','cur','ccode','csym','cpos','hex','font','paper','dfmt','nfmt','wmOp','wmSz','wmPos'];
function brand(){const s=snap(),f={};BK.forEach(k=>{f[k]=s.f[k]});return{f,rd:{tp:s.rd.tp,sw:s.rd.sw},tg:s.tg,pos:s.pos,lsz:s.lsz,logo:s.logo,wm:s.wm}}
function saveCur(){const s=snap(),a=store(),n=s.f['b.num'],i=a.findIndex(x=>x.n===n&&x.s&&x.s.mode===s.mode);
 const rec={id:i>=0?a[i].id:Date.now().toString(36),n,c:s.f['b.to'],ts:money(lastTot),d:s.f.d1,k:s.mode==='receipt'?'Receipt':(s.rd.st||'Draft'),s};
 if(i>=0)a[i]=rec;else a.unshift(rec);if(wr_(KEY,a)){pruneAssets();list();toast(i>=0?'Updated '+n:'Saved '+n+' on this device')}}
function saveFile(name,data){
 const u=URL.createObjectURL(new Blob([data],{type:'application/json'})),a=document.createElement('a');
 a.href=u;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),1000)}
/* An export has to stand on its own on another device, so image keys are expanded
   back into the data URLs they point at. That also keeps the file readable by older
   copies of the app, which only know the inline form. */
const inline=s=>{const c=JSON.parse(JSON.stringify(s));
 c.logo=getAsset(c.logo);c.wm=getAsset(c.wm);if(c.sig)c.sig.i=getAsset(c.sig.i);return c};
const pack=docs=>{const b=rd_(BKEY);return JSON.stringify({app:'billfold',version:2,
 exported:new Date().toISOString(),brand:b?inline(b):null,
 docs:docs.map(d=>Object.assign({},d,{s:inline(d.s)}))},null,1)};
const okDoc=d=>!!d&&typeof d==='object'&&d.s&&typeof d.s==='object'&&Array.isArray(d.s.rows)&&(d.s.mode==='invoice'||d.s.mode==='receipt');
function exportOne(i){const s=store()[i];if(!s)return;
 saveFile('billfold-'+docName(s.n)+'.json',pack([s]));toast('Exported '+s.n)}
function exportAll(){const a=store();if(!a.length)return toast('There is nothing to export yet.');
 saveFile('billfold-backup-'+new Date().toISOString().slice(0,10)+'.json',pack(a));
 toast('Exported '+a.length+' document'+(a.length>1?'s':''))}
function list(){const a=store();
 $('#list').innerHTML=a.length?a.map((s,i)=>`<div class="li"><b>${esc(s.n)}</b><span class="am">${esc(s.ts)}</span><small>${esc(s.c)} · ${esc(fd(s.d))}</small><small style="text-align:right">${esc(s.k)}</small><div class="ac"><button class="btn t s" data-a="exp" data-i="${i}">Export</button><button class="btn t s" data-a="dup" data-i="${i}">Duplicate</button><button class="btn t s" data-a="edit" data-i="${i}">Edit</button><button class="btn o s" data-a="del" data-i="${i}">Delete</button></div></div>`).join(''):'<p class="empty">Nothing saved yet. Use “Save current document” to keep a copy on this device.</p>';
 const eb=$('#exp');if(eb)eb.textContent=a.length?'Export all ('+a.length+') as JSON':'Export all as JSON'}
$('#list').onclick=e=>{const b=e.target.closest('button');if(!b)return;const a=store(),i=+b.dataset.i,s=a[i];if(!s)return;
 if(b.dataset.a==='edit'){if(load(s.s))go('edit')}
 else if(b.dataset.a==='exp'){exportOne(i)}
 else if(b.dataset.a==='dup'){const c=JSON.parse(JSON.stringify(s));let nx=nextN(s.n);while(a.some(x=>x.n===nx&&x.s.mode===s.s.mode))nx=nextN(nx);c.n=nx;c.s.f['b.num']=nx;c.id=Date.now().toString(36);a.splice(i+1,0,c);if(wr_(KEY,a)){list();toast('Duplicated as '+nx)}}
 else{a.splice(i,1);if(wr_(KEY,a)){pruneAssets();list();toast('Deleted '+s.n,()=>{const b2=store();b2.splice(Math.min(i,b2.length),0,s);wr_(KEY,b2);list()})}}};
$('#exp').onclick=exportAll;$('#imp').onclick=()=>$('#impIn').click();
/* Import takes a full backup, a single exported document, or a bare array.

   A merge is not obviously destructive, which is exactly why it needs asking: a file
   whose document ids match yours replaces those documents, and a backup carries a
   brand preset that would quietly take over your business name, address, currency and
   logo. Neither is visible afterwards — the imported values simply look like yours.
   So: if the file would overwrite anything, say what, and let the answer apply to the
   whole file. Nothing is written until it is answered. */
const recOf=(d,i)=>({id:String(d.id||Date.now().toString(36)+i).slice(0,24),n:String(d.n||'').slice(0,60),c:String(d.c||'').slice(0,120),ts:String(d.ts||'').slice(0,30),d:String(d.d||'').slice(0,10),k:String(d.k||'').slice(0,20),s:d.s});
let pendingImport=null;
async function importFile(f){
 if(!f)return;if(f.size>8e6)return toast('That file is too large.');
 let o;try{o=JSON.parse(await f.text())}catch(_){return toast('That isn’t a Billfold backup file.')}
 const docsIn=Array.isArray(o)?o:Array.isArray(o&&o.docs)?o.docs:okDoc(o)?[o]:null;
 if(!docsIn)return toast('That isn’t a Billfold backup file.');
 const recs=docsIn.filter(okDoc).map(recOf);
 if(!recs.length)return toast('No documents found in that file.');
 const brand=o&&typeof o.brand==='object'&&o.brand?o.brand:null;
 const ids=new Set(store().map(x=>x.id));
 const clash=recs.filter(r=>ids.has(r.id)).length;
 /* taking on a file's brand when you have none is a restore, not an overwrite */
 const brandNow=rd_(BKEY);
 const brandChanges=!!brand&&!!brandNow&&JSON.stringify(brand)!==JSON.stringify(brandNow);
 if(clash||brandChanges)return askImport(recs,brand,clash,brandChanges);
 applyImport(recs,null)}
function applyImport(recs,brand){
 /* the file carries inline images (v1 and v2 both do), so stash them before they
   reach storage or importing a backup would reintroduce the duplication */
 recs.forEach(r=>stash(r.s));if(brand)stash(brand);
 const a=store();let added=0,replaced=0;
 recs.forEach(r=>{const i=a.findIndex(x=>x.id===r.id);if(i>=0){a[i]=r;replaced++}else{a.push(r);added++}});
 if(!wr_(KEY,a))return;
 if(brand)wr_(BKEY,brand);
 pruneAssets();list();
 const bits=[];if(added)bits.push(added+' new');if(replaced)bits.push(replaced+' replaced');
 toast(`Imported ${recs.length} document${recs.length>1?'s':''}${bits.length?' — '+bits.join(', '):''}`)}
function askImport(recs,brand,clash,brandChanges){
 const why=[];
 if(clash)why.push(`${clash} saved document${clash>1?'s have':' has'} the same ID and will be replaced`);
 if(brandChanges)why.push('your brand preset — business details, logo, colours and labels — will be replaced by the one in the file');
 const tail=why.length>1?'Both':'This';
 $('#impD').textContent=`This file holds ${recs.length} document${recs.length>1?'s':''}. ${why.join(', and ').replace(/^./,c=>c.toUpperCase())}. ${tail} can be undone only from a backup of your own.`;
 pendingImport={recs,brand};
 $('#impScrim').hidden=false;$('#impBox').hidden=false;$('#impNo').focus()}
function closeImp(){$('#impScrim').hidden=true;$('#impBox').hidden=true;pendingImport=null;
 const back=$('#imp').offsetParent!==null?$('#imp'):$('#menuBtn');back.focus()}
$('#impNo').onclick=closeImp;$('#impScrim').onclick=closeImp;
$('#impYes').onclick=()=>{const p=pendingImport;closeImp();if(p)applyImport(p.recs,p.brand)};
$('#impIn').onchange=e=>{const f=e.target.files[0];e.target.value='';importFile(f)};
{const sv=$('#saved');
 sv.addEventListener('dragover',e=>{if(!e.dataTransfer||!e.dataTransfer.types.includes('Files'))return;e.preventDefault();sv.classList.add('drop')});
 sv.addEventListener('dragleave',()=>sv.classList.remove('drop'));
 sv.addEventListener('drop',e=>{e.preventDefault();sv.classList.remove('drop');importFile(e.dataTransfer.files&&e.dataTransfer.files[0])})}
$('#saveCur').onclick=saveCur;$('#menuSave').onclick=()=>{$('#menu').hidden=true;saveCur()};
/* Clear all data. Two taps, because there is no server and therefore no copy to
   restore from. ready=false first so the debounced autosave cannot write the
   document back on its way out, then every Billfold key is removed. */
/* One dialog, opened from the menu and from the saved view. A privacy control
   nobody can find is not a privacy control, and the menu is where you look. */
function openClr(){$('#menu').hidden=true;$('#menuBtn').setAttribute('aria-expanded','false');
 $('#clrScrim').hidden=false;$('#clrBox').hidden=false;$('#clrNo').focus()}
function closeClr(){$('#clrScrim').hidden=true;$('#clrBox').hidden=true;
 const back=$('#clr').offsetParent!==null?$('#clr'):$('#menuBtn');back.focus()}
$('#clr').onclick=$('#menuClear').onclick=openClr;
$('#clrNo').onclick=closeClr;$('#clrScrim').onclick=closeClr;
$('#clrYes').onclick=()=>{
 ready=false;clearTimeout(asT);
 [KEY,BKEY,DKEY,AKEY,'billfold.tip','billfold.install'].forEach(k=>{try{localStorage.removeItem(k)}catch(_){}});
 known=null;
 toast('Everything cleared from this device.');
 setTimeout(()=>location.reload(),600)};
$('#cur').addEventListener('change',()=>{$('#ccBox').hidden=$('#cur').value!=='CUSTOM'});
/* install prompt and offline shell */
let deferredPrompt=null;
const isStandalone=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
const hideInstall=()=>{$('#install').hidden=true};
const showInstall=()=>{if(!isStandalone()&&rd_('billfold.install')!=='dismissed')$('#install').hidden=false};
addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredPrompt=e;showInstall()});
addEventListener('appinstalled',()=>{deferredPrompt=null;hideInstall();toast('Installed. Billfold now opens from your home screen.')});
async function install(){
 $('#menu').hidden=true;$('#menuBtn').setAttribute('aria-expanded','false');
 if(isStandalone())return toast('Billfold is already installed on this device.');
 if(!deferredPrompt)return toast('Use your browser’s “Add to Home Screen” to install Billfold.');
 deferredPrompt.prompt();
 const{outcome}=await deferredPrompt.userChoice;
 deferredPrompt=null;
 toast(outcome==='accepted'?'Installing Billfold…':'Install cancelled.');
}
$('#instBtn').onclick=$('#menuInstall').onclick=install;
$('#instX').onclick=()=>{hideInstall();wr_('billfold.install','dismissed')};
if(isStandalone())hideInstall();
if('serviceWorker'in navigator&&location.protocol!=='file:'){
 navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready)
  .then(()=>{$('#offPill').textContent='Offline ready'})
  .catch(()=>{$('#offPill').textContent='Online only'});
}else $('#offPill').textContent='Online only';
addEventListener('resize',()=>{fit();sizeCv()});
document.fonts&&document.fonts.ready.then(()=>{fit();fitSig()});
/* Move any images still stored inline into the asset key before the first load, so
   an existing device gets the saving on its next visit without doing anything. */
function migrateAssets(){
 const docs=rd_(KEY);let dirty=false;
 if(Array.isArray(docs))docs.forEach(d=>{if(needsStash(d&&d.s)){stash(d.s);dirty=true}});
 if(dirty)wrSilent(KEY,docs);
 const b=rd_(BKEY);if(needsStash(b)){stash(b);wrSilent(BKEY,b)}
 const c=rd_(DKEY);if(c&&needsStash(c.s)){stash(c.s);wrSilent(DKEY,c)}
 if(dirty)pruneAssets()}
migrateAssets();
{const cur=rd_(DKEY);if(!(cur&&cur.s&&typeof cur.s==='object'&&load(cur.s))){const b=rd_(BKEY);if(b&&typeof b==='object')load(b)}}
list();render();ready=true;
syncLockAll();
