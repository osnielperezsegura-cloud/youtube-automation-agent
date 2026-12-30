const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs');
(async()=>{const b=await chromium.launch();const open=async()=>{const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>{console.log(e.message);process.exit(1)});await p.goto('file://'+__dirname+'/full.html');return p};
const p=await open(),total=await p.evaluate(()=>TOTAL),fps=24;
if(process.argv[2]=='test'){const ts=await p.evaluate(()=>{const o=[],seen={};for(const s of SEG)seen[s.sc+(s.sc=='shop'||s.sc=='opt'||s.sc=='cannot'?'':s.p)]=s.end-.2;return Object.values(seen)});
 for(let i=0;i<ts.length;i++){await p.evaluate(t=>render(t),ts[i]);await p.screenshot({path:`k${String(i).padStart(2,'0')}.png`})}console.log(ts.length)}
else{const N=Math.ceil(total*fps),J=4,size=Math.ceil(N/J);
 await Promise.all([...Array(J)].map(async(_,j)=>{const q=await open();const f=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',''+fps,'-i','-','-c:v','libx264','-crf','21','-pix_fmt','yuv420p',`p${j}.mp4`],{stdio:['pipe','inherit','inherit']});
  for(let i=j*size;i<Math.min(N,(j+1)*size);i++){await q.evaluate(t=>render(t),i/fps);const buf=await q.screenshot({type:'jpeg',quality:90});if(!f.stdin.write(buf))await new Promise(r=>f.stdin.once('drain',r))}
  f.stdin.end();await new Promise(r=>f.on('close',r))}));
 fs.writeFileSync('list.txt',[...Array(J)].map((_,j)=>`file p${j}.mp4`).join('\n'));
 execFileSync('ffmpeg',['-y','-v','error','-f','concat','-i','list.txt','-f','s16le','-ar','24000','-ac','1','-i','voz.raw','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','../tom-20-dolares.mp4'])}
console.log('total',total);await b.close()})();
