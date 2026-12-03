(function(){var h=document.documentElement,b=document.getElementById('lang');
function set(l){h.dataset.lang=l;h.lang=l;b.textContent=l==='ko'?'EN':'KO';try{localStorage.setItem('oa_lang',l)}catch(e){}}
var s=null;try{s=localStorage.getItem('oa_lang')}catch(e){}
set(s||((navigator.language||'ko').toLowerCase().indexOf('ko')===0?'ko':'en'));
b.addEventListener('click',function(){set(h.dataset.lang==='ko'?'en':'ko')});
var lb=document.getElementById('lb'),li=lb.querySelector('img'),last=null;
function close(){lb.hidden=true;li.removeAttribute('src');if(last)last.focus()}
document.addEventListener('click',function(e){var p=e.target.closest('.ps');if(p){last=p;li.src='assets/v28/p/'+p.dataset.p+'.webp';li.alt='OASEED poster '+p.dataset.p;lb.hidden=false;document.getElementById('lbx').focus()}else if(e.target===lb||e.target.id==='lbx')close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden)close()});
var els=document.querySelectorAll('.note,.pd,.cd,.sc,.z5 li,.news li,h2');
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}})},{threshold:.12});els.forEach(function(el){el.classList.add('rv');io.observe(el)})}
})();
