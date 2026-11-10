// Capture HTML5 logo animations frame-exactly via the page's window.__seek(t). Edit the act list (id, start second).
// Output: lf/<act>/f####.png at 3840x2160 (DPR 2), 300 frames = 5 s at 60 fps.
const { chromium } = require('playwright-core');const fs=require('fs');
(async()=>{
 const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
 const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});
 await p.goto('file://'+(process.env.LOGO_HTML||'index.html')+'#t=0&clean=1');
 await p.waitForTimeout(1500);
 const el=await p.$('#stage-frame');
 for(const [act,start] of [['nrp',36],['caltech',45]]){
   fs.mkdirSync(`lf/${act}`,{recursive:true});
   const N=300; // 5.0s at 60fps
   for(let i=0;i<N;i++){
     await p.evaluate(t=>{window.__pause();window.__seek(t)}, start+i/60);
     await el.screenshot({path:`lf/${act}/f${String(i).padStart(4,'0')}.png`});
   }
   console.log(act,'done');
 }
 await b.close();
})();
