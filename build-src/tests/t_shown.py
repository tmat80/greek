import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844})
        await pg.goto('file:///home/claude/app-ab-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        r=await pg.evaluate("""(()=>{ST.name='Anna Thomas';ST.games='all';const bad=[];
          const subsets=[];for(let m=1;m<64;m++){const s=[2,3,4,5,6,7].filter((c,i)=>m&(1<<i));subsets.push(s)}
          for(const chs of subsets){ST.chs=chs;home();
            const shown=[...document.querySelectorAll('[data-go]')].map(b=>b.dataset.go);ST.tab='games';home();
            const shownG=[...new Set(shown.concat([...document.querySelectorAll('[data-go]')].map(b=>b.dataset.go)))].filter(g=>GAMES[g]&&GAMES[g].gen);
            ST.tab='practise';
            for(const g of shownG){let fails=0;for(let i=0;i<25;i++){try{SES={game:g,opt:{},mode:'learn',i:1};const q=GAMES[g].gen();if(!q)fails++}catch(e){fails++}}
              if(fails)bad.push(g+' · chapters '+chs.join(',')+' · '+fails+'/25 failed')}}
          SES=null;home();return bad})()""")
        print(len(r),'problems'); print('\n'.join(r[:40])); await b.close()
asyncio.run(main())
