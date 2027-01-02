import asyncio
from playwright.async_api import async_playwright
# Duff p.113, order nom acc gen dat; accents only on ἥ ὅ οἵ αἵ
EXP={'m':'ὁς ὁν οὑ ᾡ οἵ οὑς ὡν οἱς','f':'ἥ ἡν ἡς ᾑ αἵ ἁς ὡν αἱς','n':'ὅ ὅ οὑ ᾡ ἁ ἁ ὡν οἱς'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(); await pg.goto('file:///home/claude/app-ag-test.html'); await pg.wait_for_timeout(300)
        g=await pg.evaluate("""(()=>{const o={};for(const g of 'mfn')o[g]=['sg','pl'].flatMap(n=>[0,3,1,2].map(c=>REL[g][n][c])).join(' ');
          const V=l=>{const v=VBY[l];return tensesOf(v).map(t=>t.id+':'+verbForm(v,0,t.id)+'/'+verbForm(v,5,t.id)).join(' ')};
          o.verbs=['ἐγγιζω','ἡγεομαι','θαυμαζω','θεραπευω','καθευδω'].map(l=>l+' → '+V(l)).join('\\n');
          o.nouns=['ἀληθεια','Πιλατος'].map(l=>[0,3,1,2].map(c=>nform(NBY[l],c,'sg')).join(' ')).join(' | ');
          o.preps=PREPS.filter(p=>p.ch===10).map(p=>p.lex+'+'+p.c).join(', ');o.words=VOCAB.filter(w=>w.ch===10).length;o.chs=CHAPTERS.join(',');return o})()""")
        bad=sum(g[k]!=v for k,v in EXP.items())
        for k,v in EXP.items():
            if g[k]!=v: print('MISMATCH',k,g[k],'want',v)
        print(g['verbs']); print(g['nouns']); print(g['preps']); print('Ch10 words',g['words'],'chapters',g['chs']); print('MISMATCHES',bad); await b.close()
asyncio.run(main())
