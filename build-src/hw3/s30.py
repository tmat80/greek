# 30. Attributive / predicative: the explanation fits the wrong choice (wrong adjective, wrong number, or wrong construction)
s=open(OUT,encoding='utf-8').read()
def repH(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
repH("    else{const a2=pick(adjPool().filter(x=>x!==a&&adjFits(x,n)&&!x.noArt&&x.lex!=='πολυς'&&x.lex!=='ἰδιος'));if(a2){const e2=aEn(a2,num);more=[`The ${e2} ${w}`,`The ${w} ${num==='sg'?'is':'are'} ${e2}`]}}",
     "    let a2=null;\n    if(n.sgOnly){a2=pick(adjPool().filter(x=>x!==a&&adjFits(x,n)&&!x.noArt&&x.lex!=='πολυς'&&x.lex!=='ἰδιος'));if(a2){const e2=aEn(a2,num);more=[`The ${e2} ${w}`,`The ${w} ${num==='sg'?'is':'are'} ${e2}`]}}")
repH("""        const wrongNum=!ok&&more.includes(b.dataset.o)&&!n.sgOnly;
        const exp=(wrongNum?`<p class="tip">💡 Check the number: <span class="gk">${nf}</span> is ${num==='sg'?'singular':'plural'}.</p>`:'')+(pred?""",
"""        const ch=b.dataset.o,wrongNum=!ok&&more.includes(ch)&&!n.sgOnly,wrongAdj=!ok&&more.includes(ch)&&!!a2;
        const chosePred=ch===predEn||ch===more[1],orderOK=!ok&&chosePred===pred;   // the construction was read correctly
        const adjTip=wrongAdj?`<p class="tip">💡 Check the adjective: <span class="gk">${af}</span> means “${esc(ae)}”. “${esc(aEn(a2,num))}” would be <span class="gk">${aform(a2,g,0,num)}</span>.</p>`:'';
        const numTip=wrongNum?`<p class="tip">💡 Check the number: <span class="gk">${nf}</span> is ${num==='sg'?'singular':'plural'}.</p>`:'';
        const exp=orderOK?`${adjTip}${numTip}<p>“${esc(right)}.” You read the word order correctly: it is <b>${pred?'predicative':'attributive'}</b>. Only the ${wrongAdj?'adjective':'number'} was wrong.</p>`
          :adjTip+numTip+(pred?""")
repH("""        showFb(root,ok,exp+'<p class="sub">Test: delete the adjective. Still makes sense → attributive. Doesn’t → predicative.</p>',`<p>Answer: “${esc(right)}”</p>`);
        if(!ok&&!wrongNum)slip(root,'attrpred',`${gk} = ${right}`);""",
"""        showFb(root,ok,exp+(orderOK?'':'<p class="sub">Test: delete the adjective. Still makes sense → attributive. Doesn’t → predicative.</p>'),`<p>Answer: “${esc(right)}”</p>`);
        if(!ok&&!orderOK)slip(root,'attrpred',`${gk} = ${right}`);
        if(wrongAdj&&VBYG[a.lex])record('Vocab · '+a.lex,false);""")
open(OUT,'w',encoding='utf-8').write(s)
print('attrpred feedback ok')
