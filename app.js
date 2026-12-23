let EV=[],evReady=false;
/* Event photos are listed, in order, in photos/events.json (edited with Pages CMS, see .pages.yml).
   Entries are paths like "/photos/events/a.jpg"; they are made relative so the site works under /portfolio/. */
const evSrc=p=>{p=String(p);const k=p.lastIndexOf('photos/events/');return encodeURI(k>=0?p.slice(k):p.replace(/^\/+/,''))};
/* The grid shows small previews (photos/thumbs/events/, made by tools/make-thumbs.py); the lightbox loads the full photo. */
const evThumb=p=>evSrc(p).replace(/^photos\/events\//,'photos/thumbs/events/');
const $=s=>document.querySelector(s);
document.addEventListener('error',e=>{const i=e.target;if(i&&i.tagName==='IMG'&&i.dataset.full&&i.getAttribute('src')!==i.dataset.full)i.src=i.dataset.full},true);
function view(){
 const tiles=EV.length?EV.map((f,i)=>`<div class="tile has"><button class="cov" data-open="${i}" aria-label="Open photo ${i+1}"><img src="${evThumb(f)}" data-full="${evSrc(f)}" alt="Event photo ${i+1}" loading="lazy"></button></div>`).join('')
  :!evReady?'':Array.from({length:9},(_,i)=>`<div class="tile ph" style="--h:${(i*47+200)%360}"><span class="t">Event photo</span></div>`).join('');
 $('#v').innerHTML=`<h1 class="pt">Events</h1><div class="grid ev">${tiles}</div>`;
}
/* discourage saving photos (right-click, drag, long-press) */
document.addEventListener('contextmenu',e=>{if(e.target.tagName==='IMG'||e.target.closest('.cov'))e.preventDefault()});
document.addEventListener('dragstart',e=>{if(e.target.tagName==='IMG')e.preventDefault()});
/* lightbox */
let lbI=-1;const L=$('#lb');
function lb(i){if(i<0&&lbI<0||!EV.length){L.hidden=true;lbI=-1;return}lbI=(i+EV.length)%EV.length;L.hidden=false;const im=L.querySelector('img'),full=evSrc(EV[lbI]),n=lbI;im.src=evThumb(EV[lbI]);
 const f=new Image();f.onload=()=>{if(lbI===n)im.src=full};f.src=full;
 [lbI+1,lbI-1].forEach(j=>{new Image().src=evSrc(EV[(j+EV.length)%EV.length])})}
document.addEventListener('click',e=>{const o=e.target.closest('[data-open]');if(o)lb(+o.dataset.open)});
L.addEventListener('click',e=>{const a=e.target.closest('[data-lb]');if(!a){if(e.target.tagName!=='IMG'){L.hidden=true;lbI=-1}return}
 if(a.dataset.lb==='x'){L.hidden=true;lbI=-1}else lb(lbI+(a.dataset.lb==='n'?1:-1))});
document.addEventListener('keydown',e=>{if(lbI<0)return;if(e.key==='Escape'){L.hidden=true;lbI=-1}else if(e.key==='ArrowRight')lb(lbI+1);else if(e.key==='ArrowLeft')lb(lbI-1)});
view();
fetch('photos/events.json',{cache:'no-cache'}).then(r=>r.json()).then(j=>{EV=(j.photos||[]).filter(Boolean)}).catch(()=>{}).then(()=>{evReady=true;view()});
