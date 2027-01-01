import asyncio
from playwright.async_api import async_playwright
# typed from Duff pp. 100-105 (order: nom acc gen dat)
EXP={'οὑτος m':'οὑτος τουτον τουτου τουτῳ οὑτοι τουτους τουτων τουτοις','οὑτος f':'αὑτη ταυτην ταυτης ταυτῃ αὑται ταυτας τουτων ταυταις','οὑτος n':'τουτο τουτο τουτου τουτῳ ταυτα ταυτα τουτων τουτοις',
 'ἐκεινος m':'ἐκεινος ἐκεινον ἐκεινου ἐκεινῳ ἐκεινοι ἐκεινους ἐκεινων ἐκεινοις','ἐκεινος f':'ἐκεινη ἐκεινην ἐκεινης ἐκεινῃ ἐκειναι ἐκεινας ἐκεινων ἐκειναις','ἐκεινος n':'ἐκεινο ἐκεινο ἐκεινου ἐκεινῳ ἐκεινα ἐκεινα ἐκεινων ἐκεινοις',
 'ὁλος f':'ὁλη ὁλην ὁλης ὁλῃ ὁλαι ὁλας ὁλων ὁλαις'}
PERS={'ἐγω':'ἐγω ἐμε ἐμου ἐμοι ἡμεις ἡμας ἡμων ἡμιν','συ':'συ σε σου σοι ὑμεις ὑμας ὑμων ὑμιν'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(); await pg.goto('file:///home/claude/app-af-test.html'); await pg.wait_for_timeout(300)
        g=await pg.evaluate("""(()=>{const o={};for(const w of ['οὑτος','ἐκεινος','ὁλος'])for(const g of 'mfn')o[w+' '+g]=['sg','pl'].flatMap(n=>[0,3,1,2].map(c=>demForm(w,g,c,n))).join(' ');
          for(const p of ['ἐγω','συ'])o[p]=['sg','pl'].flatMap(n=>[0,3,1,2].map(c=>PERS_F[p][n][c])).join(' ');
          o.refl=['sg','pl'].flatMap(n=>[...'mfn'].flatMap(g=>[3,1,2].map(c=>'ἑαυτ'+DECL[REFL[g].d][n][c]))).join(' ');
          o.vocab=VOCAB.filter(w=>w.ch===9).length;o.chapters=CHAPTERS.join(',');return o})()""")
        bad=0
        for k,v in {**EXP,**PERS}.items():
            if g[k]!=v: bad+=1; print('MISMATCH',k,'\n app ',g[k],'\n want',v)
        print('reflexive:',g['refl']); print('Ch 9 words:',g['vocab'],'chapters',g['chapters']); print('MISMATCHES',bad); await b.close()
asyncio.run(main())
