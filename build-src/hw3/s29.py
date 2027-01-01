# 29. Practise now / Mixed Test: only question types that can be made with the chosen chapters
#     (a student with old Ch 6 tense history but chapters 2–4 chosen got "reading 'stem'" errors)
s=open(OUT,encoding='utf-8').read()
def repG(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
repG("function practisePlan(){\n  const L=[],why=[];","function practisePlan(){\n  const L=[],why=[],works=g=>{try{return !!(g&&g())}catch(e){return false}};")
repG("for(const p of activePatterns().slice(0,2)){const g=p.m.games.map(genOf).find(Boolean);",
     "for(const p of activePatterns().slice(0,2)){const g=p.m.games.map(genOf).find(x=>works(x));")
repG("for(const [k] of weakK){const m=KEYGEN.find(([p])=>k.startsWith(p));if(m){L.push([m[1](),3]);",
     "for(const [k] of weakK){const m=KEYGEN.find(([p])=>k.startsWith(p)),g=m&&m[1]();if(g&&works(g)){L.push([g,3]);")
repG("  if(!why.length)why.push('📚 A mix from your chapters');\n  return {L,why};",
     "  if(!why.length)why.push('📚 A mix from your chapters');\n  const ok=new Map();const L2=L.filter(([g])=>{if(!ok.has(g))ok.set(g,works(g));return ok.get(g)});\n  return {L:L2.length?L2:[[genVocab,1]],why};")
open(OUT,'w',encoding='utf-8').write(s)
print('plan filter ok')
