/* ---------- homework screens ---------- */
const waScr=()=>`<div class="wahead"><span class="back" style="color:#fff">←</span><span class="wav">Gk</span><div><b>BTh Greek class</b><small>Thomas, Anna, Joel, Ben, +26</small></div></div>
  <div class="wachat"><div class="wadate">Today</div>
  <div class="wab" id="wab"><div class="wan">Thomas Mathew</div>
   <div>📝 Greek homework: Ch 3 · first declension</div><div><b>📅 Due: Tue 5 Jan</b></div>
   <div>1. Paradigm Builder · 1st declension, α endings · 2 tables</div><div>2. Vocab Quiz · new in Ch 3 · with endings · 15 questions</div>
   <div>⏱ About 7 minutes</div><div>▶ Start here: <span class="walink" id="walink">tmat80.github.io/greek/?h=8Y5K.3.270105…</span></div>
   <div>When you finish, tap 📤 Send result and post it here.</div><span class="wat">8:05 pm</span></div></div>`;
const hwScr=(name)=>`<div class="gbar"><span class="back">←</span><span class="ttl">📝 Homework</span></div>
  <div class="hwc"><small>FROM YOUR TEACHER</small><b>Ch 3 · first declension</b><div class="due">📅 Due Tue 5 Jan · in 7 days</div><span>2 parts. You can stop between parts and come back. No hints. About 7 minutes.</span></div>
  <div class="hwp cur"><i>1</i><div><b>🧱 Paradigm Builder</b><span>1st declension, α endings · 2 tables</span></div></div>
  <div class="hwp"><i>2</i><div><b>📚 Vocab Quiz</b><span>new in Ch 3 · with endings · 15 questions</span></div></div>
  ${name?`<div class="asn">Doing it as <b>${name}</b> · <span style="color:var(--blue);font-weight:600">change</span></div>`
    :`<div class="fld" id="fld"><small>YOUR FULL NAME</small><div class="inp" id="nm">as on the class register</div></div>`}
  <button class="start" id="go">▶ Start part 1</button>`;
const hwQ=()=>`<div class="gbar"><span class="back">←</span><span class="ttl">📚 Vocab Quiz <em class="tst">TEST</em></span><span class="pr">Q 1 / 15</span></div>
  <div class="qcard"><div class="tbar"><i id="tb"></i></div><div class="ask">What does this form mean?</div><div class="big gk">ἡμεραις</div>
  <div class="vopts">${['to/for the days','of the day','the days','of the days'].map((x,i)=>`<button id="v${i}">${x}</button>`).join('')}</div></div>`;
const betweenScr=()=>`<div class="gbar"><span class="ttl" style="text-align:center">📝 Ch 3 · first declension</span></div>
  <div class="score" style="padding:12px"><small>PART 1 · PARADIGM BUILDER</small><div class="pts">40 / 48</div><div>Good work 👍</div></div>
  <div class="hwp dn" style="margin-top:10px"><i>✓</i><div><b>🧱 Paradigm Builder</b><span>40 / 48</span></div></div>
  <div class="hwp cur"><i>2</i><div><b>📚 Vocab Quiz</b><span>Next · 15 questions</span></div></div>
  <button class="start" id="p2">▶ Start part 2</button><button style="width:100%;margin-top:8px" id="brk">Take a break</button>`;
const homeBan=()=>top('Greek Paradigm<br>Games','Ch 2, 3')+`<div class="ban" id="ban"><i>📝</i><div><b>Homework: Ch 3 · first declension</b><span>1 of 2 parts done · due Tue 5 Jan (in 7 days)</span></div><span class="go">›</span></div>
  <button class="pnow"><b>▶ Practise now</b><span>10 questions picked for you · with explanations</span></button>`+tabs('practise');
