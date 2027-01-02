import sys,re
SRC,OUT=sys.argv[1],sys.argv[2]
s=open(SRC,encoding='utf-8').read()
D='/home/claude/hw3/'
def rep(a,b,count=1):
    global s
    n=s.count(a)
    if n<1: raise SystemExit('NOT FOUND: '+a[:90])
    s=s.replace(a,b,count)

# 1. the module: password + check code kept, everything else new
a=s.index('/* ================= HOMEWORK 2.0 · SHORT CHECK CODE · TEACHER TAB =================')
b=s.index('/* ================= VIDEOS (setup guide + app tour) =================')
mod=open(D+'p0_keep.js').read().replace('HOMEWORK 2.0 · SHORT CHECK CODE · TEACHER TAB','HOMEWORK · SHORT CHECK CODE · TEACHER SCREEN')
mod+=open(D+'p1_student.js').read()+open(D+'p2_data.js').read()+open(D+'p3_teacher.js').read()
s=s[:a]+mod+'\n'+s[b:]

# 2. styles
i=s.index('</style>')
s=s[:i]+open(D+'p4.css').read()+s[i:]

# 3. preview mode: nothing is saved
rep("function save(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}",
    "var DEMO=(()=>{try{return new URLSearchParams(location.search).get('demo')}catch(e){return null}})();\nfunction save(k,v){if(DEMO)return;try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}")
rep("  if(ST.hwPreview&&!SES)hwEndPreview();\n","  if(DEMO)return demoBoot();\n")
rep("readHomework();\nhome();\n</script>","if(DEMO)demoBoot();else{readHomework();home();}\n</script>")

# 4. all games on for everyone; the per-phone game switches go
rep("    sound:    false,  // 🗣️ Sound It Out (Erasmian pronunciation) — hidden for now","    sound:    true,   // 🗣️ Sound It Out (Erasmian pronunciation)")
rep("    why:      false,  // 🔍 Why Is It That? — hidden for now","    why:      true,   // 🔍 Why Is It That?")
rep("const teacherOn=id=>{const o=ST.gamesOn||{};if(id in o)return o[id];return TEACHER.games[id]!==false};","const teacherOn=id=>TEACHER.games[id]!==false;")
a=s.index('function teacherMenu(){');b=s.index('function chooser(game)')
s=s[:a]+r'''function teacherMenu(){
  const o=document.createElement('div');o.className='modal';
  o.innerHTML=`<div class="sheet"><button class="x" aria-label="Close">✕</button><h3>🔒 Teacher</h3>
    ${teacherOK()?`<div class="tunlock"><b>🧑‍🏫 The teacher screen is on</b><p class="sub">Homework, results, class and settings.</p><button class="btn primary wide" id="topen">Open the teacher screen</button></div>`
      :`<div class="tunlock"><b>🧑‍🏫 Teacher screen</b><p class="sub">Homework, results, class and settings. Works best on a computer.</p><label class="lbl" for="tpw">Password</label><input type="password" id="tpw" autocomplete="current-password"><button class="btn primary wide" id="tgo" style="margin-top:8px">Open the teacher screen</button><p class="sub" id="tpmsg"></p></div>`}
    </div>`;
  if(o.querySelector('#topen'))o.querySelector('#topen').onclick=()=>{o.remove();ST.tab='teacher';save('gk-settings',ST);home()};
  if(o.querySelector('#tgo')){const go=()=>{const m=o.querySelector('#tpmsg');m.textContent='Checking…';setTimeout(()=>{if(teacherUnlock(o.querySelector('#tpw').value)){o.remove();ST.tab='teacher';save('gk-settings',ST);home()}else{m.textContent='That password isn’t right.'}},30)};
    o.querySelector('#tgo').onclick=go;o.querySelector('#tpw').onkeydown=e=>{if(e.key==='Enter')go()}}
  o.addEventListener('click',e=>{if(e.target===o||e.target.closest('.x')){o.remove();home()}});
  document.body.append(o);
}

'''+s[b:]

