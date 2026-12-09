/* Perilaku top bar bersama. Markup header & footer ditulis statis dari partials/ (scripts/apply_shell.py). */
(function(){
'use strict';
var shell=document.querySelector('.universal-shell');if(!shell)return;
var burger=shell.querySelector('.burger'),menu=shell.querySelector('.mobile-menu');
if(burger&&menu){
 var setOpen=function(open){menu.classList.toggle('open',open);burger.setAttribute('aria-expanded',String(open));burger.setAttribute('aria-label',open?'Tutup menu':'Buka menu')};
 burger.addEventListener('click',function(){setOpen(burger.getAttribute('aria-expanded')!=='true')});
 menu.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){setOpen(false)})});
 document.addEventListener('keydown',function(e){if(e.key==='Escape')setOpen(false)});
}
// dropdown menu atas di perangkat sentuh tanpa hover (tablet): ketukan pertama membuka, ketukan kedua membuka halamannya
var phone=matchMedia('(max-width:1000px)');
var dds=shell.querySelectorAll('.nav-dd');
var closeAll=function(except){dds.forEach(function(o){if(o!==except){o.classList.remove('open');var t=o.querySelector('button.nav-dd-top');if(t)t.setAttribute('aria-expanded','false')}})};
// dropdown: hover/fokus membuka lewat CSS. Tombol "Lainnya" membuka lewat klik/Enter/Spasi; di layar sentuh ketukan pertama pada Layanan/Tentang membuka menu, ketukan kedua membuka halamannya.
// Di HP (<=768px) tidak ada dropdown: semua tab ada di baris yang bisa digeser, jadi tautan langsung membuka halaman.
dds.forEach(function(dd){var top=dd.querySelector('.nav-dd-top'),isBtn=top.tagName==='BUTTON';
 top.addEventListener('click',function(e){
  if(phone.matches)return;
  if(isBtn){var open=!dd.classList.contains('open');closeAll(dd);dd.classList.toggle('open',open);top.setAttribute('aria-expanded',String(open));return}
  if(!matchMedia('(hover:hover)').matches&&!dd.classList.contains('open')){e.preventDefault();closeAll(dd);dd.classList.add('open')}
 });
});
document.addEventListener('click',function(e){if(!e.target.closest('.nav-dd'))closeAll()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeAll();var f=document.activeElement;if(f&&f.blur&&shell.contains(f)&&f.closest('.nav-dd-menu'))f.closest('.nav-dd').querySelector('.nav-dd-top').focus()}});
var onScroll=function(){shell.classList.toggle('stuck',window.scrollY>12)};
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
})();
