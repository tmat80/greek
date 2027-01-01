import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-ad-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        r=await pg.evaluate("""(()=>{ST.name='Anna Thomas';ST.games='all';const out={},empty={},cnt={};
          const sets=[[8],[7,8],[2,3,4,5,6,7,8],[6,8],[3,8],[2,8],[5,8],[2],[3],[4],[5],[6],[7],[2,3],[2,3,4],[2,3,4,5],[2,3,4,5,6],[2,3,4,5,6,7],[5,6,7],[6,7],[3,5]];
          const games=Object.keys(GAMES).filter(g=>GAMES[g].gen&&!['retry'].includes(g));
          for(const chs of sets){ST.chs=chs;
            for(const g of games){
              for(const mode of ['learn','test']){ST.mode=mode;
                try{start(g,{})}catch(e){const k=g+' START: '+String(e).slice(0,120);out[k]=(out[k]||[]).concat(chs.join(''));continue}
                if(!SES||SES.game!==g)continue;
                for(let i=0;i<40;i++){SES.i=i%10+1;try{const q=fresh(GAMES[g].gen);if(!q)throw new Error('no question');const d=document.createElement('div');document.body.append(d);
                    q.render(d,{setHint(){},finish(){},setOk(){}});cnt[g]=(cnt[g]||0)+1;
                    if(!d.textContent.trim())empty[g]=(empty[g]||0)+1;d.remove()}
                  catch(e){const k=g+': '+String(e).slice(0,110)+' @ '+((e.stack||'').split('\\n')[1]||'').trim().slice(0,60);out[k]=out[k]||[];if(!out[k].includes(chs.join('')))out[k].push(chs.join(''))}}
                home()}}}
          return {out,empty,cnt,logged:[...new Set(ERRS.map(e=>e.g+' ch'+e.ch+' · '+e.m+' · '+(e.s||'').split(' | ')[1]))]}})()""")
        print('questions made per game:',json.dumps(r['cnt']))
        print('\nERRORS (game: error → chapter sets):')
        for k,v in r['out'].items(): print(' ',k,'→',v)
        print('\nempty renders:',r['empty']); print('problem log:',r['logged']); print('page errors:',errs[:10]); await b.close()
asyncio.run(main())
