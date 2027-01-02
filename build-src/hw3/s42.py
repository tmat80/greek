# 42. Me: the homework tiles get their own “Homework” heading (current homework, paste a link, the how-to video)
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s42 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)
a0="""      ${ST.hw?(()=>{const h=ST.hw,P=hwProg(),L=P.last,n=h.p.length,k=hwDoneCount(),d=hwDue(h.d);"""
i=s.find(a0);assert i>0
j=s.find("""      <button class="tileb" id="weakBtn">""",i);assert j>0
block=s[i:j]
assert 'hwPasteBtn' in block and block.count('<button')==2
block=block.replace('<span class="ic">📝</span><span class="tt"><b>Paste a homework link','<span class="ic">🔗</span><span class="tt"><b>Paste a homework link');assert '🔗' in block
s=s[:i]+s[j:]
hw=block+"""      <button class="tileb" data-vid="homework"><span class="ic">▶️</span><span class="tt"><b>How homework works</b><small>${VID_INFO.homework.d}</small></span><span class="chevr">›</span></button>\n"""
R("""      <div class="ngrp">Settings</div>""","""      <div class="ngrp">Homework</div>\n"""+hw+"""      <div class="ngrp">Settings</div>""")
open(OUT,'w',encoding='utf-8').write(s)
print('homework group ok')
