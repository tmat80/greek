import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/app-y-test.html'); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2,3,4,5];ST.mode='learn';save('gk-settings',ST);start('attrpred',{})"); await pg.wait_for_timeout(200)
        r=await pg.evaluate("""(()=>{const out={};
          for(let t=0;t<3000&&!(out['wrong adjective only']&&out['wrong adjective + construction']);t++){const q=genAttrPred();const d=document.createElement('div');document.body.append(d);
            q.render(d,{setHint(){},finish(){}});const gk=d.querySelector('.gk.big').textContent;
            const cs=[...d.querySelectorAll('.choice')].map(x=>x.dataset.o);if(cs.length<3){d.remove();continue}
            // try each choice on a fresh render, classify by the feedback
            for(const c of cs){const d2=document.createElement('div');document.body.append(d2);q.render(d2,{setHint(){},finish(){}});
              d2.querySelector(`.choice[data-o="${c}"]`).click();const fb=d2.querySelector('.fb').innerText.replace(/\\n+/g,' | ');
              const k=d2.querySelector('.choice.ok')?'right':fb.includes('Check the adjective')&&fb.includes('word order correctly')?'wrong adjective only':fb.includes('Check the adjective')?'wrong adjective + construction':fb.includes('Check the number')&&fb.includes('word order correctly')?'wrong number only':fb.includes('Check the number')?'wrong number + construction':'wrong construction';
              if(!out[k])out[k]=gk+'  →  chose “'+c+'”  →  '+fb.slice(0,260);d2.remove()}
            d.remove()}
          return out})()""")
        for k,v in r.items(): print(f'[{k}]\n  {v}\n')
        print('ERRS',errs); await b.close()
asyncio.run(main())
