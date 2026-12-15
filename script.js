(()=>{
const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
// boot sequence: once per browser session, home page only
(()=>{
  if(rm||!document.body.classList.contains('p-home')||sessionStorage.getItem('booted'))return;
  sessionStorage.setItem('booted','1');
  const b=document.createElement('div');b.id='boot';document.body.appendChild(b);
  const L=['<span class="dim">AZIZ-OS v1.0 // secure terminal</span>','initializing kernel ........ <span class="ok">[ OK ]</span>','mounting /projects ......... <span class="ok">[ OK ]</span>','loading pimo, mantle, kuwaitarchive ... <span class="ok">[ OK ]</span>','establishing connection .... <span class="ok">[ OK ]</span>','','<span class="ok">ACCESS GRANTED</span>'];
  let i=0;const step=()=>{if(i<L.length){b.innerHTML+=L[i++]+'\n';setTimeout(step,i>5?120:90)}else setTimeout(()=>{b.classList.add('out');setTimeout(()=>b.remove(),400)},250)};
  step();
})();
const booting=!!document.getElementById('boot');
// typewriter for the main heading
document.querySelectorAll('[data-type]').forEach(el=>{
  if(rm)return;
  const t=el.textContent;el.textContent='';el.classList.add('typing');let i=0;
  const tick=()=>{el.textContent=t.slice(0,++i);i<t.length?setTimeout(tick,38):setTimeout(()=>el.classList.remove('typing'),1500)};
  setTimeout(tick,booting?1250:250);
});
// reveal on scroll
const els=document.querySelectorAll('.card,.shots img,.gal img,.wide,main h2,main h3,main section img');
els.forEach(e=>e.classList.add('rv'));
if(rm||!('IntersectionObserver'in window)){els.forEach(e=>e.classList.add('in'));return}
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){const t=x.target;t.classList.add('in');io.unobserve(t);setTimeout(()=>{t.style.transitionDelay='';t.classList.remove('rv')},900)}}),{threshold:.12});
els.forEach((e,i)=>{e.style.transitionDelay=(i%4)*70+'ms';io.observe(e)});
})();
