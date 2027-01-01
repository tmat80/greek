# 25. Homework: warn before practise / retake / a new homework when the result has not been sent yet
s=open(OUT,encoding='utf-8').read()
def repC(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
repC("function hwFinalCard(){","""/* ask before leaving an unsent homework result. retake/replace = the result would be lost; practise = it waits on the homework screen */
function hwSendFirst(go,kind){
  const P=ST.hwP,L=P&&P.last;if(!L||L.sent)return go();
  const lose=kind!=='practise';
  const o=document.createElement('div');o.className='modal center-m';
  o.innerHTML=`<div class="sheet dlg"><h3 style="margin:0 0 8px">📤 Send your result first?</h3>
    <p style="margin:0 0 14px">${lose?`You haven’t sent this result (${L.pct}%) yet. ${kind==='retake'?'If you retake now, it will be replaced by the new attempt':'If you open the new homework now, this result will be gone'} and your teacher won’t see it.`
      :`You haven’t sent this result (${L.pct}%) yet. It will wait for you on the homework screen, but it’s easy to forget.`}</p>
    <button class="btn primary wide" id="sf1">📤 Send it now</button>
    <button class="btn wide" id="sf2" style="margin-top:8px">${kind==='retake'?'Retake without sending':kind==='new'?'Open the new homework anyway':'Practise first, send later'}</button>
    <p class="center sub" id="sfmsg" style="margin:8px 0 0"></p></div>`;
  document.body.append(o);
  o.querySelector('#sf1').onclick=async()=>{L.sent=1;save('gk-settings',ST);await shareText(L.text,o.querySelector('#sfmsg'));
    o.querySelector('#sf1').style.display='none';o.querySelector('#sf2').textContent=kind==='retake'?'Now retake →':kind==='new'?'Now open the new homework →':'Now practise →';o.querySelector('#sf2').classList.add('primary')};
  o.querySelector('#sf2').onclick=()=>{o.remove();go()};
  o.addEventListener('click',e=>{if(e.target===o)o.remove()});
}
function hwFinalCard(){""")
repC("  $('#hwsend').onclick=()=>shareText(L.text,$('#sharemsg'));\n  $('#again').onclick=hwRetake;\n  if($('#hwmiss'))$('#hwmiss').onclick=()=>start('retry',{forceLearn:1,list:HW_MISSQ.map(m=>m.q)});\n  $('#hwlearn').onclick=()=>hwPractise(wk);\n  $('#hm').onclick=()=>{if(ST.hwNext){hwSet(ST.hwNext);save('gk-settings',ST)}home()};",
"""  $('#hwsend').onclick=()=>{L.sent=1;save('gk-settings',ST);shareText(L.text,$('#sharemsg'))};
  $('#again').onclick=()=>hwSendFirst(hwRetake,'retake');
  if($('#hwmiss'))$('#hwmiss').onclick=()=>hwSendFirst(()=>start('retry',{forceLearn:1,list:HW_MISSQ.map(m=>m.q)}),'practise');
  $('#hwlearn').onclick=()=>hwSendFirst(()=>hwPractise(wk),'practise');
  $('#hm').onclick=()=>{if(ST.hwNext)hwSendFirst(()=>{hwSet(ST.hwNext);save('gk-settings',ST);home()},'new');else home()};""")
repC("  $('#share').onclick=()=>shareCard(card);\n  window.scrollTo(0,0);\n}\n\n/* ---- the coach report","  $('#share').onclick=()=>{L.sent=1;save('gk-settings',ST);shareCard(card)};\n  window.scrollTo(0,0);\n}\n\n/* ---- the coach report")
repC("  if($('#hwagain2'))$('#hwagain2').onclick=hwRetake;","  if($('#hwagain2'))$('#hwagain2').onclick=()=>hwSendFirst(hwRetake,'retake');")
open(OUT,'w',encoding='utf-8').write(s)
print('send-first ok')
s=open(OUT,encoding='utf-8').read()
repC("  if(ST.hw&&!(P&&P.done)){ST.hwNext=h;ST.hwAsk=1;save('gk-settings',ST);return true}",
     "  if(ST.hw&&!(P&&P.done)){ST.hwNext=h;ST.hwAsk=1;save('gk-settings',ST);return true}\n  if(P&&P.done&&P.last&&!P.last.sent){ST.hwNext=h;save('gk-settings',ST);return true}   // finished but not sent: the new one waits behind the banner")
repC("  if($('#hwnext'))$('#hwnext').onclick=()=>{hwSet(ST.hwNext);save('gk-settings',ST);homeworkScreen()};",
     "  if($('#hwnext'))$('#hwnext').onclick=()=>hwSendFirst(()=>{hwSet(ST.hwNext);save('gk-settings',ST);homeworkScreen()},'new');")
open(OUT,'w',encoding='utf-8').write(s)
print('new-homework guard ok')
