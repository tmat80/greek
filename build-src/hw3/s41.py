# 41. Try the games: the sample is shown at 80% size inside a dashed frame with a “Preview” badge, so more fits and it looks unlike the real game
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s41 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)
R(""".tryframe iframe{display:block;width:100%;height:min(60vh,520px);border:1.5px solid rgba(0,0,0,.12);border-radius:12px;background:var(--bg)}""",
  """.tryframe{position:relative;height:min(58vh,500px);overflow:hidden;border:2px dashed rgba(0,0,0,.22);border-radius:14px;background:var(--bg)}
.tryframe iframe{display:block;border:0;width:125%;height:125%;transform:scale(.8);transform-origin:0 0;background:var(--bg)}
.tryframe::before{content:'Preview';position:absolute;top:6px;right:8px;z-index:2;padding:2px 9px;border-radius:9px;background:var(--terra);color:#fff;font-size:.66rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;pointer-events:none}""")
# inside a sample: no back arrow or ⋯ menu (the frame's own buttons do that job), which also leaves room for the badge
R("""  if(DEMO==='try'){const g=q.get('g'),c=q.get('chs');""","""  if(DEMO==='try'){document.body.classList.add('try');const g=q.get('g'),c=q.get('chs');""")
R("""/* chapter groups in option lists */""","""body.demo.try #back,body.demo.try #more{visibility:hidden}
/* chapter groups in option lists */""")
open(OUT,'w',encoding='utf-8').write(s)
print('preview size ok')