# 5. "spicy" is now "with endings"
rep("{label:'🌶️ '+base.replace(/^📝 |^📖 /,'')+' — spicy',sub:'Real forms: ἀκουομεν → “we hear”, λογων → “of the words”. Word + ending!',opt:{spicy:true}}",
    "{label:'🔤 '+base.replace(/^📝 |^📖 /,'')+' — with endings',sub:'Real forms: ἀκουομεν → “we hear”, λογων → “of the words”. Word + ending!',opt:{spicy:true}}")
rep("{label:`🌶️ ⏱ ${TEACHER.sprintSeconds}-second spicy sprint`,sub:'Real forms, against the clock.',opt:{sprint:TEACHER.sprintSeconds,spicy:true}}",
    "{label:`🔤 ⏱ ${TEACHER.sprintSeconds}-second sprint with endings`,sub:'Real forms, against the clock.',opt:{sprint:TEACHER.sprintSeconds,spicy:true}}")
rep("{label:'🌶️ '+base.replace(/^📝 |^📖 /,'')+' — spicy',sub:'Any case and number",
    "{label:'🔤 '+base.replace(/^📝 |^📖 /,'')+' — with endings',sub:'Any case and number")
rep("{label:`🌶️ ⏱ ${TEACHER.sprintSeconds}-second spicy sprint`,sub:'Any case and number, against the clock.'",
    "{label:`🔤 ⏱ ${TEACHER.sprintSeconds}-second sprint with endings`,sub:'Any case and number, against the clock.'")
s=s.replace("SES.opt.spicy?' (spicy)':''","SES.opt.spicy?' (with endings)':''")
rep("SES.opt.spicy?' 🌶️ spicy':''","SES.opt.spicy?' · with endings':''")
rep('<p class="prompt">What does this form mean? 🌶️</p>','<p class="prompt">What does this form mean?</p>')
rep('<p><b>🌶️ Spicy</b> shows real forms instead','<p><b>🔤 With endings</b> shows real forms instead')
rep('<p><b>🌶️ Spicy</b> shows other cases','<p><b>🔤 With endings</b> shows other cases')
s=s.replace('/* ---- Vocab Quiz, spicy:','/* ---- Vocab Quiz, with endings:')
left=[m.start() for m in re.finditer(r'🌶|[Ss]picy(?!\b)|— spicy|spicy sprint| spicy',s)]

# 6. Gender Blitz: a timer in homework only when the teacher chose one
rep("const timed=SES.mode==='test'&&!SES.sprint,secs=TEACHER.genderSecondsPerWord;",
    "const timed=SES.opt&&SES.opt.hw?!!SES.opt.clock:(SES.mode==='test'&&!SES.sprint),secs=(SES.opt&&SES.opt.clock)||TEACHER.genderSecondsPerWord;")

# 7. a time limit per question for Vocab Quiz in homework (running out counts as wrong)
rep("      SES.pts+=p;SES.poss+=poss;\n","      SES.pts+=p;SES.poss+=poss;\n      {const tb=document.querySelector('#q > .tbar i');if(tb)tb.style.animationPlayState='paused'}\n")
rep("  q.render($('#q'),api);\n","""  q.render($('#q'),api);
  if(SES.opt&&SES.opt.qclock&&SES.game!=='gender'&&SES.game!=='dials'&&SES.mode==='test'){const s2=SES.opt.qclock,qr=$('#q');
    qr.insertAdjacentHTML('afterbegin',`<div class="tbar"><i style="animation-duration:${s2}s"></i></div>`);
    later(()=>{if(finished)return;qr.querySelectorAll('button').forEach(b=>b.disabled=true);
      const fb=qr.querySelector('.fb');if(fb){fb.className='fb bad show';fb.innerHTML='<p>⏱ Too slow!</p>'}
      api.finish(0,1,'(too slow)',{badDelay:1600})},s2*1000)}
""")

