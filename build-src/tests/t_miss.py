import asyncio,json
from playwright.async_api import async_playwright
PW=open('/home/claude/.tch_secret').read().strip()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':1366,'height':900},permissions=['clipboard-read','clipboard-write'])
        T=await ctx.new_page(); errs=[]; T.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await T.goto('file:///home/claude/app-aj-test.html'); await T.evaluate("localStorage.clear()"); await T.reload(); await T.wait_for_timeout(300)
        await T.evaluate(f"teacherUnlock({json.dumps(PW)})"); await T.evaluate("ST.tab='teacher';save('gk-settings',ST);home()"); await T.wait_for_timeout(300)
        await T.evaluate("""(()=>{const B=tBatch();B.students=['Anna Thomas','Ribika K','Suraj Waiba','Priya Devi','Lokesh K'];
          B.hw=[{id:'H1',ch:3,t:'Cumulative vocab - Ch 2,3',d:'2027-01-04',p:[{g:'vocab',v:['0','0','0'],n:10}]}];
          const R=(name,pct,ok=true)=>({kind:'hw',hw:'H1',name,pct,ok,att:1,at:Date.now(),dev:'d'+name.length});
          B.results=[R('Anna Thomas',100),R('Priya Devi',93),R('Stranger',80),R('Suraj Waiba',70,false)];tSave();TU.sec='hw';TU.hwSel='H1';tRender()})()""")
        await T.wait_for_timeout(300)
        await T.click('[data-a="hmiss"]'); await T.wait_for_timeout(300)
        clip=await T.evaluate("navigator.clipboard.readText()")
        print('CLIPBOARD:\n'+clip); print('message:',await T.evaluate("document.getElementById('hmissmsg').textContent"))
        card=T.locator('[data-a="hmiss"]').locator('xpath=ancestor::div[contains(@class,"t3cols")]')
        await card.screenshot(path='miss.png'); print('errors',errs); await b.close()
asyncio.run(main())
