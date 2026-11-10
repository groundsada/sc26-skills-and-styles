(()=>{
const PEOPLE = (window.__PEOPLE||[]);
const CSS = `.userbtn{visibility:hidden!important}.chat-list{visibility:hidden!important}.chat-model{visibility:hidden!important}.sitehost{visibility:hidden!important}`;
const EMAIL=/[\w.+-]+@[\w-]+(\.[\w-]+)+/g;
let queued=false;
function scrub(){
  queued=false;
  if(!document.body)return;
  if(!document.getElementById('redact-css')){const s=document.createElement('style');s.id='redact-css';s.textContent=CSS;document.head.appendChild(s);}
  document.querySelectorAll('table').forEach(t=>{
    const head=t.querySelector('thead tr')||t.querySelector('tr'); if(!head)return;
    [...head.children].forEach((th,i)=>{ if(/owner|contact|admin|e-?mail|people|person/i.test(th.textContent)){
      t.querySelectorAll('tr').forEach(tr=>{const c=tr.children[i]; if(c&&c.style.visibility!=='hidden')c.style.visibility='hidden';});}});
  });
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
  while((n=w.nextNode())){let v=n.nodeValue,o=v;
    if(EMAIL.test(v)){v=v.replace(EMAIL,'(redacted)');}
    for(const p of PEOPLE){ if(v.includes(p)) v=v.split(p).join('a site admin'); }
    if(v!==o)n.nodeValue=v;}
}
function q(){ if(!queued){queued=true;setTimeout(scrub,0);} }
new MutationObserver(q).observe(document,{subtree:true,childList:true,characterData:true});
document.addEventListener('DOMContentLoaded',q);
})();