# 8. Ending Rain as homework: a fixed number of drops, no lives, mark = right out of all drops
rep("  const K=RAIN_KINDS[opt.kind],test=ST.mode==='test';","  const K=RAIN_KINDS[opt.kind],test=!!opt.forceTest||ST.mode==='test',hwN=opt.hwN||0;")
rep("SES={game:'rain',mode:ST.mode,opt,","SES={game:'rain',mode:test?'test':ST.mode,opt,")
rep("lives:test?3:Infinity,","lives:hwN?Infinity:test?3:Infinity,spawned:0,")
rep("    $('#lives').textContent=test?'❤️'.repeat(Math.max(0,R.lives))+'🤍'.repeat(Math.max(0,3-R.lives)):'📖 practice'};",
    "    $('#lives').textContent=hwN?`${SES.poss} / ${hwN}`:test?'❤️'.repeat(Math.max(0,R.lives))+'🤍'.repeat(Math.max(0,3-R.lives)):'📖 practice'};")
rep("    const it=newItem(),el=document.createElement('div');","    if(hwN&&R.spawned>=hwN)return;R.spawned++;\n    const it=newItem(),el=document.createElement('div');")
rep("    drawStats();\n    if(R.lives<=0)end();","    drawStats();\n    if(R.lives<=0||(hwN&&SES.poss>=hwN))end();")
rep("    if(!R.drops.length||(R.drops.length<maxDrops&&newest&&newest.y>gapNeed))spawn();","    if((!R.drops.length||(R.drops.length<maxDrops&&newest&&newest.y>gapNeed))&&!(hwN&&R.spawned>=hwN))spawn();")

# 9. Prepositions: "Finish the phrase only"
rep("const T=kind==='pics'?[qPicToPrep,qPicToPrep,qPhraseToPic]:","const T=kind==='build'?[qBuildPhrase]:kind==='pics'?[qPicToPrep,qPicToPrep,qPhraseToPic]:")

# 10. My coach: send the report to the teacher
rep("      ${fixed.length?`<p class=\"fixedline\">✅ Fixed lately: ${fixed.map(p=>p.m.t.toLowerCase()).join(' · ')}</p>`:''}</div>",
    "      ${fixed.length?`<p class=\"fixedline\">✅ Fixed lately: ${fixed.map(p=>p.m.t.toLowerCase()).join(' · ')}</p>`:''}\n      ${act.length?`<div><button class=\"btn primary wide\" data-coachsend=\"\">📤 Send my coach report to my teacher</button><p class=\"sub coachmsg\">Opens WhatsApp with a short text, like a result.</p></div>`:''}</div>")

# 11. Me: paste a homework link
rep('      <button class="tileb" id="weakBtn">','      <button class="tileb" id="hwPasteBtn"><span class="ic">📝</span><span class="tt"><b>Paste a homework link</b><small>If a homework link opened in your browser instead of this app</small></span><span class="chevr">›</span></button>\n      <button class="tileb" id="weakBtn">')
rep("  if($('#weakBtn'))$('#weakBtn').onclick=weak;","  if($('#weakBtn'))$('#weakBtn').onclick=weak;\n  if($('#hwPasteBtn'))$('#hwPasteBtn').onclick=pasteHomeworkSheet;")

open(OUT,'w',encoding='utf-8').write(s)
print('ok', len(s), 'spicy left at', left[:5])

# 13. students see the main games; the rest sit under "More games" (Me → Settings → Games: All games)
s=open(OUT,encoding='utf-8').read()
def rep2(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:90])
    s=s.replace(a,b,1)
