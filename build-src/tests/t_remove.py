import asyncio,json
from playwright.async_api import async_playwright
APP='file:///home/claude/app-ac-test.html'
R=json.load(open('/tmp/t3res.json'))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); tc=await b.new_context(viewport={'width':1366,'height':860}); T=await tc.new_page(); errs=[]
        T.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await T.goto(APP); LS=open('/tmp/t3ls.json').read()
        await T.evaluate(f"(()=>{{localStorage.clear();const o={LS};for(const k in o)localStorage.setItem(k,o[k])}})()"); await T.reload(); await T.wait_for_timeout(400)
        await T.click('[data-a="tsec"][data-s="res"]'); await T.click('[data-a="rpaste"]')
        await T.fill('#rpt','\n\n'.join(R['results'][:4])); await T.click('[data-a="rpadd"]'); await T.wait_for_timeout(300)
        await T.click('[data-a="tsec"][data-s="cls"]'); await T.wait_for_timeout(200)
        rows=lambda: T.eval_on_selector_all('[data-a="cstu"]',"e=>e.map(x=>x.dataset.n)")
        print('class list:',await T.evaluate("tBatch().students"),'| rows:',await rows())
        await T.click('[data-a="cmanage"]'); await T.click('[data-a="clist"]'); await T.wait_for_timeout(100)
        print('editor prefilled:',(await T.input_value('#clist')).replace('\n',' / '))
        await T.screenshot(path='rm_list.png'); await T.click('[data-a="clistno"]'); await T.click('[data-a="cclose"]')
        n=(await rows())[0]; await T.click(f'[data-a="cstu"][data-n="{n}"]'); await T.wait_for_timeout(200)
        await T.click('[data-a="cremove"]'); await T.wait_for_timeout(200)
        print('removed',n,'| rows now:',await rows(),'| msg:',await T.inner_text('.t3msg')); await T.screenshot(path='rm_msg.png')
        await T.click('[data-a="rundo"]'); await T.wait_for_timeout(200); print('after Undo:',await rows())
        await T.click(f'[data-a="cstu"][data-n="{n}"]'); await T.click('[data-a="cremove"]'); await T.wait_for_timeout(200)
        print('need a name after removing:',await T.evaluate("tUnmatched(tBatch()).map(r=>r.name)"))
        print('ERRS',errs); await b.close()
asyncio.run(main())
