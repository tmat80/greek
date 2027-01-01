import asyncio,json
from playwright.async_api import async_playwright
PW=open('/home/claude/.tch_secret').read().strip()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); T=await b.new_page(viewport={'width':1366,'height':1000}); errs=[]
        T.on('pageerror',lambda e:errs.append(str(e)))
        await T.goto('file:///home/claude/app-ad-test.html'); await T.evaluate("localStorage.clear()"); await T.reload(); await T.wait_for_timeout(300)
        await T.evaluate(f"teacherUnlock({json.dumps(PW)})"); await T.evaluate("ST.tab='teacher';save('gk-settings',ST);home()"); await T.wait_for_timeout(300)
        await T.evaluate("TA.hnew()"); await T.wait_for_timeout(200)
        await T.click('button[data-a="bch"][data-n="8"]'); await T.wait_for_timeout(200)
        await T.screenshot(path='c8_teacher.png')
        txt=await T.evaluate("document.body.innerText")
        print('Which Article' in txt, 'Deponent' in txt)
        # add paradigm and pick the deponent table, make the link, open as student
        r=await T.evaluate("""(()=>{const h={id:'ZZ88',ch:8,t:'Ch 8 test',d:null,p:[{g:'article',v:[],n:12},{g:'paradigm',v:[String(PARAS.findIndex(p=>p.id==='dep'))],n:2},{g:'verbs',v:[],n:10},{g:'vocab',v:['0','0','0'],n:10}]};
          const code=hwLinkCode(h);const back=hwFromLink(code);return {code,parts:back&&back.p.map(p=>[p.g,JSON.stringify(p.o),p.ol,p.c.join(',')])}})()""")
        print(json.dumps(r,ensure_ascii=False,indent=1))
        print('errors',errs); await b.close()
asyncio.run(main())
