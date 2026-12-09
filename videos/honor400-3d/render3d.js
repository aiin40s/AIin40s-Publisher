const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,url,mode,out,from,to]=process.argv;
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
p.on('console',m=>{if(m.type()==='error')console.log('console:',m.text())});p.on('pageerror',e=>console.log('pageerror:',e.message));
await p.goto(url);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>window.ready);await p.evaluate(()=>window.ready);
fs.mkdirSync(out,{recursive:true});
let times= mode==='preview'?[1.6,4.2,6.0,8.0,10.2,12.6,13.8,16.5,20.0,23.0,26.8,30.0]:[...Array(960).keys()].slice(+from||0,+to||960).map(i=>i/30);
const idx= mode==='preview'?times.map((_,i)=>i):[...Array(960).keys()].slice(+from||0,+to||960);
for(let i=0;i<times.length;i++){await p.evaluate(t=>render(t),times[i]);
 await p.screenshot({path:`${out}/f_${String(idx[i]).padStart(4,'0')}.${mode==='preview'?'png':'jpg'}`,type:mode==='preview'?'png':'jpeg',...(mode==='preview'?{}:{quality:92})});}
await b.close();})();
