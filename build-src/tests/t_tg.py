import asyncio,sys,json
from playwright.async_api import async_playwright
U='file:///home/claude/explainer/teacher-guide.html?paused'
shots=json.loads(sys.argv[1]) if len(sys.argv)>1 else None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1366,'height':900}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' else None)
        await pg.goto(U); await pg.wait_for_timeout(800)
        n=await pg.evaluate("SC.length"); tot=await pg.evaluate("TOTAL")
        print('scenes',n,'total',tot,'s =',round(tot/60,1),'min')
        plan=shots or [[i,d] for i in range(n) for d in [await pg.evaluate(f"SC[{i}].dur*.5"),await pg.evaluate(f"SC[{i}].dur-0.5")]]
        for i,T in plan:
            await pg.evaluate(f"""(()=>{{go({i});setPlay(false);const st=SC[{i}].steps;for(const s of st){{if(s[0]<={T}){{try{{s[1]()}}catch(e){{console.error('step '+s[0]+': '+e.message)}}}}}};t={T};ran=st.filter(s=>s[0]<={T}).length;paint()}})()""")
            await pg.wait_for_timeout(900)
            await pg.screenshot(path=f'/tmp/tg_{i:02d}_{int(T)}.png')
        print('ERRS',errs); await b.close()
asyncio.run(main())
