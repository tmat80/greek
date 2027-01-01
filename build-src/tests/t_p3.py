import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto('file:///home/claude/app-p-test.html'); await pg.evaluate("localStorage.clear();ST.chs=[2,3,4]")
        r=await pg.evaluate("""(()=>{const P=prepsOn();let bad=[],n=0;for(let i=0;i<600;i++){SES={game:'preps',opt:{},mode:'learn',i:1};const q=qPhraseToMeaning();const d=document.createElement('div');q.render(d,{setHint(){},finish(){}});
          const lex=d.querySelector('.phr').textContent.split(' ')[0],same=P.filter(x=>x.lex===lex);if(same.length<3)continue;n++;
          const txt=[...d.querySelectorAll('.choice')].map(x=>x.textContent);const noun=d.querySelector('.phr').textContent;
          const hits=same.filter(o=>txt.some(t=>t.startsWith(o.short+' ')&&!(o.short==='on'&&t.startsWith('on the basis')))).length;if(hits>1)bad.push(txt.join(' | '))}return [n,bad.slice(0,3)]})()""")
        print(r); await b.close()
asyncio.run(main())
