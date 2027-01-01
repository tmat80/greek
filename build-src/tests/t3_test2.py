import asyncio,json
from playwright.async_api import async_playwright
APP='file:///home/claude/app-ac-test.html'
link=json.load(open('/tmp/t3link.json'))['link']
async def student(b,name,dev,scores,errs,slips=None,app=True,coach=False,miss=2):
    c=await b.new_context(viewport={'width':390,'height':844}); await c.grant_permissions(['clipboard-read','clipboard-write'])
    if app: await c.add_init_script("Object.defineProperty(navigator,'standalone',{get:()=>true})")
    pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(name+':'+str(e)))
    await pg.goto(APP); await pg.evaluate(f"localStorage.clear();localStorage.setItem('gk-dev','{dev}')"); await pg.goto(link); await pg.wait_for_timeout(400)
    await pg.evaluate(f"ST.name={json.dumps(name)};save('gk-settings',ST)")
    for k,(pts,poss) in enumerate(scores):
        await pg.evaluate(f"startHwPart({k})"); await pg.wait_for_timeout(200)
        if slips and k==0: await pg.evaluate(f"for(const t of {json.dumps(slips)})HIST.push({{t:Date.now(),g:t,x:''}})")
        await pg.evaluate(f"SES.pts={pts};SES.poss={poss};const q=fresh(GAMES[SES.game].gen);SES.missQ=Array.from({{length:{miss}}},()=>({{q,miss:'x',long:''}}));scoreCard()"); await pg.wait_for_timeout(200)
    txt=await pg.evaluate("ST.hwP.last.text")
    shot=None
    if name=='Mary Joseph':
        await pg.screenshot(path='s3_final_low.png',full_page=True)
    rep=None
    if coach: rep=await pg.evaluate("coachReport().text")
    await c.close(); return txt,rep
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        L=[]
        t,_=await student(b,'Anna Thomas','11',[(40,48),(14,15)],errs); L.append(t)
        t,rep=await student(b,'Mary Joseph','22',[(20,48),(7,15)],errs,slips=['mixed-eta','mixed-eta','firstparse','firstparse','firstparse'],coach=True); L.append(t)
        t,_=await student(b,'may','22',[(30,48),(10,15)],errs); L.append(t)   # a second attempt by Mary Joseph typed as "may"... different hw attempt counter though
        t,_=await student(b,'Mayuri N','33',[(44,48),(13,15)],errs,app=False); L.append(t)
        t,_=await student(b,'Joel Varghese','44',[(46,48),(15,15)],errs); L.append(t)
        t2,_=await student(b,'Ben George','44',[(30,48),(12,15)],errs); L.append(t2)   # sent from Joel's phone
        bad=L[0].replace('40/48','47/48').replace('Anna Thomas','Sam Raj'); L.append(bad)
        print('\n---\n'.join(L[:2])); print('COACH:\n'+(rep or ''))
        # coach report needs HIST answers: seed
        json.dump({'results':L,'coach':rep},open('/tmp/t3res.json','w'))
        print('ERRS',errs); await b.close()
asyncio.run(main())
