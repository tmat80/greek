import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ae-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        r=await pg.evaluate("""(()=>{ST.games='all';const res={},miss={},test={};
          for(const chs of [[2],[3],[5],[6,7],[8],[2,3,4,5,6,7,8]]){ST.chs=chs;
            for(const g of Object.keys(GAMES).filter(g=>GAMES[g].gen&&gameOn(g)&&!['retry'].includes(g))){
              for(const mode of ['learn','test']){ST.mode=mode;start(g,{});if(!SES||SES.game!==g)continue;
                for(let i=0;i<12;i++){try{if(i)next();const f=chartFocus();
                  if(mode==='test'){if(f)test[g]=1;continue}
                  openChart(null,f);const sh=document.querySelector('.chartsheet');
                  if(f){const el=sh.querySelector('.cpanel.on .cfocus');const k=g+' → '+f.tab+'/'+f.k+(f.col?'/'+f.col:'');res[k]=(res[k]||0)+1;
                    if(!el)miss[k+' (no heading)']=1;if(f.col&&!sh.querySelector('.cpanel.on .ccol'))miss[k+' (no column)']=1}
                  else res[g+' → (none)']=(res[g+' → (none)']||0)+1;
                  document.querySelectorAll('.modal').forEach(m=>m.remove())}catch(e){miss[g+' ERR '+String(e).slice(0,80)]=1}}
                document.querySelectorAll('.modal').forEach(m=>m.remove());home()}}}
          return {res,miss,test}})()""")
        for k in sorted(r['res']): print(' ',k,r['res'][k])
        print('MISSING:',r['miss']); print('focus in TEST mode (should be none):',r['test']); print('errors',errs[:5]); await b.close()
asyncio.run(main())
