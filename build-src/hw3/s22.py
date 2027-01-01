# 22. Flashcards in rounds of 20; each deck remembers where it stopped; later passes deal only the words still being learned
s=open(OUT,encoding='utf-8').read()
def rep9(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
rep9("""  const deck=deckIn||(opt.kind==='review'?reviewDeck():opt.kind==='starred'?shuffle(starredWords()):flashDeck(opt.kind));""",
"""  const ROUND=20,roundKind=['noun','verb','prep','adj','other','all'].includes(opt.kind);
  let deck=deckIn||(opt.kind==='review'?reviewDeck().slice(0,ROUND):opt.kind==='starred'?shuffle(starredWords()):null),R=null;
  if(!deck){   // a main deck: deal the next 20 from where this deck stopped
    const all=flashDeck(opt.kind),sig=chapterLabel()+'|'+(ST.star?1:0),wid=w=>w.lex+'|'+w.g;
    ST.fcPos=ST.fcPos||{};let P=ST.fcPos[opt.kind];
    if(!P||P.sig!==sig)P=ST.fcPos[opt.kind]={sig,pass:1,pos:0,list:null};
    let L=P.list?P.list.map(id=>all.find(w=>wid(w)===id)).filter(Boolean):all;
    if(P.pos>=L.length){   // a pass is finished: the next pass is only the words not known yet (or due again)
      const now=dayNum(),rest=all.filter(w=>{const e=SRS[w.lex];return !(e&&e[0]>=1&&e[1]>now)});
      if(rest.length){P.pass++;P.pos=0;P.list=rest.map(wid);L=rest}else L=[];
    }
    save('gk-settings',ST);
    R={P,n:L.length,start:P.pos,round:Math.floor(P.pos/ROUND)+1,rounds:Math.max(1,Math.ceil(L.length/ROUND))};
    deck=L.slice(P.pos,P.pos+ROUND);
    if(!deck.length){
      app.innerHTML=`<div class="topbar"><button class="link back" id="back" aria-label="Back">←</button><div class="ttl">🃏 Flashcards ${helpBtn('flash')}</div><div></div></div>
        <div class="qcard center"><div style="font-size:2.4rem">🌟</div><h3>You know every word in this deck for now</h3><p class="sub">Words come back in Today’s review when it is time to see them again.</p></div>
        <button class="btn primary wide" id="restart">Go through the whole deck again</button><button class="btn ghost wide" id="hm">Home</button>`;
      $('#back').onclick=home;$('#hm').onclick=home;
      $('#restart').onclick=()=>{ST.fcPos[opt.kind]={sig,pass:1,pos:0,list:null};save('gk-settings',ST);flashcards(opt)};
      return;
    }
  }
  const seenR=new Set();
  const markSeen=w=>{if(!R||seenR.has(w.lex+'|'+w.g))return;seenR.add(w.lex+'|'+w.g);R.P.pos=R.start+seenR.size;save('gk-settings',ST)};
  const roundLine=()=>R?`${R.P.pass>1?'Words still to learn · ':''}Round ${R.round} of ${R.rounds} · cards ${R.start+1}–${R.start+deck.length} of ${R.n}`:null;""")
rep9("<span class=\"sub\">${opt.kind==='review'?'due words first':chapterLabel()+' · most common first'}</span>",
     "<span class=\"sub\">${roundLine()||(opt.kind==='review'?'due words first':chapterLabel()+' · most common first')}</span>")
rep9("const knew=()=>{record('Vocab · '+w.g,true);","const knew=()=>{markSeen(w);record('Vocab · '+w.g,true);")
rep9("const missed=()=>{record('Vocab · '+w.g,false);","const missed=()=>{markSeen(w);record('Vocab · '+w.g,false);")
# end of a round
rep9("""<h3>All ${F.total} cards done!</h3>""","""<h3>${R?`Round ${R.round} done!`:`All ${F.total} cards done!`}</h3>${R?`<p class="sub">${R.start+deck.length<R.n?`${R.n-R.start-deck.length} cards left in this deck.`:R.P.pass>1?'That was the last round of words still to learn.':'That was the whole deck! Next time: only the words you are still learning.'}</p>`:''}""")
rep9("""      <button class="btn wide" id="again">Go again (shuffled)</button>""",
"""      ${roundKind?`<button class="btn ${hardWords.length?'':'primary '}wide" id="nextr">${R&&R.start+deck.length<R.n?'Next 20 →':deckIn?'Back to my deck →':'Carry on with the words still to learn →'}</button>`:'<button class="btn wide" id="again">Go again (shuffled)</button>'}""")
rep9("""    $('#again').onclick=()=>flashcards(opt,shuffle(opt.kind==='review'?reviewDeck():flashDeck(opt.kind)));""",
"""    if($('#again'))$('#again').onclick=()=>flashcards(opt,shuffle(opt.kind==='review'?reviewDeck().slice(0,20):flashDeck(opt.kind)));
    if($('#nextr'))$('#nextr').onclick=()=>flashcards(opt);""")
# help
rep9("""    <p>In Learn mode, after turning a card you can tap <b>📖 Show the paradigm</b>.</p><p>At the end you can practise just the hard ones.</p>`},""",
"""    <p>In Learn mode, after turning a card you can tap <b>📖 Show the paradigm</b>.</p>
    <p><b>Rounds of 20:</b> each deck comes 20 cards at a time. You can stop whenever you like: next time the deck carries on where you stopped. After the whole deck, the next pass only has the words you are still learning.</p><p>At the end of a round you can practise just the hard ones.</p>`},""")
open(OUT,'w',encoding='utf-8').write(s)
print('flash rounds ok')
