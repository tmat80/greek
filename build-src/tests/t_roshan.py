import asyncio,sys
from playwright.async_api import async_playwright
U=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto(U); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        r=await pg.evaluate("""(()=>{ST.name='Roshan';ST.games='all';
          // Roshan's kind of history: played with Chapter 6 tenses before, now chapters 2–4
          ST.chs=[2,3,4,5,6];for(const g of ['tense','tmean','tmachine'])for(let i=0;i<20;i++){try{const q=GAMES[g].gen();if(q&&q.key){record(q.key,i%4===0)}}catch(e){}}
          for(let i=0;i<4;i++)HIST.push({t:Date.now()-i*1000,g:'p-tense',x:'x'});
          ST.chs=[2,3,4];let errs=0,made=0;
          for(let run=0;run<20;run++){start('mixed',{});for(let i=0;i<15;i++){try{SES.i=i+1;const q=GAMES.mixed.gen();if(!q)throw 0;made++}catch(e){errs++}}}
          const before=ERRS.length;home();return {made,errs,logged:before}})()""")
        print(r); await b.close()
asyncio.run(main())
