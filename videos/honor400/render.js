const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,dir,mode,out]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+dir+'/index.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
fs.mkdirSync(out,{recursive:true});
let times= mode==='preview'?[1.0,2.9,5.5,9.8,13.6,16.8,20.8,23.8,26.8,30.0]:[...Array(Math.round(32*30)).keys()].map(i=>i/30);
for(let i=0;i<times.length;i++){await p.evaluate(t=>render(t),times[i]);
 await p.screenshot({path:`${out}/f_${String(i).padStart(4,'0')}.${mode==='preview'?'png':'jpg'}`,type:mode==='preview'?'png':'jpeg',...(mode==='preview'?{}:{quality:92})});}
await b.close();})();
