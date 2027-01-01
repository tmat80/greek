# 21. Never get stuck between questions: if a question can't be built, try another one. Keep a small problem log on the phone.
s=open(OUT,encoding='utf-8').read()
def rep8(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
rep8("function later(fn,ms){","""/* problem log (last 20, on this phone only) — so a hidden error can be sent to the teacher */
const ERRS=(()=>{try{const e=JSON.parse(localStorage.getItem('gk-errs'));return Array.isArray(e)?e:[]}catch(e){return []}})();
function logErr(e,where){try{const st=String((e&&e.stack)||'').split('\\n').slice(0,3).map(x=>x.trim()).join(' | ');
  ERRS.push({t:Date.now(),w:where||'',m:String((e&&e.message)||e).slice(0,200),s:st.slice(0,300),g:SES&&SES.game,ch:(ST.chs||[]).join(',')});while(ERRS.length>20)ERRS.shift();save('gk-errs',ERRS)}catch(x){}}
window.addEventListener('error',ev=>logErr(ev.error||ev.message,'page'));
function problemReport(){return ['⚠ Greek app problem report · '+(ST.name||'Student'),devTag(),...ERRS.slice(-8).map(e=>`${whenStr(e.t)} · ${e.w} · ${e.g||'-'} · ch ${e.ch}\\n${e.m}\\n${e.s}`)].join('\\n')}
function later(fn,ms){""")
rep8("""  SES.i++;
  saveResume();
  play(SES.opt.list?SES.opt.list[SES.i-1]:backDue()||fresh(GAMES[SES.game].gen));
}""","""  SES.i++;
  saveResume();
  if(SES.opt.list){try{play(SES.opt.list[SES.i-1])}catch(e){logErr(e,'play list');home()}return}
  for(let t=0;t<8;t++){
    let q=null;
    try{q=(t===0&&backDue())||fresh(GAMES[SES.game].gen);if(!q||typeof q.render!=='function')throw new Error('no question made')}catch(e){logErr(e,'make question');continue}
    try{play(q);return}catch(e){logErr(e,'show question')}
  }
  toast('Something went wrong here. Please try another game.');home();
}""")
# the warm-up must never break Practise now
rep8("  if(SES.i<=SES.warm.length){const q=SES.warm[SES.i-1]();q._warm=1;return q}","  if(SES.i<=SES.warm.length){try{const q=SES.warm[SES.i-1]();if(q){q._warm=1;return q}}catch(e){}}")
# warm-up: skip generators that cannot make a question with this student's chapters
rep8("    if(g&&!out.includes(g))out.push(g);if(out.length>=3)break}\n  return out.slice(0,3);","    if(g&&!out.includes(g))out.push(g);if(out.length>=3)break}\n  return out.filter(g=>{try{return !!g()}catch(e){return false}}).slice(0,3);")
s=s.replace("const m=TAG2M[e.g];const g=m&&m.games.map(genOf).find(Boolean);if(g&&!out.includes(g))out.push(g);if(out.length>=3)break}",
            "const m=TAG2M[e.g];const g=m&&m.games.map(genOf).find(x=>{try{return x&&x()}catch(er){return false}});if(g&&!out.includes(g))out.push(g);if(out.length>=3)break}",1)
# Me → Settings: only shown when something went wrong
rep8("""        <label class="lbl">Pace in Learn mode</label>""","""        ${ERRS.length?`<div class="card" style="border:1.5px solid var(--gold);margin:0 0 12px;padding:12px"><b>⚠ The app ran into ${ERRS.length} problem${ERRS.length>1?'s':''}</b><p class="sub" style="margin:4px 0 8px">Please send this to your teacher. It helps fix the app.</p>
          <button class="btn wide" onclick="shareText(problemReport(),document.getElementById('errmsg'))">📋 Copy problem report</button><p class="sub" id="errmsg"></p>
          <button class="link" onclick="ERRS.length=0;save('gk-errs',ERRS);home()">Clear</button></div>`:''}
        <label class="lbl">Pace in Learn mode</label>""")
open(OUT,'w',encoding='utf-8').write(s)
print('safety step ok')
