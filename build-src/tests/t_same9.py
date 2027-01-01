import asyncio,json
from playwright.async_api import async_playwright
JS="""(()=>{const out={};for(const chs of [[2],[2,3,4,5],[2,3,4,5,6],[6],[7],[8],[2,3,4,5,6,7,8],[3,5]]){ST.chs=chs;ST.games='core';
  const shown=Object.keys(GAMES).filter(shownOn);ST.games='all';const all=Object.keys(GAMES).filter(shownOn);
  out[String(chs)]={shown,all,steps:startSteps().map(x=>x[0]),paras:paraPool().map(p=>p.id),plan:practisePlan().why,
    hwPara5:hwVers('paradigm',5)[0].o.map(x=>x[0]+':'+x[2]).join(','),rain5:rainKinds(5).join(','),chapters:CHAPTERS.join(',')}}
  // old homework link decodes the same
  const h=hwFromLink('ABCD.5.270110.pb9n2-er1n30-pd1n10.Test');out.link=JSON.stringify(h&&h.p.map(p=>[p.g,p.o]));
  return out})()"""
async def run(f):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto('file:///home/claude/'+f); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        r=await pg.evaluate(JS); await b.close(); return r
async def main():
    a=await run('app-ae-test.html'); b=await run('app-af-test.html')
    for k in a:
        if a[k]!=b[k]:
            print('DIFF',k)
            if isinstance(a[k],dict):
                for kk in a[k]:
                    if a[k][kk]!=b[k][kk]: print('  ',kk,'\n    before:',a[k][kk],'\n    after :',b[k][kk])
            else: print('   before',a[k],'\n   after',b[k])
        else: print('same',k)
asyncio.run(main())