rep2("const gameOn=id=>teacherOn(id)&&(!GAMES[id]||!GAMES[id].ch||hasCh(GAMES[id].ch));",
"""const gameOn=id=>teacherOn(id)&&(!GAMES[id]||!GAMES[id].ch||hasCh(GAMES[id].ch));
/* the main games every student sees; the others wait under "More games" unless the student picks All games in Me */
const APP_CORE=['flash','vocab','gender','verbs','sorter','rain','partner','paradigm','dials','preps','agree','tense','tmachine','moodspot','sentence','why','tmean','mixed'];
const shownOn=id=>gameOn(id)&&(ST.games==='all'||APP_CORE.includes(id));
let MORE_OPEN=false;""")
rep2("const on=new Proxy({},{get:(_,k)=>gameOn(k)}),L=[];","const on=new Proxy({},{get:(_,k)=>shownOn(k)}),L=[];")
rep2("const notesOn=()=>NOTES.filter(n=>hasCh(n.ch)&&(n.id!=='sound'||teacherOn('sound')));","const notesOn=()=>NOTES.filter(n=>hasCh(n.ch)&&(n.id!=='sound'||shownOn('sound')));")
rep2("[top>=6&&gameOn('why')?'why':'subjobj','Read sentences']","[top>=6&&shownOn('why')?'why':'sentence','Read sentences']")
rep2("const L=startSteps().filter(([g])=>g==='notes'||GAMES[g]&&gameOn(g));","const L=startSteps().filter(([g])=>g==='notes'||GAMES[g]&&shownOn(g));")
rep2("const hubOn=h=>HUBS[h].subs.some(gameOn);","const hubOn=h=>HUBS[h].subs.some(shownOn);")
rep2("const itemOn=x=>x.startsWith('hub:')?hubOn(x.slice(4)):!!GAMES[x]&&gameOn(x);","const itemOn=x=>x.startsWith('hub:')?hubOn(x.slice(4)):!!GAMES[x]&&shownOn(x);")
rep2("const n=hub?HUBS[x.slice(4)].subs.filter(gameOn).length:0;","const n=hub?HUBS[x.slice(4)].subs.filter(shownOn).length:0;")
rep2("const H=HUBS[h],L=H.subs.filter(gameOn);","const H=HUBS[h],L=H.subs.filter(shownOn);")
rep2("const genOf=game=>{const n=GAMEGEN[game];return n&&gameOn(game)?window[n]||eval(n):null};","const genOf=game=>{const n=GAMEGEN[game];return n&&shownOn(game)?window[n]||eval(n):null};")
rep2("    body=head('Games')+GROUPS_B.map(G=>{const L=G.items.filter(itemOn);return L.length?`<div class=\"ngrp\">${G.t}</div><div class=\"tilesb\">${L.map(tileB).join('')}</div>`:''}).join('');",
"""    body=head('Games')+GROUPS_B.map(G=>{const L=G.items.filter(itemOn);return L.length?`<div class="ngrp">${G.t}</div><div class="tilesb">${L.map(tileB).join('')}</div>`:''}).join('');
    const hid=Object.keys(GAMES).filter(id=>gameOn(id)&&!shownOn(id)&&!['retry','practise'].includes(id));
    if(hid.length)body+=MORE_OPEN?`<div class="ngrp">More games</div><div class="tilesb">${hid.map(tileB).join('')}</div><button class="btn ghost wide" id="lessG" style="margin-top:8px">Show fewer games</button>`
      :`<div class="tilesb" style="margin-top:14px"><button class="tileb" id="moreG"><span class="ic">➕</span><span class="tt"><b>More games (${hid.length})</b><small>Extra practice. To always show them: Me → Settings → Games</small></span><span class="chevr">›</span></button></div>`;""")
rep2("  app.querySelectorAll('.tileb[data-item]').forEach(b=>b.onclick=()=>{const x=b.dataset.item;x.startsWith('hub:')?hubScreen(x.slice(4)):launch(x)});",
"""  app.querySelectorAll('.tileb[data-item]').forEach(b=>b.onclick=()=>{const x=b.dataset.item;x.startsWith('hub:')?hubScreen(x.slice(4)):launch(x)});
  if($('#moreG'))$('#moreG').onclick=()=>{MORE_OPEN=true;home()};
  if($('#lessG'))$('#lessG').onclick=()=>{MORE_OPEN=false;home();window.scrollTo(0,0)};""")
