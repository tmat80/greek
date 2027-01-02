import asyncio,json
from playwright.async_api import async_playwright
SEED="""(()=>{let x=12345;Math.random=()=>{x=(x*1103515245+12345)%2147483648;return x/2147483648}})()"""
RUN="""(async()=>{ST.name='Anna';ST.chs=[2,3,4,5,6,7,8,9,10];ST.games='all';ST.mode='learn';HIST.length=0;
  const out={slips:[],coach:0,heights:[],texts:[]};
  for(const g of ['verbs','tense','tmachine','tmean','dials','agree','why','sentence','article','relative','moodspot','negq','attrpred','subjobj','whileafter','preps','gender','sorter','paradigm','vocab']){
    try{start(g,{})}catch(e){continue}if(!SES||!GAMES[g].gen)continue;
    for(let i=0;i<15;i++){const q=fresh(GAMES[g].gen);play(q);
      document.querySelectorAll('.drow').forEach(r=>{const b=r.querySelectorAll('button');b.length&&b[b.length-1].click()});
      const ck=[...document.querySelectorAll('button')].find(b=>/^Check/.test(b.textContent.trim()));ck&&ck.click();
      const c=[...document.querySelectorAll('.choice:not([disabled])')];if(c.length)c[c.length-1].click();
      const fb=document.querySelector('.fb.show');if(fb){out.heights.push(fb.getBoundingClientRect().height);out.texts.push(fb.innerText.replace(/\\s+/g,' ').replace(/Verb: \\S+ — [^🧭]*/,'').trim())}
      if(document.querySelector('.coachline'))out.coach++}
    home()}
  out.slips=HIST.filter(h=>h.g).map(h=>h.g+'|'+h.x);out.errs=(typeof ERRS!=='undefined'?ERRS:[]).map(e=>e.m||String(e));return out})()"""
async def run(f):
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':390,'height':760})
        await pg.goto('file:///home/claude/'+f);await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_timeout(300)
        await pg.evaluate(SEED);r=await pg.evaluate(RUN);await b.close();return r
async def main():
    a=await run('app-an-test.html');b=await run('app-ao-test.html')
    print('slips recorded: old',len(a['slips']),'· new',len(b['slips']),'· identical:',a['slips']==b['slips'])
    print('coach lines shown: old',a['coach'],'· new',b['coach'])
    print('error log: old',a['errs'],'· new',b['errs'])
    same=sum(1 for x,y in zip(a['texts'],b['texts']) if x==y);print('feedback text identical (apart from the Verb line):',same,'of',len(a['texts']))
    import statistics as st
    print('feedback height avg: old',round(st.mean(a['heights'])),'px → new',round(st.mean(b['heights'])),'px · max',round(max(a['heights'])),'→',round(max(b['heights'])))
asyncio.run(main())
