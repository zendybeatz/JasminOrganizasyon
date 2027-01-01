const nav=document.querySelector('.nav');
const toggle=document.querySelector('.menu-toggle');
toggle?.addEventListener('click',()=>{const open=nav.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));toggle.textContent=open?'×':'☰'});
nav?.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');toggle.textContent='☰'}));
document.querySelectorAll('[data-filter]').forEach(button=>button.addEventListener('click',()=>{
 document.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
 document.querySelectorAll('[data-category]').forEach(item=>item.hidden=button.dataset.filter!=='all'&&item.dataset.category!==button.dataset.filter);
}));
const box=document.getElementById('lightbox');
document.querySelectorAll('[data-photo]').forEach(button=>button.addEventListener('click',()=>{if(!box)return;const img=box.querySelector('img');img.src=button.dataset.photo;img.alt=button.dataset.caption;box.querySelector('p').textContent=button.dataset.caption;box.showModal()}));
box?.querySelector('button')?.addEventListener('click',()=>box.close());
box?.addEventListener('click',e=>{if(e.target===box)box.close()});
const dateInput=document.querySelector('input[type=date]');
if(dateInput){const d=new Date();dateInput.min=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
document.getElementById('quote-form')?.addEventListener('submit',event=>{
 event.preventDefault();const data=new FormData(event.currentTarget);
 const msg=['Merhaba Jasmin Organizasyon, teklif almak istiyorum.','Organizasyon: '+data.get('service'),'Tarih: '+(data.get('date')||'Henüz belli değil'),'İlçe: '+data.get('district'),'Detaylar: '+(data.get('notes')||'Belirtilmedi')].join('\n');
 window.location.href='https://wa.me/905346092279?text='+encodeURIComponent(msg);
});
