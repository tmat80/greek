import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto('file:///home/claude/app-q-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        r=await pg.evaluate("""(()=>{const errs={};ST.name='Anna Thomas';ST.games='all';
          const sets=[[2],[2,3],[2,3,4],[2,3,4,5],[2,3,4,5,6],[2,3,4,5,6,7],[3],[4],[5],[6],[7],[5,6,7],[4,5,6,7]];
          for(const chs of sets){ST.chs=chs;for(const g of ['mixed','practise']){try{start(g,{})}catch(e){errs[g+' start '+chs]=String(e);continue}
            for(let i=0;i<400;i++){try{const q=fresh(GAMES[g].gen);const d=document.createElement('div');q.render(d,{setHint(){},finish(){},setOk(){}})}catch(e){const k=g+' ch'+chs.join('')+': '+String(e).slice(0,120)+' @ '+(e.stack||'').split('\\n')[1];errs[k]=(errs[k]||0)+1}}}}
          home();return errs})()""")
        for k,v in r.items(): print(v,k)
        print('done'); await b.close()
asyncio.run(main())
