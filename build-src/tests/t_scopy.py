import asyncio,json
from playwright.async_api import async_playwright
PW=open('/home/claude/.tch_secret').read().strip()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':1366,'height':860}); await c.grant_permissions(['clipboard-read','clipboard-write'])
        T=await c.new_page(); errs=[]; T.on('pageerror',lambda e:errs.append(str(e)))
        await T.goto('file:///home/claude/app-m-test.html'); await T.evaluate("localStorage.clear()"); await T.reload()
        await T.evaluate(f"teacherUnlock({json.dumps(PW)});ST.tab='teacher';ST.tsec='set';home()"); await T.wait_for_timeout(300)
        await T.click('[data-c="score"][data-g="chain"]'); await T.click('[data-c="score"][data-g="rain"]'); await T.wait_for_timeout(200)
        await T.click('[data-a="scopy"]'); await T.wait_for_timeout(200)
        print(await T.evaluate("navigator.clipboard.readText()")); print(await T.inner_text('#scmsg'))
        await T.evaluate("document.querySelector('[data-a=scopy]').scrollIntoView({block:'center'})"); await T.screenshot(path='scopy.png')
        print('ERRS',errs); await b.close()
asyncio.run(main())
