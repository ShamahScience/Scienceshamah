const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const D=process.argv[2];
await p.setContent('<html><body style="margin:0;background:transparent"><div id="x"></div><script>'+fs.readFileSync(D+'/tools/fns.js','utf8')+'</script></body></html>');
for(let i=0;i<9;i++){
 for(const [kind,js,w,h] of [['st',`sticker(${i})`,300,300],['gift',`gift(COL[${i}],${i})`,420,390]]){
  await p.setViewportSize({width:w,height:h});
  await p.evaluate(([js,w,h])=>{document.getElementById('x').innerHTML=eval(js).replace('<svg ',`<svg width="${w}" height="${h}" `);},[js,w,h]);
  await p.screenshot({path:`${D}/art/${kind}${i}.png`,omitBackground:true,clip:{x:0,y:0,width:w,height:h}});}}
await b.close();})();
