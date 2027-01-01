import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); tc=await b.new_context(viewport={'width':1366,'height':860}); T=await tc.new_page(); errs=[]; T.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await T.goto('file:///home/claude/app-ab-test.html'); LS=open('/tmp/t3ls.json').read()
        await T.evaluate(f"(()=>{{localStorage.clear();const o={LS};for(const k in o)localStorage.setItem(k,o[k])}})()"); await T.reload(); await T.wait_for_timeout(500)
        for s in ['hw','res','cls']:
            await T.click(f'[data-a="tsec"][data-s="{s}"]'); await T.wait_for_timeout(150)
            for k in ['hw','res','cls']:
                el=T.locator(f'.t3rail [data-s="{k}"]'); await el.hover(); await T.wait_for_timeout(120)
                bb=await el.bounding_box(); x,y=bb['x']+56+40,bb['y']+bb['height']/2
                top=await T.evaluate(f"(()=>{{const e=document.elementFromPoint({x},{y});return e?e.closest('.t3rail')?'label on top':e.className||e.tagName:'none'}})()")
                print(f'page {s}, hover {k}: {top}')
            await T.locator('.t3rail').screenshot(path=f'tip_{s}.png')
        await T.click('[data-a="tsec"][data-s="res"]'); await T.locator('.t3rail [data-s="cls"]').hover(); await T.wait_for_timeout(150); await T.screenshot(path='tip_full.png',clip={'x':0,'y':40,'width':520,'height':300})
        print('ERRS',errs); await b.close()
asyncio.run(main())