const resultScr=()=>`<div class="score"><small>BIBLICAL GREEK 1 · HOMEWORK</small><div class="nm">Anna Thomas</div><div class="gm">Ch 3 · first declension</div>
  <div class="pts">53 / 63</div><div><b>84%</b> · Good work 👍</div>
  <div class="hl"><div><span>1. Paradigm Builder</span><b>40 / 48</b></div><div><span>2. Vocab Quiz</span><b>13 / 15</b></div></div>
  <div class="meta">Attempt 1 · on time · Tue, 29 Dec, 8:40 pm</div><div class="code" id="code"><small>APP · PHONE CMKY</small><b>Check: RNA-S13</b></div></div>
  <button class="share" id="send">📤 Send result</button>
  <div id="learn"></div>`;
const learnBtns=`<div class="sec">NOW LEARN FROM IT</div>
  <div class="bs2 hi" id="l1"><i>🎯</i><div><b>Practise what you missed</b><span>10 questions · Learn mode with explanations</span></div></div>
  <div class="bs2" id="l2"><i>📖</i><div><b>Practise Paradigm Builder in Learn mode</b><span>Fresh questions, hints on</span></div></div>
  <div class="bs2" id="l3"><i>🔁</i><div><b>Retake the whole homework</b><span>Attempt 2 · new questions · sends a new result</span></div></div>`;
const meHw=()=>top('Me')+`<div class="sec">MY PROGRESS</div>
  <div class="row"><i>🧭</i><div><b>My coach</b><span>Working on: stopping at the first parse</span></div><span class="go">›</span></div>
  <div class="row" id="paste"><i>📝</i><div><b>Paste a homework link</b><span>If a homework link opened in your browser instead of this app</span></div><span class="go">›</span></div>
  <div class="row"><i>📊</i><div><b>My weak spots</b><span>Every kind of question, weakest first</span></div><span class="go">›</span></div>`+tabs('me');
const pasteSheet=`<div class="shade" id="shade"></div><div class="sheet" id="sheet"><h3>📝 Paste a homework link</h3><p>Copy your teacher’s homework message from WhatsApp and paste it here.</p>
  <div class="inp" id="pbox" style="min-height:70px;align-items:flex-start">Paste the message or link here</div><button class="done" id="pgo">Open the homework</button></div>`;
const KB=`<div class="kb" style="position:absolute;left:0;right:0;bottom:0;height:200px;background:var(--track);z-index:7;border-top:1px solid var(--line)"></div>`;

