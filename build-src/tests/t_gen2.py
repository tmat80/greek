import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto('file:///home/claude/app-q-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        r=await pg.evaluate("""(()=>{const errs={};ST.name='Anna Thomas';ST.games='all';
          // give the phone a rich history: answers (many wrong) for every game, every chapter set, plus slips of every kind
          for(const chs of [[2,3,4,5,6,7]]){ST.chs=chs;for(const g of Object.keys(GAMES)){const G=GAMES[g];if(!G.gen||['retry','mixed','practise'].includes(g))continue;
            for(let i=0;i<30;i++){try{const q=G.gen();if(q&&q.key)HIST.push({t:Date.now()-rand(20)*36e5,k:q.key,ok:i%3?0:1})}catch(e){}}}}
          for(const m of MISTAKES)for(const tg of m.tags)HIST.push({t:Date.now()-rand(40)*36e5,g:tg,x:'x'});
          for(const w of VOCAB.slice(0,80))HIST.push({t:Date.now()-rand(40)*36e5,k:'Vocab · '+w.g,ok:0});
          for(const chs of [[2],[2,3],[2,3,4],[2,3,4,5],[2,3,4,5,6],[2,3,4,5,6,7],[3,4],[5,6,7]]){ST.chs=chs;for(const g of ['mixed','practise']){
            for(let run=0;run<6;run++){try{start(g,{})}catch(e){const k=g+' START ch'+chs.join('')+': '+String(e).slice(0,140)+' @ '+(e.stack||'').split('\\n')[1];errs[k]=(errs[k]||0)+1;continue}
            for(let i=0;i<60;i++){SES.i=i%15+1;try{const q=fresh(GAMES[g].gen);const d=document.createElement('div');q.render(d,{setHint(){},finish(){},setOk(){}})}catch(e){const k=g+' ch'+chs.join('')+': '+String(e).slice(0,140)+' @ '+(e.stack||'').split('\\n')[1];errs[k]=(errs[k]||0)+1}}}}}
          home();return errs})()""")
        for k,v in r.items(): print(v,k)
        print('done'); await b.close()
asyncio.run(main())
