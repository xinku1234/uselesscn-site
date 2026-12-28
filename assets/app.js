function escapeHtml(str){
  return String(str??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}
function safeUrl(url){
  try{
    const u=new URL(String(url||''),window.location.href);
    return (u.protocol==='http:'||u.protocol==='https:')?u.href:'#';
  }catch(e){
    return '#';
  }
}
async function loadJSON(path){
  const r=await fetch(path);
  if(!r.ok)throw new Error(path);
  return r.json();
}
function aliveSites(sites){
  const good=sites.filter(s=>s.status!=='dead'&&s.status!=='blocked');
  return good.length?good:sites;
}
function randomItem(items){return items[Math.floor(Math.random()*items.length)]}
function openExternal(url){
  const target=safeUrl(url);
  if(target==='#'){
    toast('Invalid link.');
    return;
  }
  // Keep UselessCN itself open. Some browsers were both opening a new tab
  // and navigating this page when we used same-tab fallback logic.
  const w=window.open(target,'_blank','noopener,noreferrer');
  if(w){
    try{w.opener=null}catch(e){}
    toast('Opened in a new tab.');
    return;
  }
  toast('Popup blocked. Please allow popups for this site and try again.');
}
let toastTimer=null;
function toast(msg){
  let el=document.querySelector('.toast');
  if(!el){el=document.createElement('div');el.className='toast';document.body.appendChild(el)}
  el.textContent=msg;
  el.classList.add('show');
  if(toastTimer)clearTimeout(toastTimer);
  toastTimer=setTimeout(()=>el.classList.remove('show'),2200);
}
function statusLabel(status){return status==='alive'?'Live':status==='dead'?'Needs review':status==='blocked'?'Bot-blocked':'Check'}
function siteCard(s){
  const title=escapeHtml(s.title);
  const desc=escapeHtml(s.description||'');
  const cat=escapeHtml(s.category||'Uncategorized');
  const tags=(s.tags||[]).slice(0,2).map(t=>`<span class="tag">#${escapeHtml(t)}</span>`).join('');
  const status=escapeHtml(statusLabel(s.status));
  const href=escapeHtml(safeUrl(s.url));
  return `<article class="site-card"><h3>${title}</h3><p>${desc}</p><div><span class="tag">${cat}</span>${tags}</div><div class="status">Status: ${status} · <a href="${href}" target="_blank" rel="noopener noreferrer">Open in new tab</a></div></article>`;
}
async function initHome(){
  try{
    const sites=await loadJSON('data/sites.json');
    if(!Array.isArray(sites)||!sites.length)return;
    let meta={};try{meta=await loadJSON('data/meta.json')}catch(e){}
    const count=document.querySelector('#count');
    if(count)count.textContent=sites.length;
    const pick=sites.find(s=>s.id===meta.today_pick)||randomItem(aliveSites(sites));
    const daily=document.querySelector('#daily');
    if(daily&&pick)daily.innerHTML=`Today's pick: <strong>${escapeHtml(pick.title)}</strong>`;
    const go=document.querySelector('#go');
    if(go){
      go.addEventListener('click',e=>{
        e.preventDefault();
        e.stopPropagation();
        const s=randomItem(aliveSites(sites));
        if(!s)return;
        go.textContent='OPENING…';
        openExternal(s.url);
        setTimeout(()=>{go.textContent='PLEASE'},650);
      });
    }
    document.querySelector('#dailyGo')?.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();if(pick)openExternal(pick.url)});
  }catch(e){
    console.error('Failed to initialize home:',e);
    toast('Could not load websites right now.');
  }
}
async function initSites(){
  const grid=document.querySelector('#sitesGrid');
  if(!grid)return;
  const filter=document.querySelector('#filter');
  try{
    const sites=await loadJSON('data/sites.json');
    function render(q=''){
      const lower=q.trim().toLowerCase();
      const list=sites.filter(s=>!lower||[s.title,s.description,s.category,...(s.tags||[])].join(' ').toLowerCase().includes(lower));
      grid.innerHTML=list.map(siteCard).join('')||'<p class="hint">No matching useless websites found.</p>';
    }
    const params=new URLSearchParams(window.location.search);
    const initialQ=params.get('q')||'';
    if(filter){
      filter.value=initialQ;
      filter.addEventListener('input',e=>render(e.target.value));
    }
    render(initialQ);
  }catch(e){
    console.error('Failed to initialize sites directory:',e);
    grid.innerHTML='<p class="hint">Could not load websites right now. Please try again later.</p>';
  }
}
function initSubmit(){
  const form=document.querySelector('#submitForm');
  form?.addEventListener('submit',e=>{
    e.preventDefault();
    const data=new FormData(form);
    const subject=encodeURIComponent('UselessCN submission: '+data.get('title'));
    const body=encodeURIComponent(`Website name: ${data.get('title')}
URL: ${data.get('url')}
Category: ${data.get('category')}
Reason: ${data.get('reason')}`);
    location.href=`mailto:xie565699861@gmail.com?subject=${subject}&body=${body}`;
    toast('Opening your email app…');
  })
}