/* ---------- the scenes ---------- */
const SC=[
 {name:'Welcome',dur:5.5,init(){hideF();show(`<div class="splash"><div class="icon gk">📝</div><h2>Doing your homework</h2><p>Biblical Greek 1 · about 2 minutes</p>
   <div class="steps">${['The link','Your name','The parts','Breaks','Send your result','Learn from it','Link in the browser?'].map((s,i)=>`<span style="animation-delay:${.6+i*.25}s">${s}</span>`).join('')}</div></div>`)},
  cap:'How homework works: from your teacher’s message to <b>sending your result</b>, and then <b>learning from your mistakes</b>.',steps:[]},
 {name:'1 · The link',dur:9,init(){show(waScr())},
  cap:'Your teacher posts the homework in the class <b>WhatsApp</b> group: what to do, the <b>due date</b> and about how long it takes.',
  steps:[[2,()=>glow('#wab')],[4,()=>{glow('#wab',false);to('#walink');cap('Tap the link under <b>Start here</b>. It opens the homework in the app.')}],[5.4,()=>tap('#walink')],[6,()=>glow('#walink')],[7.5,hideF]]},
 {name:'2 · Your name',dur:12,init(){show(hwScr(''))},
  cap:'The homework screen shows the parts and the due date. The first time, type your <b>full name, exactly as on the class register</b>.',
  steps:[[1.8,()=>to('#nm')],[2.5,()=>{tap('#nm');scr.insertAdjacentHTML('beforeend',KB);$('#nm').classList.add('typing');$('#nm').textContent=''}],...typeInto('#nm','Anna Thomas',2.8,.16),
   [4.8,()=>{scr.querySelector('.kb')?.remove();$('#nm').classList.remove('typing');glow('#fld');cap('Your teacher matches results by name, so use the <b>same full name every time</b>. After that, the app remembers it.')}],
   [8.6,()=>{glow('#fld',false);to('#go')}],[9.4,()=>tap('#go')],[10,hideF]]},
 {name:'3 · The parts',dur:10,init(){show(hwQ());requestAnimationFrame(()=>requestAnimationFrame(()=>{const b=$('#tb');if(b){b.style.transition='width 9s linear';b.style.width='0%'}}))},
  cap:'Each part is a <b>test</b>: no hints. If your teacher set a timer, a bar runs down above each question; running out counts as wrong.',
  steps:[[3.5,()=>to('#v0')],[4.4,()=>{tap('#v0');$('#v0').classList.add('ok');const b=$('#tb');if(b){b.style.transition='none';b.style.width=b.getBoundingClientRect().width/scale+'px'}}],
   [5.4,()=>{hideF();cap('ἡμεραις = <b>to/for the days</b> (dative plural). Questions are different for each student, and every time you try.')}]]},
 {name:'4 · Take a break',dur:10,init(){show(betweenScr())},
  cap:'After each part you see your score for that part. Carry on, or <b>take a break</b>: your progress is saved.',
  steps:[[3,()=>to('#brk')],[3.8,()=>tap('#brk')],[4.4,()=>{hideF();show(homeBan());glow('#ban');cap('The <b>homework banner</b> on the home screen shows what’s left and when it’s due. Tap it to carry on.')}],[8.5,()=>glow('#ban',false)]]},
 {name:'5 · Send your result',dur:11,init(){show(resultScr())},
  cap:'At the end you get your result: each part, your attempt, and whether it was <b>on time</b>.',
  steps:[[2.6,()=>{glow('#code');cap('The <b>check code</b> shows your teacher the result is genuine. If anyone changes the text, it no longer checks out.')}],
   [6,()=>{glow('#code',false);to('#send')}],[6.8,()=>{tap('#send');scr.insertAdjacentHTML('beforeend','<div class="toast">Opens WhatsApp with your result</div>');
     cap('Tap <b>📤 Send result</b> and post it in the class group. Do this first, before anything else.')}],[9.5,hideF]]},
 {name:'6 · Learn from it',dur:12,init(){show(resultScr(),false);$('#learn').innerHTML=learnBtns;view.scrollTop=0;setTimeout(()=>{view.querySelector('.score').style.display='none'},10)},
  cap:'Then <b>learn from it</b>. Missed some? <b>Practise what you missed</b>: the same questions, in Learn mode, with explanations.',
  steps:[[1.5,()=>glow('#l1')],[4.8,()=>{glow('#l1',false);glow('#l2');cap('Or practise that game in <b>Learn mode</b>, with hints and the tables to help you.')}],
   [8,()=>{glow('#l2',false);glow('#l3');cap('Ready to try again? <b>Retake the whole homework</b>. It has new questions and is sent as <b>attempt 2</b>.')}],[11.5,()=>glow('#l3',false)]]},
 {name:'7 · Link opened in the browser?',dur:12,init(){show(meHw())},
  cap:'On some phones the link opens in the <b>browser</b> instead of the app. That still works. To do it in the app instead:',
  steps:[[2.6,()=>{to('#paste');cap('Copy the homework message in WhatsApp, open the app, and go to <b>Me → Paste a homework link</b>.')}],[3.6,()=>tap('#paste')],[4.2,()=>{hideF();addSheet(pasteSheet)}],
   [5.6,()=>{const b=$('#pbox');if(b){b.classList.add('typing');b.textContent='📝 Greek homework: Ch 3 · first declension … ▶ Start here: tmat80.github.io/greek/?h=8Y5K…'}}],
   [7.2,()=>to('#pgo')],[8,()=>tap('#pgo')],[8.6,()=>{dropSheet();hideF();cap('Paste the message, tap <b>Open the homework</b>, and you’re in. That’s it — good luck!')}]]}
];