rep2("""        <label class="lbl">Daily goal</label>""","""        <label class="lbl">Games</label><div class="seg sm" data-set="games">${[['core','Main games'],['all','All games']].map(([v,l])=>`<button data-v="${v}" class="${(ST.games||'core')===v?'on':''}">${l}</button>`).join('')}</div>
        <p class="sub" style="margin:4px 0 10px">Main games keeps the list short. All games adds ${Object.keys(GAMES).filter(id=>teacherOn(id)&&!APP_CORE.includes(id)&&!['retry','practise'].includes(id)).length} extra practice games.</p>
        <label class="lbl">Daily goal</label>""")
s=s.replace('<span class="hubn">${n} games ›</span>','<span class="hubn">${n} game${n===1?\'\':\'s\'} ›</span>',1)
open(OUT,'w',encoding='utf-8').write(s)
print('core games step ok')

# 14. "Retry my mistakes" after Ending Rain and after sprints too
s=open(OUT,encoding='utf-8').read()
def rep3(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:90])
    s=s.replace(a,b,1)
rep3("if(poss>0&&p<poss&&!SES.sprint){SES.missQ=SES.missQ||[];","if(poss>0&&p<poss){SES.missQ=SES.missQ||[];")
rep3("""  ${(SES.missQ||[]).length&&SES.game!=='rain'?`<button class="btn primary wide" id="retry">🔁 Retry my mistakes (${SES.missQ.length})</button>
    <details""","""  ${(SES.missQ||[]).length?`<button class="btn primary wide" id="retry">🔁 Retry my mistakes (${SES.missQ.length})</button>`:''}
  ${(SES.missQ||[]).length&&SES.game!=='rain'?`<details""")
# a missed drop becomes an ordinary question to retry: the same word and the same buttons, no clock
rep3("function rainGame(opt){","""function rainRetryQ(it,K){return {key:it.key,render(root,api){
  root.innerHTML=`<p class="prompt">${esc(K.label)}</p><div class="gk big">${it.form}</div>
    <div class="choices" style="display:grid;gap:8px;grid-template-columns:repeat(${K.cols||(K.buckets.length>4?3:K.buckets.length)},1fr)">${K.buckets.map(b=>`<button class="choice" data-v="${b.v}">${b.t}</button>`).join('')}</div><div class="fb"></div>`;
  let done=false;
  root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{if(done)return;done=true;const ok=it.ok.has(b.dataset.v);
    root.querySelectorAll('.choice').forEach(x=>{x.disabled=true;if(!ok&&it.ok.has(x.dataset.v))x.classList.add('missed')});b.classList.add(ok?'ok':'bad');
    if(!ok)showFb(root,false,`<p>${it.note}</p>`,`<p>${it.note}</p>`);
    api.finish(ok?1:0,1,ok?null:it.note.replace(/<[^>]+>/g,''),{okDelay:300,badDelay:2200,always:true})});
}}}
function rainGame(opt){""")
rep3("      SES.misses.push(d.it.note.replace(/<[^>]+>/g,'')+(v==null?' (landed)':''));",
"""      SES.misses.push(d.it.note.replace(/<[^>]+>/g,'')+(v==null?' (landed)':''));
      SES.missQ=SES.missQ||[];SES.missQ.push({q:rainRetryQ(d.it,K),long:d.it.note,miss:d.it.form+' — '+d.it.note.replace(/<[^>]+>/g,'')});""")
open(OUT,'w',encoding='utf-8').write(s)
print('retry step ok')

# 15. a slip made after opening the hint (or table) for that question does not count for the coach
s=open(OUT,encoding='utf-8').read()
def rep4(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:90])
    s=s.replace(a,b,1)
