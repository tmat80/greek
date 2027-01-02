import asyncio,json,sys
from playwright.async_api import async_playwright
F=sys.argv[1] if len(sys.argv)>1 else 'app-ad-test.html'
JS=r"""(async()=>{ST.name='Anna Thomas';ST.games='all';const bad={},cnt={},samples={};
  const BADRE=/undefined|NaN|\[object|\bnull\b|function\s*\(|=>/;
  const sets=[[10],[9,10],[2,3,4,5,6,7,8,9,10],[5,10],[8,10],[2,10]];
  const games=Object.keys(GAMES).filter(g=>GAMES[g].gen&&!['retry'].includes(g));
  const extra=[];PARAS.forEach(p=>extra.push(['paradigm',{pid:p.id}]));['noun','verb','mix'].forEach(k=>extra.push(['dials',{kind:k}]));
  const runs=games.map(g=>[g,{}]).concat(extra);
  for(const chs of sets){ST.chs=chs;
    for(const [g,opt] of runs){if(!gameOn(g))continue;
      for(const mode of ['learn','test']){ST.mode=mode;
        try{start(g,opt)}catch(e){const k=g+' START '+String(e).slice(0,90);bad[k]=(bad[k]||0)+1;continue}
        if(!SES||SES.game!==g)continue;
        for(let i=0;i<25;i++){SES.i=i%10+1;let d;
          try{const q=fresh(GAMES[g].gen);d=document.createElement('div');d.id='t8';document.body.append(d);
            let hint=null;q.render(d,{setHint(h){hint=h},finish(){},setOk(){}});
            const tag=g+(opt.pid?':'+opt.pid:opt.kind?':'+opt.kind:'');cnt[tag]=(cnt[tag]||0)+1;
            if(hint){const h=typeof hint==='function'?hint():hint;if(BADRE.test(String(h).replace(/<[^>]*>/g,''))){bad[tag+' HINT']=(bad[tag+' HINT']||0)+1;samples[tag+' HINT']=String(h).replace(/<[^>]*>/g,'').slice(0,200)}}
            // tap answers: dials rows, then choices, then check
            d.querySelectorAll('.drow').forEach(r=>{const b=r.querySelector('button');if(b)b.click()});
            const ck=[...d.querySelectorAll('button')].find(b=>/Check/.test(b.textContent));if(ck)ck.click();
            const ch=d.querySelectorAll('.choice:not([disabled])');if(ch.length)ch[(i*7)%ch.length].click();
            // a step game (sentences): keep tapping
            for(let s=0;s<4;s++){const c2=d.querySelectorAll('.choice:not([disabled])');if(!c2.length)break;c2[0].click()}
            const txt=d.textContent;
            if(BADRE.test(txt)){bad[tag]=(bad[tag]||0)+1;samples[tag]=txt.match(/.{0,80}(undefined|NaN|\[object|\bnull\b).{0,60}/s)?.[0]||txt.slice(0,160)}
          }catch(e){const k=g+(opt.pid?':'+opt.pid:'')+': '+String(e).slice(0,100)+' @ '+((e.stack||'').split('\n')[1]||'').trim().slice(0,70);bad[k]=(bad[k]||0)+1}
          finally{if(d)d.remove();document.querySelectorAll('.modal,.dock').forEach(x=>x.remove())}}
        home()}}}
  return {bad,samples,cnt}})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/'+F); await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(300)
        r=await pg.evaluate(JS)
        print('runs:',len(r['cnt']),'questions:',sum(r['cnt'].values()))
        print('PROBLEMS:');[print(' ',k,v) for k,v in r['bad'].items()]
        print('SAMPLES:');[print(' ',k,'::',v) for k,v in r['samples'].items()]
        print('page errors:',errs[:8]); await b.close()
asyncio.run(main())
