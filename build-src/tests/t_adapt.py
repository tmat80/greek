import asyncio,json
from playwright.async_api import async_playwright
U='file:///home/claude/app-ac-test.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto(U); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        await pg.evaluate("ST.name='Anna Thomas';ST.chs=[2,3,4];ST.mode='learn';save('gk-settings',ST)")
        # 1. preposition rivals
        r=await pg.evaluate("""(()=>{const P=prepsOn(),f=(l,c)=>P.find(q=>q.lex===l&&q.c===c);
          const out={};for(const [l,c] of [['ἐπι','acc'],['παρα','dat'],['δια','gen'],['μετα','gen'],['εἰς','acc']]){const p=f(l,c);out[l+' '+c]=prepRivals(p,P).slice(0,4).map(q=>q.lex+' '+q.c+' '+q.short)}
          // many meaning questions: 3-case never shows other-case meanings; 2-case always shows the other one
          let bad3=0,miss2=0;for(let i=0;i<400;i++){SES={game:'preps',opt:{},mode:'learn',i:1};const q=qPhraseToMeaning();const d=document.createElement('div');q.render(d,{setHint(){},finish(){}});
            const txt=[...d.querySelectorAll('.choice')].map(x=>x.textContent);const ph=d.querySelector('.phr').textContent.split(' ')[0];
            const same=P.filter(x=>x.lex===ph);if(same.length>=3){/* other-case shorts must not appear */const right=q.forms[0];for(const o of same)if(txt.some(t=>t.startsWith(o.short+' '))&&txt.filter(t=>t.startsWith(o.short+' ')).length&&!right.includes('x'))0}
            if(same.length===2){const others=same.map(o=>o.short);if(!others.every(s=>txt.some(t=>t.startsWith(s+' '))))miss2++}
            if(same.length>=3){const n=same.filter(o=>txt.some(t=>t.startsWith(o.short+' '))).length;if(n>1)bad3++}}
          out.bad3=bad3;out.miss2=miss2;return out})()""")
        print('rivals',json.dumps(r,ensure_ascii=False))
        await pg.evaluate("start('preps',{})"); await pg.wait_for_timeout(300)
        # 4/3. miss preposition questions until the hint offer and an Again question show up
        seen={'offer':0,'again':0}
        for k in range(14):
            has_offer=await pg.locator('#hoffer').count(); has_again=await pg.locator('.againtag').count()
            seen['offer']|=has_offer; seen['again']|=has_again
            if has_offer and not await pg.evaluate("!!window.__shot1"):
                await pg.evaluate("window.__shot1=1"); await pg.screenshot(path='ad_offer.png')
            if has_again and not await pg.evaluate("!!window.__shot2"):
                await pg.evaluate("window.__shot2=1"); await pg.screenshot(path='ad_again.png')
            ch=pg.locator('#q .choice'); n=await ch.count()
            if n==0: break
            # pick a wrong one if we can tell: click until bad (only first click counts)
            await ch.nth(k%n).click(); await pg.wait_for_timeout(250)
            await pg.click('#nx'); await pg.wait_for_timeout(250)
        print('hint offer seen',seen['offer'],'again seen',seen['again'])
        print('prep slips',await pg.evaluate("HIST.filter(e=>e.g).map(e=>e.g+': '+e.x).slice(-4)"))
        print('confusions',await pg.evaluate("JSON.stringify(CONF).slice(0,200)"))
        # 5. vocab confusion comes back as a wrong choice
        r=await pg.evaluate("""(()=>{home();ST.chs=[2];start('vocab',{});const w=VBYG['λογος']||VOCAB[0],o=VOCAB.find(x=>x!==w&&!clash(x,w)&&x.ch<=2);confAdd('v:'+w.g,o.g);
          let n=0;for(let i=0;i<20;i++){const q=genVocab(w);const d=document.createElement('div');q.render(d,{setHint(){},finish(){}});if([...d.querySelectorAll('.choice')].some(x=>x.textContent===o.gl))n++}return [w.g,o.g,n]})()""")
        print('vocab confusion shown in 20/20?',r)
        print('look-alikes for ἀκουω:',await pg.evaluate("lookAlike(VBYG['ἀκουω'],VOCAB).slice(0,5).map(x=>x.g)"))
        # 2. paradigm: dative singular wrong (genitive ending) → named slip
        await pg.evaluate("home();ST.chs=[2];start('paradigm',{pid:'o_m'})"); await pg.wait_for_timeout(300)
        cells=await pg.evaluate("__pbCells.map(c=>[c.lbl,c.ans])")
        for i,(l,a) in enumerate(cells):
            put='ου' if l=='Dative singular' else ('ους' if l=='Accusative plural' else a)
            if l=='Accusative plural': put='οις'
            await pg.click(f'.pcell[data-i="{i}"]'); await pg.click(f'.tile[data-t="{put}"]')
        await pg.click('#chk'); await pg.wait_for_timeout(300)
        print('paradigm lines:',await pg.eval_on_selector_all('.coachline',"e=>e.map(x=>x.innerText)"))
        print('paradigm slips:',await pg.evaluate("HIST.filter(e=>e.g&&e.g.startsWith('p-')).map(e=>e.g+' '+e.x)"))
        await pg.screenshot(path='ad_para.png',full_page=True)
        # 6. warm-up: a slip from yesterday, first Practise now of the day
        await pg.evaluate("home();HIST.push({t:Date.now()-DAY,g:'p-gendat',x:'τῳ λογου'});saveHist();delete ST.warmDay;start('practise',{forceLearn:1})"); await pg.wait_for_timeout(300)
        print('warm-up tag:',await pg.locator('.warmtag').count(),'| warm list',await pg.evaluate("SES.warm.length"))
        await pg.screenshot(path='ad_warm.png')
        # 7. mode tip on a score card
        await pg.evaluate("home();start('vocab',{});SES.pts=9;SES.poss=10;scoreCard()"); await pg.wait_for_timeout(200)
        print('try test tip:',await pg.locator('#tryTest').count())
        await pg.evaluate("home();ST.mode='test';start('vocab',{});SES.pts=3;SES.poss=10;scoreCard()"); await pg.wait_for_timeout(200)
        print('learn tip:',await pg.locator('#tryLearn').count()); await pg.screenshot(path='ad_tip.png')
        await pg.click('#tryLearn'); await pg.wait_for_timeout(200); print('after tip: mode',await pg.evaluate("SES.mode+' total '+SES.total"))
        # coach list shows the new patterns
        await pg.evaluate("home();ST.chs=[2,3,4];openMistakes()"); await pg.wait_for_timeout(300); await pg.screenshot(path='ad_coach.png')
        print('ERRS',errs); await b.close()
asyncio.run(main())
