// Record a real assistant session frame by frame: types the question, screenshots until the thread stops changing.
// node record_ask.js <name> "<question>" <dpr>  -> ask_<name>/f####.png, index.json (tags idle/type/typed/stream/done), answer.txt
// Selectors (#q input, #thread) are the IOP's; adjust for another app.
const {open}=require('./probe.js');const fs=require('fs');
const [,,name,question,dprArg]=process.argv;const DPR=Number(dprArg||3);
(async()=>{const {b,ctx,HOST}=await open(DPR);const p=await ctx.newPage();
 const dir='ask_'+name;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
 const idx=[];const t0=Date.now();let k=0;
 const shot=async(tag)=>{const f=`${dir}/f${String(k++).padStart(4,'0')}.png`;await p.screenshot({path:f});idx.push({f,t:Date.now()-t0,tag});};
 await p.goto(HOST+(process.env.ASK_PATH||'/ask'),{waitUntil:'load',timeout:120000});await p.waitForTimeout(3500);
 await shot('idle');
 await p.click('#q');
 for(let i=0;i<question.length;i+=3){await p.keyboard.type(question.slice(i,i+3));await shot('type');}
 await p.waitForTimeout(400);await shot('typed');
 await p.keyboard.press('Enter');
 let last='',stable=0;const tSend=Date.now();
 while(Date.now()-tSend<600000){
   await shot('stream');
   const txt=await p.evaluate(()=>{const t=document.querySelector('#thread');return (t.innerText.includes('Working')?'working':'idle')+':'+t.innerText.length;});
   if(txt===last){stable++;}else{stable=0;last=txt;}
   if(stable>=6 && txt.startsWith('idle'))break;
   await p.waitForTimeout(txt.startsWith('working')?600:250);
 }
 await p.waitForTimeout(800);await shot('done');
 fs.writeFileSync(`${dir}/index.json`,JSON.stringify(idx));
 const ans=await p.evaluate(()=>document.querySelector('#chatLog, .chat-log, .chat-main')?.innerText||document.body.innerText);
 fs.writeFileSync(`${dir}/answer.txt`,ans);
 console.log(name,'frames',idx.length,'secs',((Date.now()-t0)/1000).toFixed(1));
 await b.close();})();
