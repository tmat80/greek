# 31. Front-page "Homework done" card: say whether the result was sent (it said "Send result again" even when it never was)
s=open(OUT,encoding='utf-8').read()
a="<small>Attempt ${L.att||1} · ${L.pts}/${L.poss}${d.txt?` · due ${d.txt}`:''}</small></span><button class=\"link hwx\" id=\"hwhide\" aria-label=\"Hide\">✕</button></div>\n      <div class=\"row2\"><button class=\"btn primary\" id=\"hwresend\">📤 Send result again</button>"
if a not in s: raise SystemExit('NOT FOUND: hwdone card')
s=s.replace(a,"<small>Attempt ${L.att||1} · ${L.pts}/${L.poss}${d.txt?` · due ${d.txt}`:''}${L.sent?' · sent ✓':' · <b style=\"color:var(--terra)\">not sent yet</b>'}</small></span><button class=\"link hwx\" id=\"hwhide\" aria-label=\"Hide\">✕</button></div>\n      <div class=\"row2\"><button class=\"btn primary\" id=\"hwresend\">📤 ${L.sent?'Send result again':'Send result'}</button>",1)
open(OUT,'w',encoding='utf-8').write(s)
print('done card ok')
