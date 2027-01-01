import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/app-ac-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload()
        r=await pg.evaluate("""(()=>{ST.name='Anna Thomas';ST.chs=[2,3,4];for(let i=0;i<3;i++){HIST.push({t:Date.now()-i*1000,g:'p-gendat',x:'τῳ λογου'});HIST.push({t:Date.now()-i*1000,g:'prepconf',x:'εἰς for ἐκ'})}
          const t=coachReport().text;const R=parseResults(t);return [t,JSON.stringify(R.map?R.map(x=>x.items):R)]})()""")
        print(r[0]); print('parsed items:',r[1]); print('ERRS',errs); await b.close()
asyncio.run(main())
