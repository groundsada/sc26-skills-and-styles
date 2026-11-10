// Screenshot app pages through the redaction layer.  node capture.js <dpr> /path=name [/path2=name2 ...]  -> red/<name>.png
const {open}=require('./probe.js');const fs=require('fs');
(async()=>{const {b,ctx,HOST}=await open(Number(process.argv[2]));const p=await ctx.newPage();fs.mkdirSync('red',{recursive:true});
for(const spec of process.argv.slice(3)){const [path,name]=spec.split('=');
  await p.goto(HOST+path,{waitUntil:'load',timeout:240000});await p.waitForTimeout(9000);
  await p.evaluate(()=>new Promise(r=>setTimeout(r,300)));
  await p.screenshot({path:`red/${name}.png`});console.log(name,'ok');}
await b.close();})();
