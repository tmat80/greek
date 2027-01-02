# 45. Lighter feedback without hiding anything: no repeated “Verb:” line when the verb is already on screen,
#     tighter spacing in the feedback box, coach line with its two links on the same line.
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s45 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)
R("""if(vq&&SES.mode==='learn'&&!String(longHtml).includes(vq.lex))longHtml+=""",
  """if(vq&&SES.mode==='learn'&&!String(longHtml).includes(vq.lex)&&!(root&&(root.textContent||'').includes(vq.lex)))longHtml+=""")
R("""/* chapter groups in option lists */""","""/* feedback box: same content, tighter spacing */
.fb{padding:8px 11px}.fb p{margin:4px 0}.fb ul{margin:4px 0;padding-left:18px}.fb .tip{padding:5px 9px;margin:5px 0}
.fb .sub{font-size:.84rem;margin:3px 0;line-height:1.35}
.coachline{margin-top:6px;padding:6px 9px;font-size:.88rem;line-height:1.35}
.coachline .nchips{display:inline-flex;flex-wrap:wrap;gap:5px;margin:4px 0 0;vertical-align:middle}
.coachline .nchip{min-height:28px;padding:2px 9px;font-size:.8rem}
/* chapter groups in option lists */""")
open(OUT,'w',encoding='utf-8').write(s)
print('lighter feedback ok')
