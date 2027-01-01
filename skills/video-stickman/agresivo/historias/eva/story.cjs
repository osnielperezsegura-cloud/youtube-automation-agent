// Uso: node story.cjs CARPETA [indices]. Crea un JPG por cuadro y una hoja por cada 6.
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process'),{chromium}=require('playwright');
const A=path.resolve(__dirname,'../..'),D=path.resolve(process.argv[2]),r=f=>fs.readFileSync(A+'/'+f,'utf8');fs.mkdirSync(D,{recursive:true});
const tom=execFileSync('node',[A+'/../../../personajes/tom/pose.js','fuente']).toString(),a=r('arte.js'),k=a.indexOf('\n',a.indexOf('var g='));
fs.writeFileSync(D+'/story.js','window.ANCHO=1920;window.ALTO=1080;\n'+a.slice(0,k+1)+tom+'\n'+a.slice(k+1)+r('motor.js')+r('historias/eva/arte.js')+r('historias/eva/story.js'));
fs.writeFileSync(D+'/story.html','<meta charset=utf-8><body style="margin:0"><canvas id=c width=1920 height=1080></canvas><script src=story.js></script>');
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error(e.stack);process.exitCode=1});await p.goto('file://'+D+'/story.html');await p.evaluate(()=>prep());const info=await p.evaluate(()=>info()),L=process.argv[3]?process.argv[3].split(',').map(Number):info.map((_,i)=>i);
for(const i of L){try{const u=await p.evaluate(i=>{pinta(i);return c.toDataURL('image/jpeg',.9)},i);fs.writeFileSync(`${D}/s${String(i+1).padStart(2,'0')}.jpg`,Buffer.from(u.split(',')[1],'base64'))}catch(e){console.error(i+1,e.message.slice(0,300))}}
fs.writeFileSync(D+'/info.json',JSON.stringify(info));
const q=await b.newPage({viewport:{width:1600,height:200},deviceScaleFactor:1.5}),N=Math.ceil(info.length/6);
for(let h=0;h<N;h++){const c=info.slice(h*6,h*6+6).map((s,j)=>{const n=h*6+j+1,im=fs.readFileSync(`${D}/s${String(n).padStart(2,'0')}.jpg`).toString('base64'),t=s[2].split(' / ');
return `<figure><div class=f><b>${n}</b><i>${s[0]}</i></div><img src="data:image/jpeg;base64,${im}">${t.map(x=>`<p>${x}</p>`).join('')}<small>${s[3]}</small></figure>`}).join('');
await q.setContent(`<meta charset=utf-8><style>body{margin:0;padding:36px;background:#1b1030;color:#fff;font-family:"DejaVu Sans",sans-serif}h1{font:54px "Lilita One";margin:0 0 24px;color:#ffd27a}h1 span{color:#b9a8e0;font-size:32px;margin-left:16px}main{display:grid;grid-template-columns:1fr 1fr;gap:30px 28px}figure{margin:0}.f{display:flex;gap:16px;align-items:baseline;margin-bottom:6px}img{width:100%;border-radius:14px;display:block}b,i{font:34px "Lilita One"}b{color:#ffd814}p{margin:10px 0 0;font-size:23px;line-height:1.3}small{display:block;margin-top:8px;font-size:19px;color:#b9a8e0;line-height:1.3}</style><h1>¿Y si Eva NO hubiera mordido la manzana?<span>Storyboard ${h+1} de ${N}</span></h1><main>${c}</main>`);await q.screenshot({path:`${D}/hoja${h+1}.jpg`,type:'jpeg',quality:86,fullPage:true})}
await b.close()})();
