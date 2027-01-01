# 26. Homework continuity: ✕ on a finished-but-unsent card asks first; Me → "My homework" always leads back
s=open(OUT,encoding='utf-8').read()
def repD(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
# the send-first pop-up: a 4th kind, 'hide' (nothing is lost; it waits under Me)
repD("  const lose=kind!=='practise';","  const lose=kind==='retake'||kind==='new';")
repD(":`You haven’t sent this result (${L.pct}%) yet. It will wait for you on the homework screen, but it’s easy to forget.`}</p>",
     ":kind==='hide'?`You haven’t sent this result (${L.pct}%) yet. After hiding it you can still find it under <b>Me → My homework</b>.`:`You haven’t sent this result (${L.pct}%) yet. It will wait for you on the homework screen, but it’s easy to forget.`}</p>")
repD("${kind==='retake'?'Retake without sending':kind==='new'?'Open the new homework anyway':'Practise first, send later'}",
     "${kind==='retake'?'Retake without sending':kind==='new'?'Open the new homework anyway':kind==='hide'?'Hide it anyway':'Practise first, send later'}")
repD("kind==='retake'?'Now retake →':kind==='new'?'Now open the new homework →':'Now practise →'",
     "kind==='retake'?'Now retake →':kind==='new'?'Now open the new homework →':kind==='hide'?'Now hide it':'Now practise →'")
repD("  if($('#hwhide'))$('#hwhide').onclick=()=>{ST.hwHide=ST.hw.id;save('gk-settings',ST);home()};",
     "  if($('#hwhide'))$('#hwhide').onclick=()=>hwSendFirst(()=>{ST.hwHide=ST.hw.id;save('gk-settings',ST);home()},'hide');")
# Me → My homework
repD("""      <button class="tileb" id="hwPasteBtn">""","""      ${ST.hw?(()=>{const h=ST.hw,P=hwProg(),L=P.last,n=h.p.length,k=hwDoneCount(),d=hwDue(h.d);
        const st=P.done&&L?`${L.pct}% · ${L.sent?'sent ✓':'<b style="color:var(--terra)">not sent yet</b>'}`:`${n>1?`${k} of ${n} parts done`:'not done yet'}${d.txt?` · due ${d.txt}`:''}`;
        return `<button class="tileb" id="myHwBtn"><span class="ic">📝</span><span class="tt"><b>My homework: ${esc(h.t)}</b><small>${st}</small></span><span class="chevr">›</span></button>`})():''}
      <button class="tileb" id="hwPasteBtn">""")
repD("  if($('#hwPasteBtn'))$('#hwPasteBtn').onclick=pasteHomeworkSheet;","  if($('#hwPasteBtn'))$('#hwPasteBtn').onclick=pasteHomeworkSheet;\n  if($('#myHwBtn'))$('#myHwBtn').onclick=()=>{delete ST.hwHide;save('gk-settings',ST);homeworkScreen()};")
open(OUT,'w',encoding='utf-8').write(s)
print('my homework ok')