rep4("  let hintFn=null,finished=false;","  let hintFn=null,finished=false;SES.qHint=false;")
rep4("if(hintFn)$('#hint').onclick=()=>openHint(hintFn(),SES.game);","if(hintFn)$('#hint').onclick=()=>{SES.qHint=true;openHint(hintFn(),SES.game)};")
rep4("function slip(root,tag,ex){\n  if(!TAG2M[tag])return;","function slip(root,tag,ex){\n  if(!TAG2M[tag])return;\n  if(SES&&SES.qHint)return;   // looked it up first: not a slip of memory")
open(OUT,'w',encoding='utf-8').write(s)
print('hint step ok')

# 16. help pages and the homework video
s=open(OUT,encoding='utf-8').read()
def rep5(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:90])
    s=s.replace(a,b,1)
rep5("""    <p><b>🎮 Games</b> — every game, grouped. Tap one, then choose <b>📖 Learn</b> (hints and explanations, no limit) or <b>📝 Test</b> (fixed questions and a score card for your teacher).</p>""",
"""    <p><b>🎮 Games</b> — the main games, grouped. Tap one, then choose <b>📖 Learn</b> (hints and explanations, no limit) or <b>📝 Test</b> (fixed questions and a score card for your teacher). <b>More games</b> at the bottom has extra practice; to always show them, choose <b>All games</b> in Me → Settings.</p>
    <p><b>🔁 Retry my mistakes</b> — after a test, it gives you the questions you missed again, with explanations.</p>
    <p><b>📝 Homework</b> — tap the link your teacher posts in WhatsApp. If it opens in your browser, copy the message and use <b>Me → Paste a homework link</b>. Video: Me → Settings → <b>Doing your homework</b>.</p>""")
rep5("""    <p><b>👤 Me</b> — your name, your chapters, your coach and your weak spots.</p>""",
"""    <p><b>👤 Me</b> — your name, your chapters, your coach and your weak spots. In <b>My coach</b> you can send your teacher a <b>coach report</b>.</p>""")
rep5("  weak:{t:'My weak spots',","""  homework:{t:'Homework',b:`<p><b>Opening it</b> — tap the link your teacher posts in WhatsApp. It opens this screen with the parts and the due date. If the link opens in your browser instead of the app, that still works; or copy the message and use <b>Me → Paste a homework link</b>.</p>
    <p><b>Your name</b> — type your <b>full name, exactly as on the class register</b>. Your teacher matches results by name.</p>
    <p><b>The parts</b> — each part is a test: no hints. If your teacher set a timer, a bar runs down above each question; running out counts as wrong. You can take a break between parts: the banner on the home screen brings you back.</p>
    <p><b>The due date</b> — anything you send on the due date is on time.</p>
    <p><b>Your result</b> — tap <b>📤 Send result</b> and post it in the class group. Don’t change the text: the check code shows it’s genuine.</p>
    <p><b>Learn from it</b> — <b>Practise what you missed</b> (the same questions, with explanations), practise the game in Learn mode, or <b>retake</b> the whole homework. A retake has new questions and is sent as attempt 2.</p>
    <p><button class="btn wide" data-vid="homework">▶ Watch: Doing your homework (1 min)</button></p>`},
  weak:{t:'My weak spots',""")
rep5("""<div class="ttl">📝 Homework</div><div></div></div>""","""<div class="ttl">📝 Homework ${helpBtn('homework')}</div><div></div></div>""")
rep5("""    ${inBrowser&&!P.done?""","""    ${!P.done?`<button class="${(ST.seen||{}).homework?'link':'btn wide'}" data-vid="homework" style="margin:4px 0 8px">▶ Watch how homework works (1 min)</button>`:''}
    ${inBrowser&&!P.done?""")
rep5("""<p class="sub coachmsg">Opens WhatsApp with a short text, like a result.</p>""","""<p class="sub coachmsg">Opens WhatsApp with a short text, like a result.</p><p class="sub" style="margin:0">Slips count in Learn, Test and homework. A slip after you opened the hint for that question doesn’t count.</p>""")
rep5("""  tour:{t:'Full app tour',d:'Every part of the app, with games · about 3½ min'}};""","""  tour:{t:'Full app tour',d:'Every part of the app, with games · about 3½ min'},
  homework:{t:'Doing your homework',d:'From your teacher’s link to sending your result · 1 min'}};""")
