(function(){var AP=document.documentElement.lang==='en'?'../':'';
var lb=document.getElementById('lb'),li=lb.querySelector('img'),last=null;
function close(){lb.hidden=true;li.removeAttribute('src');if(last)last.focus()}
document.addEventListener('click',function(e){var p=e.target.closest('.ps');if(p){last=p;li.src=AP+'assets/v28/p/'+p.dataset.p+'.webp';li.alt='OASEED poster '+p.dataset.p;lb.hidden=false;document.getElementById('lbx').focus()}else if(e.target===lb||e.target.id==='lbx')close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden)close()});
var els=document.querySelectorAll('.note,.pd,.cd,.sc,.z5 li,.news li,h2');
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}})},{threshold:.12});els.forEach(function(el){el.classList.add('rv');io.observe(el)})}
})();
