import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); tc=await b.new_context(viewport={'width':1366,'height':860},accept_downloads=True); T=await tc.new_page(); errs=[]; T.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await T.goto('file:///home/claude/app-ac-test.html'); LS=open('/tmp/t3ls.json').read()
        await T.evaluate(f"(()=>{{localStorage.clear();const o={LS};for(const k in o)localStorage.setItem(k,o[k])}})()"); await T.reload(); await T.wait_for_timeout(400)
        await T.evaluate("const t=tData();t.backupAt=Date.now()-9*864e5;tSave();tRender()"); await T.wait_for_timeout(200)
        print('9 days old → reminder:',await T.inner_text('.t3bkwarn') if await T.locator('.t3bkwarn').count() else 'none')
        await T.locator('header').screenshot(path='bk_head.png')
        async with T.expect_download() as d: await T.click('.t3bkwarn [data-a="tbkdl"]')
        print('downloaded:',(await d.value).suggested_filename,'| reminder after:',await T.locator('.t3bkwarn').count())
        await T.evaluate("const t=tData();t.backupAt=0;tSave();tRender()"); await T.wait_for_timeout(100)
        print('never backed up →',await T.inner_text('.t3bkwarn')); await T.click('[data-a="tbklater"]'); print('Later → hidden:',await T.locator('.t3bkwarn').count()==0)
        await T.evaluate("localStorage.removeItem('gk-teacher');location.reload()"); await T.wait_for_timeout(500)
        await T.evaluate("if(!document.body.classList.contains('tview'))tOpen&&tOpen()") if False else None
        print('ERRS',errs); await b.close()
asyncio.run(main())
