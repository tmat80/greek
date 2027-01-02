# 38. Teacher screen: “N of M have sent a result” counts the same way as the class card (students on the list with a mark),
#     and says how many results are still waiting for a name.
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s38 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)
R("""function tHwCount(B,id){return new Set(B.results.filter(r=>r.kind==='hw'&&r.hw===id).map(r=>normName(r.name))).size}""",
  """function tHwCount(B,id){return tRows(B).filter(n=>tCell(B,n,id).val!==null).length}
// results for one homework that still wait for a name (not matched to the class list, not set aside)
const tHwWaiting=(B,id)=>new Set(tUnmatched(B).filter(r=>r.hw===id).map(r=>normName(r.name))).size;""")
R("""<span class="sub">${late?late+' late':'none late'}</span><button class="link" data-a="tsec" data-s="res" style="margin-left:auto">See results →</button>""",
  """<span class="sub">${late?late+' late':'none late'}${tHwWaiting(B,h.id)?` · <b style="color:var(--terra)">${tHwWaiting(B,h.id)} waiting for a name</b>`:''}</span><button class="link" data-a="tsec" data-s="res" style="margin-left:auto">See results →</button>""")
open(OUT,'w',encoding='utf-8').write(s)
print('hw count ok')
