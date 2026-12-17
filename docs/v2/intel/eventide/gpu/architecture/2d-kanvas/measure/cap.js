const {chromium}=require('playwright');
const pages=[
 ['newgen_eventide','file:///home/user/newgen/Intel/Eventide/index.html'],
 ['newgen_2dkanvas','file:///home/user/newgen/Intel/Eventide/GPU/2DKanvas/index.html'],
 ['newgen_display','file:///home/user/newgen/Intel/Eventide/Tile/Display/index.html'],
 ['newgen_xcdled','file:///home/user/newgen/Sony/XCD-LED/index.html'],
 ['newgen_sku','file:///home/user/newgen/Intel/Eventide/SKU/X9-599HKX/index.html'],
 ['newgen_home','file:///home/user/newgen/index.html'],
 ['code_view','file:///home/user/ptcode.html'],
 ['bbc','https://www.bbc.com/news'],
 ['hn','https://news.ycombinator.com/'],
 ['mdn','https://developer.mozilla.org/en-US/docs/Web/CSS'],
 ['python','https://www.python.org/'],
 ['arxiv','https://arxiv.org/list/cs.GR/recent'],
 ['apple','https://www.apple.com/'],
 ['nasa','https://www.nasa.gov/'],
];
(async()=>{const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:2});
 const p=await ctx.newPage();
 for(const [n,u] of pages){try{await p.goto(u,{timeout:30000,waitUntil:'load'});await p.waitForTimeout(2500);
   for(const [i,y] of [[0,0],[1,1400]].entries()){await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(800);
     await p.screenshot({path:`/tmp/pt/shots/${n}_${i}.png`});}
   console.log('ok',n);}catch(e){console.log('fail',n,e.message.slice(0,60))}}
 await b.close();})();
