import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); out=[]
        for name in ['app-aa-test','app-ab-test']:
            tc=await b.new_context(viewport={'width':1366,'height':860}); T=await tc.new_page()
            await T.goto(f'file:///home/claude/{name}.html'); LS=open('/tmp/t3ls.json').read()
            await T.evaluate(f"(()=>{{localStorage.clear();const o={LS};for(const k in o)localStorage.setItem(k,o[k])}})()"); await T.reload(); await T.wait_for_timeout(500)
            # find, on each page, an icon whose label overlaps a positioned element
            for s in ['hw','res','cls']:
                await T.click(f'[data-a="tsec"][data-s="{s}"]'); await T.wait_for_timeout(200)
                for k in ['hw','res','cls','set']:
                    el=T.locator(f'.t3rail [data-s="{k}"], .t3rail [data-a="{"tset" if k=="set" else ""}"]').first
                    if not await el.count(): continue
                    bb=await el.bounding_box()
                    hit=await T.evaluate(f"""(()=>{{const y={bb['y']+bb['height']/2};for(let x={bb['x']+70};x<{bb['x']+220};x+=10){{const e=document.elementFromPoint(x,y);let n=e;while(n&&n!==document.body){{const cs=getComputedStyle(n);if(cs.position!=='static'&&!n.closest('.t3rail'))return n.className||n.tagName;n=n.parentElement}}}}return null}})()""")
                    if hit:
                        await el.hover(); await T.wait_for_timeout(150)
                        f=f'tip2_{name}_{s}_{k}.png'; await T.screenshot(path=f,clip={'x':0,'y':bb['y']-30,'width':420,'height':bb['height']+60}); out.append((name,s,k,hit,f))
            await tc.close()
        for o in out: print(o)
        await b.close()
asyncio.run(main())
