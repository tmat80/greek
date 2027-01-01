import asyncio,json
from playwright.async_api import async_playwright
APP='file:///home/claude/app-ac-test.html'
R=json.load(open('/tmp/t3res.json'))
NAMES=['Anna Thomas','Ben George','Joel Varghese','May George','Mary Joseph','Mayuri Nair','Mercy John','Priya Mathew','Samuel Raj']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        tc=await b.new_context(viewport={'width':1366,'height':860}); await tc.grant_permissions(['clipboard-read','clipboard-write'])
        T=await tc.new_page(); errs=[]; T.on('pageerror',lambda e:errs.append(str(e)))
        await T.goto(APP); LS=open('/tmp/t3ls.json').read(); await T.evaluate(f"(()=>{{localStorage.clear();const o={LS};for(const k in o)localStorage.setItem(k,o[k])}})()"); await T.reload(); await T.wait_for_timeout(400)
        # class list
        await T.click('[data-a="tsec"][data-s="cls"]'); await T.click('[data-a="cmanage"]'); await T.click('[data-a="clist"]')
        await T.fill('#clist','\n'.join(NAMES+['May'])); await T.dispatch_event('#clist','input'); await T.wait_for_timeout(100)
        print('warn:',await T.inner_text('#clistwarn'))
        await T.fill('#clist','\n'.join(NAMES)); await T.click('[data-a="clistsave"]'); await T.click('[data-a="cclose"]')
        await T.click('[data-a="cmanage"]'); await T.click('[data-a="crename"]'); await T.fill('#cren','BTh 2026–27'); await T.click('[data-a="crensave"]')
        # paste
        await T.click('[data-a="tsec"][data-s="res"]'); await T.click('[data-a="rpaste"]')
        await T.fill('#rpt','\n\n'.join(R['results'][:2])); await T.click('[data-a="rpcheck"]'); await T.wait_for_timeout(200)
        await T.screenshot(path='s3_res_check.png')
        chat='\n'.join(f"29/12/2026, 9:{10+i:02d} pm - Student {i}: "+r.replace('\n','\n') for i,r in enumerate(R['results']))
        chat+='\n29/12/2026, 9:40 pm - Mary Joseph: '+R['coach']
        await T.fill('#rpt',chat); await T.click('[data-a="rpadd"]'); await T.wait_for_timeout(300)
        await T.screenshot(path='s3_res_tray.png')
        print('msg:',await T.inner_text('.t3msg'))
        print('tray:',(await T.inner_text('.t3tray')).replace('\n',' | ')[:500])
        await T.click('.t3unrow:has-text("may") [data-a="rassign"] >> nth=0'); await T.wait_for_timeout(200)
        print('after assign:',await T.inner_text('.t3msg'))
        await T.click('[data-a="rundo"]'); await T.wait_for_timeout(200); print('after undo tray rows:',await T.locator('.t3unrow').count())
        await T.click('.t3unrow:has-text("may") [data-a="rassign"] >> nth=0'); await T.click('.t3unrow:has-text("Mayuri") [data-a="rassign"] >> nth=0'); await T.wait_for_timeout(200)
        print('sam raj tray:',await T.locator('.t3unrow').count())
        await T.click('[data-a="rignore"]'); await T.wait_for_timeout(200)
        # cell drawer: Mary Joseph
        await T.click('tr:has-text("Mary Joseph") [data-a="rcell"]'); await T.wait_for_timeout(200)
        await T.screenshot(path='s3_res_drawer.png')
        await T.fill('#rovv','60'); await T.fill('#rovr','paper re-check'); await T.click('[data-a="rovsave"]'); await T.wait_for_timeout(200)
        await T.click('tr:has-text("Mercy John") [data-a="rcell"]'); await T.fill('#rmanv','70'); await T.click('[data-a="rmanadd"]')
        await T.click('tr:has-text("Ben George") [data-a="rname"]'); await T.fill('#rnote','Uses Joel’s phone'); await T.check('[data-c="rknown"]'); await T.wait_for_timeout(100)
        await T.click('tr:has-text("Ben George") [data-a="rname"]'); await T.fill('#rnote','Uses Joel’s phone'); await T.click('[data-a="rnotesave"]')
        await T.click('tr:has-text("Joel Varghese") [data-a="rcell"]'); await T.wait_for_timeout(200)
        await T.screenshot(path='s3_res_table.png')
        print('table:',(await T.inner_text('.t3t')).replace('\n',' | ')[:700])
        await T.click('[data-a="rview"][data-v="all"]'); await T.screenshot(path='s3_res_all.png'); await T.click('[data-a="rview"][data-v="table"]')
        await T.click('[data-a="rcopy"]'); print('tsv:',(await T.evaluate("navigator.clipboard.readText()")).split('\n')[:3])
        # class
        await T.click('[data-a="tsec"][data-s="cls"]'); await T.wait_for_timeout(200); await T.screenshot(path='s3_class.png',full_page=True)
        await T.click('.t3slip >> nth=0'); await T.wait_for_timeout(200); print('fix panel:',(await T.inner_text('.t3fix')).replace('\n',' | ')); await T.locator('.t3fix').screenshot(path='s3_fix.png'); await T.click('.t3slip >> nth=0')
        await T.click('tr[data-n="Mary Joseph"]'); await T.wait_for_timeout(200); await T.screenshot(path='s3_class_stu.png')
        print('profile:',(await T.inner_text('.t3over')).replace('\n',' | ')[:500])
        await T.click('[data-a="cclose"]'); await T.click('[data-a="cswitch"]'); await T.wait_for_timeout(100); await T.screenshot(path='s3_class_switch.png')
        await T.click('[data-a="cswitch"]')
        await T.click('[data-a="tsec"][data-s="set"]'); await T.wait_for_timeout(200); await T.screenshot(path='s3_settings.png')
        await T.click('[data-a="sstep"][data-k="green"][data-d="-5"]'); print('green now', await T.evaluate("tSet().green"))
        await T.click('[data-a="tbk"]'); await T.wait_for_timeout(100); await T.screenshot(path='s3_backup.png')
        open('/tmp/t3ls2.json','w').write(await T.evaluate("JSON.stringify(Object.assign({},localStorage))"))
        print('ERRS',errs); await b.close()
asyncio.run(main())
