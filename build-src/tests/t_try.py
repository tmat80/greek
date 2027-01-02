import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append('top: '+str(e.stack)[:500]))
        pg.on('frameattached',lambda f:None)
        await pg.goto('http://localhost:8765/'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(400)
        # a student with some history, on chapters 2-10
        await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2,3,4,5,6,7,8,9,10];save('gk-settings',ST);start('verbs',{});for(let i=0;i<3;i++){document.querySelector('.choice')&&document.querySelector('.choice').click()}home()")
        await pg.wait_for_timeout(300)
        snap=await pg.evaluate("JSON.stringify(Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k)])))")
        games=await pg.evaluate("tryGames()")
        ferrs={}
        for g in games:
            await pg.evaluate(f"tryGame('{g}')"); await pg.wait_for_timeout(700)
            fr=[f for f in pg.frames if 'demo=try' in f.url]
            if not fr: ferrs[g]='NO FRAME'; continue
            f=fr[-1]
            try:
                r=await f.evaluate("""(()=>{const bad=/undefined|NaN|\\[object/;let taps=0;
                  for(let k=0;k<6;k++){const c=document.querySelectorAll('.choice:not([disabled])');if(c.length){c[k%c.length].click();taps++}
                    document.querySelectorAll('.drow').forEach(r=>{const b=r.querySelector('button');b&&b.click()});const ck=[...document.querySelectorAll('button')].find(b=>/Check/.test(b.textContent));ck&&ck.click();
                    const t=[...document.querySelectorAll('.tile,.dockt,.tilebtn')][0];t&&t.click()}
                  return {taps,mode:ST.mode,game:SES&&SES.game,bad:bad.test(document.body.innerText),tab:getComputedStyle(document.querySelector('.tabbar')||document.body).display}})()""")
                if r['game']!=g or r['bad'] or r['mode']!='learn': ferrs[g]=r
            except Exception as e: ferrs[g]='EVAL '+str(e)[:100]
            await pg.evaluate("document.querySelectorAll('.modal').forEach(m=>m.remove())")
        snap2=await pg.evaluate("JSON.stringify(Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k)])))")
        a,b2=json.loads(snap),json.loads(snap2)
        changed=[k for k in set(a)|set(b2) if a.get(k)!=b2.get(k)]
        print('games tried:',len(games)); print('problems:',ferrs)
        for k in changed:
            x,y=json.loads(a.get(k) or 'null'),json.loads(b2.get(k) or 'null')
            if isinstance(x,dict) and isinstance(y,dict):
                print('changed key',k,'fields:',[f for f in set(x)|set(y) if x.get(f)!=y.get(f)])
            else: print('changed key',k)
        print('errors:',errs[:5]); await b.close()
asyncio.run(main())
