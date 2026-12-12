document.addEventListener('DOMContentLoaded',()=>{
  const b=document.querySelector('.burger'),l=document.querySelector('.links');
  if(b) b.addEventListener('click',()=>l.classList.toggle('open'));
  const page=document.body.dataset.page;
  document.querySelectorAll('.links a').forEach(a=>{if(a.dataset.page===page)a.classList.add('active')});
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
  const y=document.getElementById('y'); if(y) y.textContent=new Date().getFullYear();
});
document.addEventListener('DOMContentLoaded',()=>{
  const fine=window.matchMedia('(pointer:fine)').matches && !window.matchMedia('(prefers-reduced-motion:reduce)').matches;
  const scene=document.querySelector('.scene');
  if(scene&&fine){window.addEventListener('mousemove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;scene.style.transform=`rotateY(${x*18}deg) rotateX(${-y*14}deg)`})}
  document.querySelectorAll('.card').forEach(c=>{
    c.classList.add('tilt');
    c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
      c.style.setProperty('--mx',x*100+'%');c.style.setProperty('--my',y*100+'%');
      if(fine)c.style.transform=`perspective(900px) rotateY(${(x-.5)*10}deg) rotateX(${(.5-y)*10}deg) translateY(-6px)`});
    c.addEventListener('mouseleave',()=>{c.style.transform=''});
  });
});
