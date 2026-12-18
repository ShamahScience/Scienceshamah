const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const D=process.argv[2];
const C=[['#F7A8C8','#FFE4EF','#D96A9C'],['#C9AEF2','#F1E8FF','#9873D6'],['#FFD98A','#FFF4D6','#E2A93B'],['#A8E0D2','#E6FFF8','#5FB8A2'],['#F9C3D6','#FFF0F6','#E58AAE']];
for(let i=0;i<C.length;i++){const [m,l,d]=C[i];
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="240" height="560" viewBox="0 0 120 280"><defs><radialGradient id="g" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="${l}"/><stop offset=".55" stop-color="${m}"/><stop offset="1" stop-color="${d}"/></radialGradient></defs>
 <path d="M60 150q-6 40 6 70t-4 58" stroke="#B9A3B8" stroke-width="1.6" fill="none"/><path d="M54 146h12l-6 9z" fill="${d}"/>
 <ellipse cx="60" cy="74" rx="52" ry="72" fill="url(#g)"/><ellipse cx="40" cy="42" rx="11" ry="20" fill="#fff" opacity=".55" transform="rotate(-25 40 42)"/></svg>`;
 await p.setViewportSize({width:240,height:560});await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
 await p.screenshot({path:`${D}/bal${i}.png`,omitBackground:true});}
// pink stage background and curtains
await p.setViewportSize({width:1920,height:1080});
await p.setContent(`<html><body style="margin:0"><div style="width:1920px;height:1080px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 50% 20%,#FFE9F2,#F6B9D1 55%,#D98AB0)">
 <div style="position:absolute;left:0;right:0;top:0;height:90px;background:radial-gradient(circle at 50% 0,#E46B9C 46px,transparent 47px) 0 0/100px 90px repeat-x,linear-gradient(#D9578B,#D9578B) 0 0/100% 34px no-repeat;filter:drop-shadow(0 6px 0 #B23E6E)"></div>
 <div style="position:absolute;left:-60px;top:0;bottom:0;width:260px;background:repeating-linear-gradient(90deg,#EE8DB4 0 40px,#D9709C 40px 58px,#F4A3C3 58px 90px);border-radius:0 0 140px 0"></div>
 <div style="position:absolute;right:-60px;top:0;bottom:0;width:260px;background:repeating-linear-gradient(90deg,#F4A3C3 0 32px,#D9709C 32px 50px,#EE8DB4 50px 90px);border-radius:0 0 0 140px"></div>
 <div style="position:absolute;left:30%;top:0;width:40%;height:100%;background:radial-gradient(ellipse at 50% 0,#ffffffaa,transparent 70%)"></div>
 <div style="position:absolute;left:0;right:0;bottom:0;height:170px;background:repeating-linear-gradient(90deg,#E9A7C4 0 130px,#DD96B6 130px 134px);box-shadow:0 -14px 0 #F3C2D7"></div>
 ${Array.from({length:40},(_,k)=>`<span style="position:absolute;left:${(k*137)%1900}px;top:${(k*71)%700+60}px;width:${10+k%4*6}px;height:${10+k%4*6}px;border-radius:50%;background:#fff;opacity:.35"></span>`).join('')}
 </div></body></html>`);await p.screenshot({path:`${D}/stage.jpg`,quality:88,type:'jpeg'});
for(const side of ['l','r']){await p.setViewportSize({width:980,height:1080});
 await p.setContent(`<html><body style="margin:0"><div style="width:980px;height:1080px;background:repeating-linear-gradient(90deg,#E86A9C 0 34px,#C9507F 34px 50px,#F08AB2 50px 80px);box-shadow:inset 0 -80px 120px #0003"></div></body></html>`);
 await p.screenshot({path:`${D}/curt_${side}.jpg`,quality:85,type:'jpeg'});}
await b.close();})();
