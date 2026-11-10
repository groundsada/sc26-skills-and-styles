// Reopen a stored chat (matched by title text) in a tall viewport and capture the whole answer as one still,
// plus the y offsets of key paragraphs (for scripted pans).  node tallq.js <name> "<chat title text>" "Para start" ...
const {open}=require('./probe.js');const fs=require('fs');
const [,,name,match,...keys]=process.argv;
(async()=>{const {b,ctx,HOST}=await open(3);const p=await ctx.newPage();
await p.setViewportSize({width:1920,height:3600});
await p.goto(HOST+(process.env.ASK_PATH||'/ask'),{waitUntil:'load',timeout:120000});await p.waitForTimeout(3000);
const n=await p.evaluate(m=>[...document.querySelectorAll('.chat-item a')].findIndex(a=>a.textContent.includes(m)),match);
await p.evaluate(n=>document.querySelectorAll('.chat-item a')[n].click(),n);await p.waitForTimeout(7000);
const info=await p.evaluate(keys=>{const t=document.querySelector('#thread');t.scrollTop=0;const r=t.getBoundingClientRect();const c=[...t.children].find(k=>k.offsetHeight>100);const cr=c.getBoundingClientRect();
  const ys={};for(const k of keys){const el=[...t.querySelectorAll('p,li,h1,h2,h3,h4,div,table')].filter(e=>e.children.length<20&&e.innerText&&e.innerText.trim().startsWith(k));if(el.length){const e=el[el.length-1].getBoundingClientRect();ys[k]=[e.top-r.top,e.bottom-r.top];}}
  return {x:r.left,y:r.top,w:r.width,h:Math.min(r.height,cr.height+40),ys};},keys);
await p.screenshot({path:`tall_${name}.png`,clip:{x:info.x,y:info.y,width:info.w,height:info.h}});
console.log(JSON.stringify(info));await b.close();})();
