import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); tc=await b.new_context(viewport={'width':1366,'height':860}); T=await tc.new_page(); errs=[]; T.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await T.goto('file:///home/claude/app-ac-test.html'); LS=open('/tmp/t3ls.json').read()
        await T.evaluate(f"(()=>{{localStorage.clear();const o={LS};for(const k in o)localStorage.setItem(k,o[k])}})()"); await T.reload(); await T.wait_for_timeout(500)
        print('start on teacher screen:',await T.evaluate("document.body.classList.contains('tview')"))
        await T.click('[data-a="tsec"][data-s="cls"]'); await T.click('[data-a="cmanage"]'); await T.wait_for_timeout(150)
        await T.evaluate("history.back()"); await T.wait_for_timeout(300); print('panel open + Back → panel closed:',await T.evaluate("!TU.side"),'| still teacher:',await T.evaluate("document.body.classList.contains('tview')"))
        await T.evaluate("history.back()"); await T.wait_for_timeout(300); print('Back again → student app, tab:',await T.evaluate("ST.tab"))
        print('ERRS',errs); await b.close()
asyncio.run(main())
