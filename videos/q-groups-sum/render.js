// Usage: node render.js <frames_dir> [fps]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const out=process.argv[2],fps=+(process.argv[3]||30);
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
 await p.goto('file://'+path.resolve(__dirname,'video.html'));await p.evaluate(()=>document.fonts.ready);
 const dur=await p.evaluate(()=>window.DURATION);const n=Math.round(dur*fps);
 for(let i=0;i<n;i++){await p.evaluate(t=>setTime(t),i/fps);
  await p.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
 await b.close();console.log('frames',n);})();