rep5("const vidTiles=()=>['setup','quick','tour'].map(k=>`<button class=\"tileb\" data-vid=\"${k}\"><span class=\"ic\">${k==='setup'?'📲':'▶️'}</span>",
     "const vidTiles=()=>['setup','quick','homework','tour'].map(k=>`<button class=\"tileb\" data-vid=\"${k}\"><span class=\"ic\">${k==='setup'?'📲':k==='homework'?'📝':'▶️'}</span>")
open(OUT,'w',encoding='utf-8').write(s)
print('help step ok')

# 17. the videos are slower now: new lengths
s=open(OUT,encoding='utf-8').read()
for a,b in [("d:'Install it, enter your name, choose chapters · 2 min'","d:'Install it, enter your name, choose chapters · 2½ min'"),
            ("d:'The main things in about 1½ minutes'","d:'The main things in about 2 minutes'"),
            ("d:'Every part of the app, with games · about 3½ min'","d:'Every part of the app, with games · about 4 min'"),
            ("d:'From your teacher’s link to sending your result · 1 min'","d:'From your teacher’s link to sending your result · 2 min'"),
            ("<small>Install it and enter your name · 2 min</small>","<small>Install it and enter your name · 2½ min</small>"),
            ("<small>How the app works · 1½ min</small>","<small>How the app works · 2 min</small>"),
            ("see how (2 min)</button>","see how (2½ min)</button>"),
            ("▶ Watch: Doing your homework (1 min)","▶ Watch: Doing your homework (2 min)"),
            ("▶ Watch how homework works (1 min)","▶ Watch how homework works (2 min)")]:
    if a not in s: raise SystemExit('NOT FOUND: '+a)
    s=s.replace(a,b)
open(OUT,'w',encoding='utf-8').write(s)
print('video lengths ok')

# 18. Learn mode: a wrong answer waits for "Got it → Next"; the pace after right answers (and Ending Rain) adapts to the student
s=open(OUT,encoding='utf-8').read()
def rep6(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:90])
    s=s.replace(a,b,1)
rep6("function autoGo(ms,quick){","""/* the student's pace, kept on this phone. 1 = the usual timing; up to 1.6 = more time. Learn mode only. */
const paceF=()=>ST.paceMode==='relaxed'?1.6:ST.paceMode==='quick'?1:Math.max(1,Math.min(1.6,(ST.pace&&ST.pace.m)||1));
function paceNudge(d){if(ST.paceMode&&ST.paceMode!=='auto')return;const P=ST.pace=ST.pace||{m:1};P.m=Math.max(1,Math.min(1.6,(P.m||1)+d));save('gk-settings',ST)}
function autoGo(ms,quick){""")
rep6("  let hintFn=null,finished=false;SES.qHint=false;","  let hintFn=null,finished=false;SES.qHint=false;const qT0=Date.now();")
rep6("""      $('#foot').innerHTML=`<button class="btn primary wide" id="nx">${last?'See my score card →':'Next →'}</button>`;
      $('#nx').onclick=next;
      const okD=o.okDelay??TEACHER.autoNextSeconds*1000;
      const quick=!!SES.sprint||SES.game==='gender';
      if(!o.manual&&poss>0&&p===poss&&(autoOn()||o.always))autoGo(quick?okD:Math.max(okD,SES.mode==='learn'?1300:700),quick);
      else if(o.badDelay!=null)autoGo(quick?o.badDelay:Math.max(o.badDelay,SES.mode==='learn'?4500:3000),quick);""",
"""      const quick=!!SES.sprint||SES.game==='gender',learn=SES.mode==='learn',wrongLearn=learn&&!quick&&poss>0&&p<poss&&!q.noAuto,tFin=Date.now(),ansT=tFin-qT0;
      $('#foot').innerHTML=`<button class="btn primary wide" id="nx">${last?'See my score card →':wrongLearn?'Got it → Next':'Next →'}</button>`;
      $('#nx').onclick=()=>{if(learn&&!quick){const rd=Date.now()-tFin;
          if(wrongLearn){if(rd>9000)paceNudge(.06);else if(rd<2500)paceNudge(-.04)}
          else if(poss>0&&p===poss&&$('#nx')&&$('#nx').classList.contains('filling'))paceNudge(-.03)}
        next()};
      if(learn&&!quick&&poss>0){if(ansT>15000)paceNudge(.03);else if(ansT<4000&&p===poss)paceNudge(-.02)}
      const okD=o.okDelay??TEACHER.autoNextSeconds*1000;
      if(!o.manual&&poss>0&&p===poss&&(autoOn()||o.always))autoGo(quick?okD:learn?Math.min(2200,Math.max(okD,1300)*paceF()):Math.max(okD,700),quick);
      else if(wrongLearn)setTimeout(()=>$('#nx')&&$('#nx').scrollIntoView({behavior:'smooth',block:'nearest'}),50);
      else if(o.badDelay!=null)autoGo(quick?o.badDelay:Math.max(o.badDelay,learn?4500:3000),quick);""")
