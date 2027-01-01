import asyncio,sys
from playwright.async_api import async_playwright
F=sys.argv[1];N=sys.argv[2];times=[float(x) for x in sys.argv[3].split(',')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':520,'height':1000}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/explainer/'+F); await pg.wait_for_timeout(500)
        n=await pg.evaluate("document.querySelectorAll('#bar button').length"); print('scenes',n)
        for i in range(n):
            await pg.click(f'#bar button[data-i="{i}"]')
            for k,tm in enumerate(times):
                await pg.wait_for_timeout(int(tm*1000) if k==0 else int((tm-times[k-1])*1000))
                await pg.screenshot(path=f'/tmp/{N}_{i}_{k}.png')
        print('ERRS',errs); await b.close()
asyncio.run(main())
