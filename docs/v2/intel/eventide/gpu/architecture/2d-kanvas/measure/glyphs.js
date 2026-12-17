const {chromium}=require('playwright');
const pages=[
 ['newgen_eventide','file:///home/user/newgen/Intel/Eventide/index.html'],
 ['newgen_2dkanvas','file:///home/user/newgen/Intel/Eventide/GPU/2DKanvas/index.html'],
 ['newgen_display','file:///home/user/newgen/Intel/Eventide/Tile/Display/index.html'],
 ['newgen_xcdled','file:///home/user/newgen/Sony/XCD-LED/index.html'],
 ['newgen_sku','file:///home/user/newgen/Intel/Eventide/SKU/X9-599HKX/index.html'],
 ['newgen_home','file:///home/user/newgen/index.html'],
 ['bbc','https://www.bbc.com/news'],
 ['hn','https://news.ycombinator.com/'],
 ['mdn','https://developer.mozilla.org/en-US/docs/Web/CSS'],
 ['python','https://www.python.org/'],
 ['arxiv','https://arxiv.org/list/cs.GR/recent'],
 ['apple','https://www.apple.com/'],
 ['nasa','https://www.nasa.gov/'],
 ['wikipedia','https://en.wikipedia.org/wiki/Blitter'],
];
(async()=>{const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:2});
 const p=await ctx.newPage(); const out={};
 for(const [n,u] of pages){try{await p.goto(u,{timeout:30000,waitUntil:'load'});await p.waitForTimeout(2000);
  out[n]=await p.evaluate(()=>{const dpr=2,res=[];let count=0;
   const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;
   while((t=w.nextNode())&&count<60000){const el=t.parentElement;if(!el)continue;const cs=getComputedStyle(el);
    if(cs.visibility==='hidden'||cs.display==='none')continue;
    const f=cs.fontFamily.split(',')[0].trim()+'|'+cs.fontWeight+'|'+cs.fontStyle+'|'+cs.fontSize;
    const s=t.textContent;const r=document.createRange();
    for(let i=0;i<s.length&&count<60000;i++){const c=s[i];if(/\s/.test(c))continue;
      r.setStart(t,i);r.setEnd(t,i+1);const q=r.getBoundingClientRect();if(q.width===0)continue;
      const ph=Math.floor(((q.left*dpr)%1+1)%1*4);
      res.push([f,c,ph,Math.round(q.top/1080)]);count++;}}
   return res;});
  console.log('ok',n,out[n].length);}catch(e){console.log('fail',n,e.message.slice(0,60))}}
 require('fs').writeFileSync('glyphs.json',JSON.stringify(out));await b.close();})();
