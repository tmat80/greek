import asyncio
from playwright.async_api import async_playwright
LINK='file:///home/claude/app-al-test.html?h=H1.3.270110.vq0,0,0n10-pd1n10.Cumulative+vocab+-+Ch+2%2C3'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':760})
        await pg.goto('file:///home/claude/app-al-test.html'); await pg.evaluate("localStorage.clear()"); await pg.goto(LINK); await pg.wait_for_timeout(500)
        await pg.evaluate("ST.name='Anna Thomas';save('gk-settings',ST);homeworkScreen()"); await pg.wait_for_timeout(300)
        await pg.screenshot(path='f_hw_start.png')
        n=await pg.evaluate("ST.hw.p.length")
        for k in range(n):
            await pg.evaluate(f"startHwPart({k})"); await pg.wait_for_timeout(150)
            await pg.evaluate("SES.pts=9;SES.poss=10;scoreCard()"); await pg.wait_for_timeout(250)
        await pg.screenshot(path='f_hw_finish.png'); await pg.screenshot(path='f_hw_finish_full.png',full_page=True)
        await pg.evaluate("home()"); await pg.wait_for_timeout(200); await pg.screenshot(path='f_front.png')
        await pg.evaluate("ST.mode='test';start('verbs',{});SES.pts=8;SES.poss=10;scoreCard()"); await pg.wait_for_timeout(300)
        await pg.screenshot(path='f_score.png'); await pg.screenshot(path='f_score_full.png',full_page=True)
        print('page heights:'); await b.close()
asyncio.run(main())
