'use strict';
document.documentElement.classList.add('js');
const menu = document.querySelector('.menu-button');
const nav = document.querySelector('.nav');
menu?.addEventListener('click', () => { const open = menu.getAttribute('aria-expanded') !== 'true'; menu.setAttribute('aria-expanded', String(open)); nav.classList.toggle('open', open); });
document.addEventListener('keydown', e => { if(e.key === 'Escape' && nav?.classList.contains('open')) {nav.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.focus();} });
const search = document.querySelector('[data-search]');
const items = [...document.querySelectorAll('[data-item]')];
const filter = document.querySelector('[data-select]');
let category = 'all';
function applyFilters() {
 const query = (search?.value || '').toLocaleLowerCase().trim(); let count=0;
 for(const item of items) { const match=(!query || item.dataset.searchText.includes(query)) && (category==='all' || item.dataset.category===category) && (!filter || !filter.value || item.dataset.state===filter.value); item.hidden=!match; if(match)count++; }
 const status=document.querySelector('[data-count]');if(status)status.textContent=`${count} of ${items.length} ${document.body.dataset.itemName || 'results'}`;
 const empty=document.querySelector('[data-empty]');if(empty)empty.hidden=count!==0;
}
search?.addEventListener('input',applyFilters);filter?.addEventListener('change',applyFilters);
for(const button of document.querySelectorAll('[data-filter]')) button.addEventListener('click',()=>{category=button.dataset.filter;document.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));applyFilters();});
if(items.length)applyFilters();
for(const button of document.querySelectorAll('[data-copy]'))button.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(button.dataset.copy);button.textContent='Copied';const live=document.querySelector('[data-copy-status]');if(live)live.textContent='SHA-256 copied';setTimeout(()=>button.textContent='Copy hash',1800);}catch{button.textContent='Select hash above';}});
const progress=document.querySelector('.reading-progress');if(progress){const update=()=>{const total=document.documentElement.scrollHeight-innerHeight;progress.style.width=`${total>0?Math.min(100,100*scrollY/total):100}%`;};addEventListener('scroll',update,{passive:true});addEventListener('resize',update);update();}