# Ending Rain in Learn mode falls more slowly for students who need more time
rep6("    const h=H(),speed=(h+50)/R.fall;","    const h=H(),speed=(h+50)/(R.fall*(test?1:paceF()));")
# the setting in Me
rep6("""        <label class="lbl">Daily goal</label>""","""        <label class="lbl">Pace in Learn mode</label><div class="seg sm" data-set="paceMode">${[['auto','Automatic'],['relaxed','Relaxed'],['quick','Quick']].map(([v,l])=>`<button data-v="${v}" class="${(ST.paceMode||'auto')===v?'on':''}">${l}</button>`).join('')}</div>
        <p class="sub" style="margin:4px 0 10px">After a wrong answer the explanation always waits for you. Automatic gives you a little more time if you need it. Tests are not affected.</p>
        <label class="lbl">Daily goal</label>""")
open(OUT,'w',encoding='utf-8').write(s)
print('pace step ok')
exec(open('hw3/s19.py',encoding='utf-8').read())
exec(open('hw3/s20.py',encoding='utf-8').read())
exec(open('hw3/s21.py',encoding='utf-8').read())
exec(open('hw3/s22.py',encoding='utf-8').read())
exec(open('hw3/s23.py',encoding='utf-8').read())
exec(open('hw3/s24.py',encoding='utf-8').read())
exec(open('hw3/s25.py',encoding='utf-8').read())
exec(open('hw3/s26.py',encoding='utf-8').read())
exec(open('hw3/s27.py',encoding='utf-8').read())
exec(open('hw3/s28.py',encoding='utf-8').read())
exec(open('hw3/s29.py',encoding='utf-8').read())
exec(open('hw3/s30.py',encoding='utf-8').read())
exec(open('hw3/s31.py',encoding='utf-8').read())
exec(open('hw3/s32.py',encoding='utf-8').read())
exec(open('hw3/s33.py',encoding='utf-8').read())
exec(open('hw3/s34.py',encoding='utf-8').read())
exec(open('hw3/s35.py',encoding='utf-8').read())
exec(open('hw3/s36.py',encoding='utf-8').read())
exec(open('hw3/s37.py',encoding='utf-8').read())
exec(open('hw3/s38.py',encoding='utf-8').read())
exec(open('hw3/s39.py',encoding='utf-8').read())
exec(open('hw3/s40.py',encoding='utf-8').read())
exec(open('hw3/s41.py',encoding='utf-8').read())
exec(open('hw3/s42.py',encoding='utf-8').read())
exec(open('hw3/s43.py',encoding='utf-8').read())
exec(open('hw3/s44.py',encoding='utf-8').read())
exec(open('hw3/s45.py',encoding='utf-8').read())
