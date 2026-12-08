const {chromium}=require('playwright');const fs=require('fs');
// node rend.js url out from to   OR   node rend.js url out --times 1,2,3
(async()=>{const [,,url,out,a,b]=process.argv;
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')console.log('console:',m.text())});p.on('pageerror',e=>console.log('pageerror:',e.message));
await p.goto(url);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>window.ready);await p.evaluate(()=>window.ready);
fs.mkdirSync(out,{recursive:true});
const prev=a==='--times';let times,idx;
if(prev){times=b.split(',').map(Number);idx=times.map((_,i)=>i)}else{idx=[];for(let i=+a;i<+b;i++)idx.push(i);times=idx.map(i=>i/30)}
for(let i=0;i<times.length;i++){const t0=Date.now();await p.evaluate(t=>render(t),times[i]);
 await p.screenshot({path:`${out}/f_${String(idx[i]).padStart(4,'0')}.${prev?'png':'jpg'}`,type:prev?'png':'jpeg',...(prev?{}:{quality:92})});
 if(prev)console.log(times[i],Date.now()-t0,'ms');}
await br.close();})();
