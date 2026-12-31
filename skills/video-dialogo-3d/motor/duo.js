// Elena y Jesus: su imagen oficial (duo.png) animada en WebGL. Misma matematica que ../personajes/duo.py. Nunca se redibujan.
// duo({z,fx,fy,sx,sy},estado): el punto (fx,fy) de la imagen queda en (sx,sy) de la pantalla, ampliado z.
// estado: em/jm boca, eb/jb parpadeo, enojo, susto, pena (Elena), jsusto, squint, eh/jh [dx,dy] cabezas, mano
const DU=(()=>{const cv=document.createElement('canvas'),M=1.12;cv.width=Math.ceil(W*M);cv.height=Math.ceil(H*M);const gl=cv.getContext('webgl2',{premultipliedAlpha:true,preserveDrawingBuffer:true});if(!gl)throw new Error('Falta WebGL2');
const FS=`#version 300 es
precision highp float;uniform sampler2D I;uniform vec2 R,O,N;uniform float Z,t,em,jm,eb,jb,enojo,susto,pena,jsusto,squint,mano;uniform vec2 eh,jh;uniform vec4 MB[4];uniform float PE[5],PJ[5];uniform float EY[24];out vec4 C;
float G(vec2 p,float x,float y,float a,float b){vec2 q=(p-vec2(x,y))/vec2(a,b);return exp(-dot(q,q));}
vec2 rot(vec2 p,vec2 c,float d){float k=cos(d),s=sin(d);p-=c;return vec2(p.x*k+p.y*s,-p.x*s+p.y*k);}
vec2 un(vec2 q,vec2 c,float d){float k=cos(d),s=sin(d);return c+vec2(q.x*k-q.y*s,q.x*s+q.y*k);}
void push(inout vec2 p,vec2 b,float cx,float cy,float dx,float dy,float sx,float sy,float a){p-=vec2(dx,dy)*G(b,cx+dx,cy+dy,sx,sy)*a;}
vec2 boca(inout vec2 p,int w,float k){if(k<=.02)return vec2(0);vec4 A=MB[w*2],B=MB[w*2+1];vec2 c=A.xy;if(abs(p.x-c.x)>=130.||abs(p.y-c.y)>=150.)return vec2(0);float Wd=A.w,lip=B.x,rea=B.y;vec2 q=rot(p,c,A.z);
 float U=clamp(q.x,-Wd,Wd),ln=0.;for(int i=0;i<5;i++)ln=ln*U+(w==0?PE[i]:PJ[i]);float n=clamp(q.x/Wd,-1.,1.),D=(w==0?26.:24.)*k,d=D*pow(clamp(1.-n*n,0.,1.),.65);
 float jaw=D*.8*exp(-pow(q.x/(Wd*1.45),4.)),f=clamp((q.y-ln-d-lip)/22.,0.,1.),sh=(d*(1.-f)+min(jaw,D)*f)*clamp(1.-(q.y-ln-lip-rea*.55)/(rea*.75),0.,1.);
 float gp=clamp(q.y-ln+.5,0.,1.)*clamp(ln+d-q.y+.5,0.,1.)*step(abs(q.x),Wd*.97),dp=clamp((q.y-ln)/max(d,1.),0.,1.);if(q.y>=ln+d)q.y=max(q.y-sh,ln+.5);p=un(q,c,A.z);return vec2(gp,dp);}
void ojo(inout vec2 p,int i,float k){if(k<=0.)return;int j=i*6;vec2 c=vec2(EY[j],EY[j+1]);float d=EY[j+2],Wd=EY[j+3],Hh=EY[j+4],A=EY[j+5];if(abs(p.x-c.x)>=70.||abs(p.y-c.y)>=70.)return;vec2 q=rot(p,c,d);float w=sqrt(clamp(1.-pow(q.x/Wd,2.),0.,1.)),lo=-Hh+k*.86*Hh*w,L=2.;
 if(q.y>-A&&q.y<L&&w>0.){if(q.y<lo)q.y=-A+(q.y+A)/max(lo+A,1e-3)*(A-Hh);else q.y=L-(L-q.y)/max(L-lo,1e-3)*(L+Hh);}p=un(q,c,d);}
vec3 parp(vec2 p,int i,float k,bool piel){int j=i*6;float Wd=EY[j+3]-5.,Hh=EY[j+4];vec2 q=rot(p,vec2(EY[j],EY[j+1]),EY[j+2]);float w=sqrt(clamp(1.-pow(q.x/Wd,2.),0.,1.)),h=Hh-(piel?9.:2.),lo=-h*w+k*(h*w-3.+7.*w);
 return vec3(piel?clamp(q.y+h*w+1.,0.,1.)*clamp(lo-q.y+1.,0.,1.)*clamp(w*4.,0.,1.):0.,clamp(3.2-abs(q.y-lo),0.,1.)*clamp(w*4.,0.,1.)*min(1.,k*1.4),clamp((q.y+Hh)/Hh,0.,1.));}
vec4 cub(vec2 p){vec2 s=p-.5,f=fract(s);s=floor(s)+.5;vec2 a=f*(-.5+f*(1.-.5*f)),b=1.+f*f*(-2.5+1.5*f),c=f*(.5+f*(2.-1.5*f)),d=f*f*(-.5+.5*f),m=b+c,e=c/m;vec2 x0=(s-1.)/N,x1=(s+e)/N,x2=(s+2.)/N;
 vec4 r=texture(I,vec2(x1.x,x0.y))*m.x*a.y+texture(I,vec2(x0.x,x1.y))*a.x*m.y+texture(I,x1)*m.x*m.y+texture(I,vec2(x2.x,x1.y))*d.x*m.y+texture(I,vec2(x1.x,x2.y))*m.x*d.y;float tw=m.x*a.y+a.x*m.y+m.x*m.y+d.x*m.y+m.x*d.y;return clamp(r/tw,0.,1.);}
void main(){vec2 q0=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y)/Z+O,p=q0;if(p.x<-20.||p.y<-30.||p.x>N.x+20.||p.y>N.y){C=vec4(0);return;}
 p-=eh*G(p,340.,340.,230.,260.);p-=jh*G(p,650.,240.,210.,230.);p.y-=mano*G(p,900.,790.,140.,150.);p.y-=2.2*sin(t*1.9)*clamp((1300.-p.y)/900.,0.,1.);
 if(enojo>0.){push(p,p,342.,286.,9.,21.,27.,19.,enojo);push(p,p,285.,325.,-1.,-9.,22.,17.,enojo);push(p,p,388.,274.,-6.,17.,23.,15.,enojo);push(p,p,424.,272.,3.,-4.,18.,12.,enojo);push(p,p,366.,421.,4.,13.,20.,18.,enojo);push(p,p,452.,391.,-2.,14.,18.,18.,enojo);push(p,p,412.,402.,0.,-6.,26.,18.,enojo);}
 if(susto>0.){push(p,p,312.,300.,-2.,-13.,44.,22.,susto);push(p,p,406.,272.,2.,-12.,38.,18.,susto);}
 if(pena>0.){push(p,p,345.,284.,2.,-8.,24.,17.,pena);push(p,p,366.,421.,3.,11.,20.,18.,pena);push(p,p,452.,391.,-2.,12.,18.,18.,pena);push(p,p,412.,402.,0.,-5.,26.,18.,pena);}
 if(jsusto>0.){push(p,p,549.,198.,-3.,-11.,36.,18.,jsusto);push(p,p,646.,152.,2.,-11.,44.,18.,jsusto);}
 vec2 a=boca(p,0,em),b=boca(p,1,jm);vec3 l0=vec3(0),l1=l0,l2=l0,l3=l0;if(eb>0.){l0=parp(p,0,eb,true);l1=parp(p,1,eb,true);}if(jb>0.){l2=parp(p,2,jb,false);l3=parp(p,3,jb,false);}
 ojo(p,2,jb);ojo(p,3,jb);if(squint>0.){ojo(p,0,squint);ojo(p,1,squint);}
 vec4 o=cub(p);if(p.x<0.||p.y<0.||p.x>N.x||p.y>N.y)o=vec4(0);vec3 c=o.rgb/max(o.a,.004);
 for(int i=0;i<2;i++){vec2 m=i==0?a:b;c=mix(c,vec3(52.+130.*m.y*m.y,14.+40.*m.y*m.y,25.+45.*m.y*m.y)/255.,m.x);}
 c=mix(c,vec3(250.,128.,82.)/255.*(.8+.2*l0.z),l0.x);c=mix(c,vec3(246.,132.,88.)/255.*(.8+.2*l1.z),l1.x);vec3 K=vec3(28.,14.,12.)/255.;c=mix(c,K,l0.y);c=mix(c,K,l1.y);c=mix(c,K,l2.y);c=mix(c,K,l3.y);
 c=mix(c,vec3(235.,60.,60.)/255.,clamp((G(q0,340.,390.,75.,70.)+G(q0,452.,370.,30.,55.))*enojo*.22,0.,1.));C=vec4(c*o.a,o.a);}`;
const sh=(k,s)=>{const o=gl.createShader(k);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o};
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'#version 300 es\nvoid main(){vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(v*2.-1.,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(pr));gl.useProgram(pr);
const u=n=>gl.getUniformLocation(pr,n);let ult='';
return{M,cv,async carga(){const im=new Image();im.src=DUO.src;await im.decode();gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);
  gl.uniform2f(u('N'),im.width,im.height);gl.uniform4fv(u('MB'),DUO.boca.flat());gl.uniform1fv(u('PE'),DUO.pe);gl.uniform1fv(u('PJ'),DUO.pj);gl.uniform1fv(u('EY'),DUO.ojos.flat())},
 pinta(p,e){const k=JSON.stringify([p,e]);if(k===ult)return cv;ult=k;gl.viewport(0,0,cv.width,cv.height);gl.uniform2f(u('R'),cv.width,cv.height);gl.uniform1f(u('Z'),p.z);gl.uniform2f(u('O'),p.fx-(p.sx+W*(M-1)/2)/p.z,p.fy-(p.sy+H*(M-1)/2)/p.z);
  for(const n of['em','jm','eb','jb','enojo','susto','pena','jsusto','squint','mano','t'])gl.uniform1f(u(n),e[n]||0);gl.uniform2f(u('eh'),...(e.eh||[0,0]));gl.uniform2f(u('jh'),...(e.jh||[0,0]));gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawArrays(gl.TRIANGLES,0,3);return cv}}})();
