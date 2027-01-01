# 23. Flashcards: say so when a deck falls back to earlier chapters (e.g. Ch 4 has no new nouns)
s=open(OUT,encoding='utf-8').read()
def repA(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
repA("  if(!d.length&&!['prep','adj','other'].includes(kind))d=VOCAB.filter(w=>chUpTo(w.ch)&&(!ST.star||w.star)&&isK(w)); // e.g. Ch 4 has no nouns\n  return d.sort(",
     "  let fell=false;if(!d.length&&!['prep','adj','other'].includes(kind)){d=VOCAB.filter(w=>chUpTo(w.ch)&&(!ST.star||w.star)&&isK(w));fell=d.length>0} // e.g. Ch 4 has no nouns\n  d.sort((a,b)=>(FREQ[b.lex]||0)-(FREQ[a.lex]||0));d.fell=fell;return d;\n  return d.sort(")
repA("const kindName={","const fellNote=k=>`No new ${k==='noun'?'nouns':'verbs'} in your chapters, so these are from earlier chapters`;\n  const kindName={")
repA("    R={P,n:L.length,","    R={fell:all.fell,P,n:L.length,")
repA('      <div class="fcard" id="fc">','      ${R&&R.fell?`<p class="sub center" style="margin:0 0 8px">ℹ️ ${fellNote(opt.kind)}.</p>`:\'\'}\n      <div class="fcard" id="fc">')
repA("{label:'Nouns',sub:'With article and gender on the back',opt:{kind:'noun'}},{label:'Verbs',sub:'Including contract and compound verbs',opt:{kind:'verb'}},",
     "{label:'Nouns',sub:flashDeck('noun').fell?'No new nouns in your chapters · these are the nouns from earlier chapters':'With article and gender on the back',opt:{kind:'noun'}},{label:'Verbs',sub:flashDeck('verb').fell?'No new verbs in your chapters · these are the verbs from earlier chapters':'Including contract and compound verbs',opt:{kind:'verb'}},")
open(OUT,'w',encoding='utf-8').write(s)
print('flash fallback note ok')
