# 40. Teacher screen: copy the names of students whose result for a homework hasn't come in (ready to paste into WhatsApp)
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s40 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)
# the button, on the homework page under “N of M students have sent a result”
R("""<button class="link" data-a="tsec" data-s="res" style="margin-left:auto">See results →</button></div></div>""",
  """<button class="link" data-a="tsec" data-s="res" style="margin-left:auto">See results →</button></div>
          ${N&&n<N?`<div class="t3card t3row"><span><b>${N-n} not received yet</b> <span class="sub">${esc(tHwMissing(B,h.id).slice(0,4).join(', '))}${N-n>4?', …':''}</span></span><button class="t3btn" data-a="hmiss" style="margin-left:auto">📋 Copy names</button></div><div id="hmissmsg" class="sub"></div>`:''}</div>""")
R("""TA.hdup=()=>{""","""// students on the class list with no mark for this homework (same rule as the class card)
function tHwMissing(B,id){return tRows(B).filter(n=>tCell(B,n,id).val===null)}
TA.hmiss=async()=>{const B=tBatch(),h=B.hw.find(x=>x.id===TU.hwSel);if(!h)return;
  const L=tHwMissing(B,h.id),d=hwDue(h.d),el=document.getElementById('hmissmsg');
  const text=`*${h.t}*${d.txt?` — due ${d.txt}`:''}\\nNot received yet (${L.length}):\\n${L.map((n,i)=>`${i+1}. ${n}`).join('\\n')}`;
  try{await navigator.clipboard.writeText(text);if(el)el.textContent=`Copied ✓ ${L.length} name${L.length===1?'':'s'} — paste into WhatsApp or anywhere.`}
  catch(e){if(el)el.innerHTML=`Copy this:<textarea readonly rows="${Math.min(12,L.length+3)}" style="width:100%">${esc(text)}</textarea>`}};
TA.hdup=()=>{""")
open(OUT,'w',encoding='utf-8').write(s)
print('copy missing ok')
