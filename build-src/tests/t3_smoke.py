import asyncio,json,sys
from playwright.async_api import async_playwright
APP=sys.argv[1] if len(sys.argv)>1 else 'file:///home/claude/app-l-test.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(APP); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='Tester';ST.chs='all';save('gk-settings',ST)")
        for tab in ['practise','games','study','me']:
            await pg.evaluate(f"ST.tab='{tab}';home()"); await pg.wait_for_timeout(100)
        print('me has paste tile:',await pg.locator('#hwPasteBtn').count(), '· games tiles:',await pg.evaluate("ST.tab='games';home();document.querySelectorAll('.tileb').length"))
        ids=await pg.evaluate("Object.keys(GAMES)")
        res={}
        for g in ids:
            for mode in ['learn','test']:
                r=await pg.evaluate(f"""(async()=>{{try{{ST.mode='{mode}';launch('{g}');const ch=GAMES['{g}'].choices?GAMES['{g}'].choices():null;
                    if('{g}'==='retry')return 'skip';
                    start('{g}',ch&&ch.length?ch[0].opt:{{}});
                    await new Promise(r=>setTimeout(r,150));
                    const btn=[...document.querySelectorAll('#q button.choice,#q .choice,.bucket,#q button')].find(b=>!b.disabled);
                    if(btn)btn.click();await new Promise(r=>setTimeout(r,120));
                    return (document.querySelector('.ttl')||{{}}).textContent||'?'}}catch(e){{return 'ERR '+e.message}}}})()""")
                res[g+'/'+mode]=r[:40]
                await pg.evaluate("home()")
        bad={k:v for k,v in res.items() if v.startswith('ERR') or v=='?'}
        print('games run:',len(res),'problems:',bad)
        # vocab with endings + per-question timer in a homework-like start
        await pg.evaluate("ST.chs=[2,3];start('vocab',{hw:1,forceTest:1,hwN:3,spicy:true,qclock:2})"); await pg.wait_for_timeout(2600)
        print('vocab timeout fb:',await pg.evaluate("(document.querySelector('.fb')||{}).textContent"),'poss',await pg.evaluate("SES&&SES.poss"))
        # gender in homework without a timer
        await pg.evaluate("home();start('gender',{hw:1,forceTest:1,hwN:3})"); await pg.wait_for_timeout(200)
        print('gender untimed bar:',await pg.locator('.tbar').count())
        await pg.evaluate("home();start('gender',{hw:1,forceTest:1,hwN:3,clock:4})"); await pg.wait_for_timeout(200)
        print('gender timed bar:',await pg.locator('.tbar').count())
        # prepositions: finish the phrase only
        await pg.evaluate("home();ST.chs=[2,3,4];start('preps',{hw:1,forceTest:1,hwN:5,kind:'build'})"); await pg.wait_for_timeout(200)
        print('preps build:',(await pg.inner_text('.prompt'))[:40])
        # Ending Rain homework: 4 drops, no lives
        await pg.evaluate("home();ST.chs=[2,3];start('rain',{hw:1,forceTest:1,hwN:4,kind:'cases'})"); await pg.wait_for_timeout(1200)
        for i in range(12):
            await pg.evaluate("document.querySelector('.bucket')&&document.querySelector('.bucket').click()"); await pg.wait_for_timeout(450)
        await pg.wait_for_timeout(1500)
        print('rain end screen:',(await pg.evaluate("document.body.innerText.slice(0,120)")).replace('\n',' | '))
        # coach screen send button
        await pg.evaluate("home();for(let i=0;i<4;i++)HIST.push({t:Date.now(),g:'augforgot',x:'x'});ST.chs='all';openMistakes()"); await pg.wait_for_timeout(200)
        print('coach send button:',await pg.locator('[data-coachsend]').count())
        print('ERRS',errs[:8]); await b.close()
asyncio.run(main())
