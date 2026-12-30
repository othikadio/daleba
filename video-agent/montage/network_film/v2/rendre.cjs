// node rendre.cjs <dossier travail> <images dans> <part/total | liste de temps>
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,w,o,m]=process.argv;fs.mkdirSync(o,{recursive:true});
const b=await chromium.launch({args:['--allow-file-access-from-files']}),g=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:4/3});g.on('pageerror',e=>console.log(e.message));await g.goto('file://'+w+'/index.html');await g.evaluate(()=>Promise.all([...[...document.fonts].map(f=>f.load()),window.ready?ready():0]));
let L;const N=Math.round(await g.evaluate(()=>END)*30);if(m.includes('/')){const[i,n]=m.split('/').map(Number);L=[];for(let k=Math.floor(N*i/n);k<Math.floor(N*(i+1)/n);k++)L.push(k)}else L=m.split(',').map(x=>Math.round(x*30));
for(const k of L){await g.evaluate(t=>seek(t),k/30);await g.screenshot({path:`${o}/${String(k).padStart(4,'0')}.jpg`,type:'jpeg',quality:98})}await b.close()})()
