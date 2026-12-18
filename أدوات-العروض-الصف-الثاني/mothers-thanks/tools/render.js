const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1123,height:794},deviceScaleFactor:2});
await p.goto('file://'+process.argv[2]);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.pdf({path:process.argv[3],width:'297mm',height:'210mm',printBackground:true,preferCSSPageSize:true});
// PNG per page + name-line position (fractions) for the PowerPoint
const n=await p.$$eval('.pg',x=>x.length);const pos=[];
for(let i=0;i<n;i++){const el=(await p.$$('.pg'))[i];await el.screenshot({path:`${process.argv[4]}/cert${i+1}.png`});
 pos.push(await el.evaluate(e=>{const r=e.getBoundingClientRect(),l=e.querySelector('.nameline').getBoundingClientRect();return [(l.left-r.left)/r.width,(l.top-r.top)/r.height,l.width/r.width,l.height/r.height]}));}
require('fs').writeFileSync(`${process.argv[4]}/namepos.json`,JSON.stringify(pos));await b.close();})();
