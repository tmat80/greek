import asyncio
from playwright.async_api import async_playwright
async def run(kind):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':640},has_touch=True,is_mobile=True)
        await pg.goto('file:///home/claude/app-r-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2];ST.mode='test';TEACHER.autoNextSeconds=3;save('gk-settings',ST);start('vocab',{})"); await pg.wait_for_timeout(300)
        for k in range(4):   # find a right answer so the bar fills
            await pg.locator('#q .choice').nth(k).tap(); await pg.wait_for_timeout(100)
            if await pg.locator('.nxfill').count(): break
            await pg.wait_for_timeout(3500)
        i0=await pg.evaluate("SES.i")
        cdp=await pg.context.new_cdp_session(pg)
        if kind=='second tap on the chosen answer':
            bb=await pg.locator('#q .choice').first.bounding_box(); await pg.touchscreen.tap(bb['x']+20,bb['y']+10)
        elif kind=='finger scroll on the card':
            await cdp.send('Input.synthesizeScrollGesture',{'x':195,'y':400,'yDistance':-150,'speed':800,'gestureSourceType':'touch'})
        elif kind=='tap on the question text':
            bb=await pg.locator('#q .prompt, #q .gk').first.bounding_box(); await pg.touchscreen.tap(bb['x']+bb['width']/2,bb['y']+bb['height']/2)
        await pg.wait_for_timeout(4000)
        print(f"{kind:34s} moved on: {'yes' if await pg.evaluate('SES.i')!=i0 else 'NO'} | tip: {await pg.inner_text('.holdtip') if await pg.locator('.holdtip').count() else '-'}")
        await b.close()
async def main():
    for k in ['nothing','second tap on the chosen answer','finger scroll on the card','tap on the question text']: await run(k)
asyncio.run(main())
