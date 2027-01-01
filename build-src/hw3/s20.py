# 20. "Tap the card to stay": only a real tap on the card's text counts — not a scroll, not another tap on an answer
s=open(OUT,encoding='utf-8').read()
a="""  const hold=e=>{if(!$('#nx'))return;clearTimeout(t);nx.classList.remove('filling');nx.querySelector('.nxfill')?.remove();
    const h=$('.holdtip');if(h)h.textContent='Staying here — press Next when you are ready';q.removeEventListener('pointerdown',hold,true)};
  q.addEventListener('pointerdown',hold,true);"""
if a not in s: raise SystemExit('NOT FOUND: hold')
s=s.replace(a,"""  let sx=0,sy=0,down=false;
  const pd=e=>{down=!e.target.closest('button,.choice,.ptile,.tile,.pcell,input,select,a,label');sx=e.clientX;sy=e.clientY};
  const pc=()=>{down=false};
  const pu=e=>{if(!down)return;down=false;if(Math.abs(e.clientX-sx)>10||Math.abs(e.clientY-sy)>10)return;hold()};
  const hold=()=>{if(!$('#nx'))return;clearTimeout(t);nx.classList.remove('filling');nx.querySelector('.nxfill')?.remove();
    const h=$('.holdtip');if(h)h.textContent='Staying here — press Next when you are ready';
    q.removeEventListener('pointerdown',pd,true);q.removeEventListener('pointerup',pu,true);q.removeEventListener('pointercancel',pc,true)};
  q.addEventListener('pointerdown',pd,true);q.addEventListener('pointerup',pu,true);q.addEventListener('pointercancel',pc,true);""",1)
s=s.replace("Tap the card to stay on this answer","Tap the question or the explanation to stay on this answer",1)
open(OUT,'w',encoding='utf-8').write(s)
print('hold fix ok')
