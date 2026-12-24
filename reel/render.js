// node render.js <from> <to> <scale> <out.mp4>
const {chromium}=require('playwright'),{execFileSync}=require('child_process'),fs=require('fs');(async()=>{const[a,b,k,o]=[+process.argv[2],+process.argv[3],+process.argv[4],process.argv[5]],D='renders/frames';fs.rmSync(D,{recursive:true,force:true});fs.mkdirSync(D,{recursive:true});
const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:k});p.on('pageerror',e=>console.log(e.message));await p.goto('http://127.0.0.1:8123/reel/film.html');await p.waitForFunction('window.READY===1');
for(let n=a;n<b;n++){await p.evaluate(n=>{seek(n)},n);await p.screenshot({path:`${D}/${String(n-a).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}await br.close();
execFileSync('ffmpeg',['-y','-loglevel','error','-framerate','30','-i',D+'/%05d.jpg','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',o])})()
