
/* ---- the homework games: one catalogue for the teacher screen and the student's phone ----
   id: [link code, group, first chapter, icon-less title is GAMES[id].title, what students do, practises, nouns/verbs, default count, unit, seconds each] */
const HWCAT={
  vocab:['vq','w',2,'See a Greek word, pick its English meaning.','vocabulary','nouns + verbs',20,'questions',10],
  gender:['gb','w',2,'Say whether a noun is masculine, feminine or neuter. You choose whether there is a timer.','noun genders','nouns',20,'questions',6],
  verbs:['wd','e',2,'Read a verb’s ending and tap who does it: I, you, he/she/it, we…','present verb endings (person and number)','verbs',10,'questions',10],
  sorter:['es','e',2,'Tap every case-and-number box a noun form could be. Some forms have two.','noun endings: case and number','nouns',10,'questions',15],
  rain:['er','e',2,'Words fall; tap the right ending box before each one lands. It speeds up as they get them right.','recognising endings fast','nouns + verbs',30,'drops',3],
  partner:['fp','e',2,'Match each article to the noun it agrees with in case, number and gender.','article–noun agreement','nouns',3,'boards',70],
  paradigm:['pb','e',2,'Fill in a whole paradigm table from ending tiles.','whole paradigms, from memory','nouns + verbs',2,'tables',150],
  dials:['pd','e',2,'Parse a form fully, one row at a time: case, gender, number, or tense, voice, mood, person, number.','full parsing','nouns + verbs',10,'questions',30],
  preps:['pr','e',4,'Finish the phrase with the right case, give the meaning of a phrase, or name the case it needs.','prepositions and the cases they take','nouns',12,'questions',15],
  agree:['ma','e',5,'Pick the adjective form that agrees with the noun.','adjective agreement','nouns',12,'questions',15],
  tense:['ts','e',6,'Name the tense from the augment and the σ.','recognising tenses','verbs',15,'questions',12],
  tmachine:['tm','e',6,'Put a present verb into another tense: augment, σ and ending.','forming the future, imperfect and aorist','verbs',12,'questions',20],
  moodspot:['ms','e',7,'Name the mood and tense of a verb form.','imperatives, infinitives and participles','verbs',12,'questions',20],
  sentence:['ww','r',2,'In a short sentence, tap the subject, then the object.','reading by endings, not word order','nouns + verbs',8,'questions',30],
  why:['wy','r',2,'See which Greek word gives a highlighted English word, then parse it.','linking meaning to case, number and person','nouns + verbs',10,'questions',15],
  chain:['gc','r',2,'Link each “of …” phrase to the noun it belongs to.','genitive phrases','nouns',8,'questions',30],
  subjobj:['so','r',2,'Decide whether a neuter noun is the subject or the object, from the rest of the sentence.','neuter nouns in sentences','nouns',12,'questions',15],
  attrpred:['ap','r',5,'Choose “the good word” or “the word is good”.','attributive and predicative position','nouns',10,'questions',15],
  adjnoun:['an','r',5,'Translate an adjective used as a noun: οἱ ἀγαθοι = the good people.','adjectives used as nouns','nouns',10,'questions',15],
  tmean:['wm','r',6,'Pick the right English for a verb in any tense.','tense meanings','verbs',12,'questions',15],
  whileafter:['wa','r',7,'Translate a participle phrase as “while …” or “after …”.','present and aorist participles','verbs',10,'questions',20],
  negq:['ng','r',7,'Choose the right negative for the mood.','negatives with each mood','verbs',12,'questions',12],
  mixed:['mt','m',2,'A mix of everything up to the chapter, weighted to the newest.','revision of everything so far','nouns + verbs',15,'questions',18]
};
const HW_GROUPS=[['w','Words'],['e','Endings and forms'],['r','Reading sentences'],['m','Revision']];
const HW_CODE=Object.fromEntries(Object.entries(HWCAT).map(([g,c])=>[c[0],g]));
const HW_CORE_DEF=['vocab','gender','verbs','sorter','rain','partner','paradigm','dials','preps','agree','tense','tmachine','moodspot','sentence','why','tmean','mixed'];
const HW_STEP={questions:[5,30,5],boards:[1,6,1],tables:[1,4,1],drops:[20,60,10]};
const HW_SEC={vocab:8,gender:4,dials:20};
const chUpToList=ch=>CHAPTERS.filter(c=>c<=ch);
const rainKinds=ch=>Object.keys(RAIN_KINDS).filter(k=>!RAIN_KINDS[k].ch||RAIN_KINDS[k].ch<=ch);
const paraList=ch=>PARAS.map((p,i)=>({p,i})).filter(x=>x.p.ch<=ch).sort((a,b)=>b.p.ch-a.p.ch||a.i-b.i);
/* the one choice (or two) inside a game. Each option: [value, label for the teacher, short label for students] */
const HW_PACE={q:'Pace',o:[['0','No timer',''],['1','Against the clock','CLOCK']],pace:true};
function hwVers(g,ch){
  const SHOWN={q:'Shown as',o:[['0','Dictionary form (λογος)','dictionary form'],['1','With endings (λογους, λογῳ)','with endings']]};
  if(g==='vocab')return [{q:'Which words',o:[['0','New in Chapter '+ch,'new in Ch '+ch],['1','All, Chapters 2–'+ch,'Ch 2–'+ch+' words']]},SHOWN,HW_PACE];
  if(g==='gender')return [SHOWN,HW_PACE];
  if(g==='dials')return [{q:'What to parse',o:[['0','Nouns','nouns'],['1','Verbs','verbs'],['2','Both','nouns and verbs']]},HW_PACE];
  if(g==='preps')return [{q:'Which kind',o:[['0','Phrases mixed: meaning, case, finish the phrase','phrases mixed'],['1','Finish the phrase only','finish the phrase']]}];
  if(g==='paradigm')return [{q:'Which table',o:paraList(ch).map(x=>[String(x.i),x.p.label+(x.p.ch===ch&&ch>2?' (new)':''),x.p.label]).concat([['r','Any table (a different one each time)','any table']])}];
  if(g==='rain')return [{q:'Which endings',o:rainKinds(ch).map((k,i)=>[String(i),RAIN_KINDS[k].label,RAIN_KINDS[k].label.toLowerCase()])}];
  return [];
}
const hwSecOf=p=>p.sec||HW_SEC[p.g]||10;
const hwTimed=(p,ch)=>{const V=hwVers(p.g,ch||7),i=V.findIndex(q=>q.pace);return i>=0&&(p.v||[])[i]==='1'};
const hwPartDetail=(p,ch,withN=true)=>{const V=hwVers(p.g,ch);
  const bits=V.map((q,i)=>{const o=q.o.find(x=>x[0]===String((p.v||[])[i]??q.o[0][0]))||q.o[0];return o[2]==='CLOCK'?hwSecOf(p)+' s each':o[2]}).filter(Boolean);
  return bits.concat(withN?[p.n+' '+HWCAT[p.g][7]]:[]).join(' · ')};
const hwMins=(p,ch)=>Math.max(1,Math.round(p.n*(hwTimed(p,ch)?hwSecOf(p):HWCAT[p.g][8])/60));
/* turn a part into what the game needs */
function hwGameOpt(p,ch){
  const v=p.v||[],o={},sec=hwSecOf(p),timed=hwTimed(p,ch);let c=chUpToList(ch);
  if(p.g==='vocab'){if(v[0]!=='1')c=[ch];if(v[1]==='1')o.spicy=true;if(timed)o.qclock=sec}
  else if(p.g==='gender'){if(v[0]==='1')o.spicy=true;if(timed)o.clock=sec}
  else if(p.g==='dials'){o.kind=['noun','verb','mix'][+v[0]||0];if(timed)o.clock=sec}
  else if(p.g==='preps'){o.kind=v[0]==='1'?'build':'phrases'}
  else if(p.g==='paradigm'){o.pid=v[0]==='r'?'rand':(PARAS[+v[0]]||paraList(ch)[0].p).id}
  else if(p.g==='rain'){o.kind=rainKinds(ch)[+v[0]||0]||'cases'}
  return {o,c};
}
/* ---- the short homework link: ?h=ID.chapter.yymmdd.parts.Title ---- */
function hwLinkCode(h){
  const due=h.d?h.d.replace(/-/g,'').slice(2):'0';
  const parts=h.p.map(p=>HWCAT[p.g][0]+(p.v||[]).join(',')+'n'+p.n+(hwTimed(p,h.ch)?'s'+hwSecOf(p):'')).join('-');
  return [h.id,h.ch,due,parts,encodeURIComponent(h.t).replace(/%20/g,'+')].join('.');
}
function hwFromLink(s){
  const a=String(s).split('.');if(a.length<5)return null;
  const [id,ch,due,parts]=a,t=decodeURIComponent(a.slice(4).join('.').replace(/\+/g,' '));
  const p=parts.split('-').map(x=>{const m=x.match(/^([a-z]{2})([0-9r,]*)n(\d+)(?:s(\d+))?$/);if(!m||!HW_CODE[m[1]])return null;
    return {g:HW_CODE[m[1]],v:m[2]?m[2].split(','):[],n:+m[3],sec:m[4]?+m[4]:undefined}});
  if(!p.length||p.some(x=>!x||!GAMES[x.g]))return null;
  const c=+ch;if(!(c>=2&&c<=7))return null;
  const d=due&&due!=='0'&&due.length===6?`20${due.slice(0,2)}-${due.slice(2,4)}-${due.slice(4)}`:null;
  return hwV3toPlay({v:3,id,t:t||'Greek homework',d,ch:c,p});
}
/* the student side plays v2 parts: {g,o,ol,c,m,n} */
function hwV3toPlay(h){
  return {v:2,id:h.id,t:h.t,d:h.d,ch:h.ch,src:h,p:h.p.map(p=>{const x=hwGameOpt(p,h.ch);return {g:p.g,o:x.o,ol:hwPartDetail(p,h.ch,false),c:x.c,m:'test',n:p.n}})};
}
const appBase=()=>location.protocol==='file:'?location.href.split('?')[0].split('#')[0]:location.origin+location.pathname;
const hwLink=h=>appBase()+'?h='+hwLinkCode(h);

/* ---- short names for the coach's slips (used in results and coach reports) ---- */
const SLIP_SHORT={wordorder:'word order instead of endings',person:'person endings',question:'missed a question',implied:'looking for a separate “I/you/they”',contract:'contract verbs',gender:'gender from the ending',mixed:'α for η in δοξα nouns',firstparse:'stopped at the first parse',neutfirst:'neuter first taken as subject',neutpl:'neuter plural subject',genitive:'genitive on the wrong noun',autou:'αὐτου as “him”',prepcase:'one meaning for every case',agreecopy:'adjective copies the noun',agreegc:'adjective gender or case',predicate:'“the good word” vs “the word is good”',complement:'subject and complement after εἰμι',adjnoun:'gender of adjective as noun',augforgot:'forgot the augment',aughidden:'missed a hidden augment',augplace:'augment in a compound',sigma:'σ blending',impfaor:'imperfect vs aorist',futimp:'aorist command read as future',moodaug:'augment outside the indicative',whileafter:'“while” vs “after”',negmood:'οὐ with a command or participle',ewimpf:'ε left in a contract verb'};
const SLIP_BY_SHORT=Object.fromEntries(Object.entries(SLIP_SHORT).map(([k,v])=>[normTxt(v),k]));
const slipName=id=>SLIP_SHORT[id]||(MBY[id]?MBY[id].t:id);
function slipsSince(t0){const c={};for(const e of HIST)if(e.g&&e.t>=t0&&TAG2M[e.g]){const id=TAG2M[e.g].id;c[id]=(c[id]||0)+1}
  return Object.entries(c).sort((a,b)=>b[1]-a[1])}
const slipsLine=L=>'Slips: '+(L.length?L.slice(0,4).map(([id,n])=>`${SLIP_SHORT[id]||id} ×${n}`).join(' · '):'none');
function parseSlips(s){return String(s||'').split(' · ').map(x=>{const m=x.match(/^(.*) ×(\d+)$/);if(!m)return null;const id=SLIP_BY_SHORT[normTxt(m[1])];return id?[id,+m[2]]:null}).filter(Boolean)}

/* ---- Homework definitions on the phone ----
   Older links (?hw=…, v1 and v2) still open; they become v2 parts as before. */
const HW_SKIP=['flash','sound','retry','practise'];
const hwId4=seed=>{let x=fnv32(seed),s='';for(let i=0;i<4;i++){s+=B32[x&31];x>>>=5}return s};
function hwNorm(h){
  if(!h)return null;
  if(h.v===2&&Array.isArray(h.p)&&h.p.length)return h;
  if(!h.g)return null;
  return {v:2,id:hwId4(JSON.stringify(h)),t:hwLabel(h).replace(/^\S+\s/,''),d:null,
    p:[{g:h.g,o:h.o||{},ol:h.ol||'',c:h.c,m:h.m||'test',n:h.n||(TEACHER.testLength[h.g]||10)}]};
}
const hwUnit=g=>HWCAT[g]?HWCAT[g][7]:g==='paradigm'?'tables':g==='partner'?'rounds':'questions';
const hwPartLabel=p=>GAMES[p.g].title+(p.ol?' · '+p.ol:'');
function hwDue(d){
  if(!d)return {txt:'',rel:'',late:0};
  const [Y,M,D]=d.split('-').map(Number),due=new Date(Y,M-1,D),now=new Date(),t0=new Date(now.getFullYear(),now.getMonth(),now.getDate());
  const days=Math.round((due-t0)/864e5);
  return {txt:due.toLocaleDateString('en-IN',{weekday:'short',day:'numeric',month:'short'}).replace(',',''),
    rel:days>1?`in ${days} days`:days===1?'tomorrow':days===0?'today':`${-days} day${days===-1?'':'s'} overdue`,late:Math.max(0,-days)};
}
const lateStr=n=>n>0?`late by ${n} day${n>1?'s':''}`:'on time';
const hwFresh=h=>({id:h.id,res:[],miss:[],done:false});
/* homework saved on the phone before this update: convert it once */
try{for(const k of ['hw','hwNext'])if(ST[k]&&ST[k].v!==2){const h=hwNorm(ST[k]);if(h&&h.p.every(p=>GAMES[p.g]))ST[k]=h;else delete ST[k]}
  if(ST.hw&&ST.hwP&&ST.hwP.id!==ST.hw.id)delete ST.hwP;
  if(ST.hw&&/^PV/.test(ST.hw.id)&&!ST.hwPreview){delete ST.hw;delete ST.hwP}
  delete ST.hwStash;delete ST.hwPreview;
  save('gk-settings',ST)}catch(e){delete ST.hw;delete ST.hwNext}
const hwProg=()=>{const h=ST.hw;if(!h)return null;if(!ST.hwP||ST.hwP.id!==h.id){ST.hwP=hwFresh(h);save('gk-settings',ST)}return ST.hwP};
const hwDoneCount=()=>{const P=hwProg();return P?P.res.filter(Boolean).length:0};
let HW_MISSQ=[];   // the questions missed in this homework (kept while the app is open, for "Practise what you missed")

/* a homework link arrives (opened from WhatsApp, or pasted under Me) */
function hwFromQuery(q){
  if(q.has('h'))return hwFromLink(q.get('h'));
  if(q.has('hw')){const h=hwNorm(b64d(q.get('hw')));return h&&h.p.every(p=>GAMES[p.g])?h:null}
  return null;
}
function hwArrive(h){
  if(!h)return false;
  if(ST.hw&&ST.hw.id===h.id){ST.hwOpen=1;delete ST.hwHide;save('gk-settings',ST);return true}
  const P=ST.hw&&ST.hwP&&ST.hwP.id===ST.hw.id?ST.hwP:null;
  if(ST.hw&&!(P&&P.done)){ST.hwNext=h;ST.hwAsk=1;save('gk-settings',ST);return true}
  hwSet(h);ST.hwOpen=1;save('gk-settings',ST);return true;
}
function readHomework(){
  try{const q=new URLSearchParams(location.search);if(!q.has('hw')&&!q.has('h'))return;
    const h=hwFromQuery(q);
    q.delete('hw');q.delete('h');history.replaceState(null,'',location.pathname+(q.toString()?'?'+q:'')+location.hash);
    hwArrive(h);
  }catch(e){}
}
function pasteHomeworkSheet(){
  const o=openHint(`<h3>📝 Paste a homework link</h3><p class="sub">Copy your teacher’s homework message from WhatsApp (or just the link) and paste it here. Useful when the link opened in your browser instead of this app.</p>
    <textarea id="hwpaste" rows="5" style="width:100%" placeholder="Paste the message or link here"></textarea>
    <button class="btn primary wide" id="hwpgo" style="margin-top:8px">Open the homework</button><p class="sub" id="hwpmsg"></p>`);
  o.querySelector('#hwpgo').onclick=()=>{const t=o.querySelector('#hwpaste').value,m=t.match(/[?&](h|hw)=([^\s&]+)/);
    const h=m?hwFromQuery(new URLSearchParams(m[1]+'='+m[2])):null;
    if(!h){o.querySelector('#hwpmsg').textContent='No homework link found in that text. Copy the whole message, including the line “Start here: …”.';return}
    o.remove();hwArrive(h);home()};
}
function hwSet(h){ST.hw=h;ST.hwP=hwFresh(h);HW_MISSQ=[];delete ST.hwHide;delete ST.hwNext;delete ST.hwAsk}
function hwAskSheet(){
  const cur=ST.hw,nx=ST.hwNext;delete ST.hwAsk;save('gk-settings',ST);
  if(!cur||!nx)return;
  const dc=hwDue(cur.d),dn=hwDue(nx.d);
  const o=openHint(`<h3>📝 New homework</h3>
    <div class="hwwarn">You haven’t finished <b>${esc(cur.t)}</b> yet (${hwDoneCount()} of ${cur.p.length} part${cur.p.length>1?'s':''} done${dc.txt?`, due ${dc.txt}`:''}).<br>The new one is <b>${esc(nx.t)}</b>${dn.txt?`, due ${dn.txt}`:''}.</div>
    <button class="btn primary wide" id="hwkeep">Finish “${esc(cur.t)}” first</button>
    <button class="btn wide" id="hwswap" style="margin-top:8px">Switch to the new one (the old one is dropped)</button>
    <p class="sub">“Finish first” keeps the new link: when you’re done, the new homework is waiting.</p>`);
  o.querySelector('#hwkeep').onclick=()=>{o.remove();home()};
  o.querySelector('#hwswap').onclick=()=>{restoreHwChs();hwSet(nx);ST.hwOpen=1;save('gk-settings',ST);o.remove();home()};
}

/* home banner */
function hwBanner(){
  if(!ST.hw)return '';
  const h=ST.hw,P=hwProg(),n=h.p.length,d=hwDue(h.d);
  if(P.done&&ST.hwNext)return `<button class="hwban" id="hwnext"><span class="cbi">📝</span><span><b>New homework: ${esc(ST.hwNext.t)}</b><small>Tap to open</small></span><span class="chevr">›</span></button>`;
  if(P.done){
    if(ST.hwHide===h.id)return '';
    const L=P.last||{};
    return `<div class="hwdone"><div class="hwd-t"><span class="cbi">📝</span><span><b>Homework done: ${esc(h.t)}</b><small>Attempt ${L.att||1} · ${L.pts}/${L.poss}${d.txt?` · due ${d.txt}`:''}</small></span><button class="link hwx" id="hwhide" aria-label="Hide">✕</button></div>
      <div class="row2"><button class="btn primary" id="hwresend">📤 Send result again</button><button class="btn" id="hwagain">↻ Try again</button></div><p class="center sub" id="hwbmsg"></p></div>`;
  }
  const k=hwDoneCount();
  return `<button class="hwban" id="hwban"><span class="cbi">📝</span><span><b>Homework: ${esc(h.t)}</b><small>${n>1?`${k} of ${n} parts done`:'Not done yet'}${d.txt?` · due ${d.txt} (${d.rel})`:''}</small></span><span class="chevr">›</span></button>`;
}
function hwBannerWire(){
  if($('#hwban'))$('#hwban').onclick=homeworkScreen;
  if($('#hwnext'))$('#hwnext').onclick=()=>{hwSet(ST.hwNext);save('gk-settings',ST);homeworkScreen()};
  if($('#hwhide'))$('#hwhide').onclick=()=>{ST.hwHide=ST.hw.id;save('gk-settings',ST);home()};
  if($('#hwresend'))$('#hwresend').onclick=()=>shareText(ST.hwP.last.text,$('#hwbmsg'));
  if($('#hwagain'))$('#hwagain').onclick=hwRetake;
}
function hwRetake(){ST.hwP=hwFresh(ST.hw);HW_MISSQ=[];save('gk-settings',ST);homeworkScreen()}

/* the homework screen (from the link or the banner) */
function homeworkScreen(){
  hideTabbar();delete ST.hwOpen;save('gk-settings',ST);
  const h=ST.hw;if(!h)return home();
  const P=hwProg(),d=hwDue(h.d),n=h.p.length,next=h.p.findIndex((_,i)=>!P.res[i]);
  const hwChs=[...new Set(h.p.flatMap(p=>p.c==='all'?[]:[].concat(p.c)))].sort((a,b)=>a-b);
  const mins=h.src?h.src.p.reduce((a,p)=>a+hwMins(p,h.ch),0):0;
  const inBrowser=!DEMO&&!appInstalled()&&/Android/i.test(navigator.userAgent);
  app.innerHTML=`<div class="topbar"><button class="link back" id="back" aria-label="Back">←</button><div class="ttl">📝 Homework</div><div></div></div>
    <div class="hwcard"><div class="hwk">From your teacher</div><div class="hwt">${esc(h.t)}</div>
      ${d.txt?`<div class="hwdue">📅 Due ${esc(d.txt)} · ${esc(d.rel)}</div>`:''}
      <p class="sub">${n>1?`${n} parts. You can stop between parts and come back.`:'One test.'} No hints.${mins?` About ${mins} minute${mins>1?'s':''}.`:''}</p></div>
    ${h.p.map((p,i)=>`<div class="hwpart${P.res[i]?' done':i===next?' next':''}"><span class="hwn">${P.res[i]?'✓':i+1}</span><span><b>${GAMES[p.g].icon} ${esc(GAMES[p.g].title)}</b><small>${P.res[i]?`${P.res[i].pts} / ${P.res[i].poss}`:`${esc(p.ol?p.ol+' · ':'')}${p.n} ${hwUnit(p.g)}`}</small></span></div>`).join('')}
    ${P.done?'':(!ST.name.trim()?`<div class="namerow"><label class="lbl" for="name">Your full name</label><input type="text" id="name" maxlength="40" placeholder="as on the class register" value="" autocomplete="name"></div>`
      :`<p class="sub asname">Doing it as <b>${esc(ST.name)}</b> · <button class="link" id="chname">change</button></p>`)}
    <p class="sub">${h.p.some(p=>p.c==='all')?'All chapters are':`Chapter${hwChs.length>1?'s':''} ${hwChs.join(', ')} ${hwChs.length>1?'are':'is'}`} used for this homework. Your own chapter choice comes back afterwards.</p>
    ${inBrowser&&!P.done?`<div class="tv-note" style="margin:8px 0">You’re in the browser, which is fine. If you use the installed app, copy the homework message, open the app and paste it under <b>Me → Paste a homework link</b>.</div>`:''}
    <div class="msg" id="hwmsg" style="display:none"></div>
    ${P.done?`<button class="btn primary wide startb" id="hwcard">See my result</button><button class="btn wide" id="hwagain2" style="margin-top:8px">↻ Retake the whole homework (attempt ${(ST.hwAtt&&ST.hwAtt[h.id]||1)+1})</button>`
      :`<button class="btn primary wide startb" id="hwgo">▶ Start ${n>1?`part ${next+1}`:'the homework'}</button>`}
    <button class="btn ghost wide" id="hwlater" style="margin-top:8px">Not now</button>`;
  if($('#name'))$('#name').oninput=e=>{ST.name=e.target.value;save('gk-settings',ST)};
  if($('#chname'))$('#chname').onclick=()=>{const v=prompt('Your full name, as on the class register:',ST.name);if(v!==null&&v.trim()){ST.name=v.trim();save('gk-settings',ST);homeworkScreen()}};
  $('#back').onclick=$('#hwlater').onclick=home;
  if($('#hwcard'))$('#hwcard').onclick=hwFinalCard;
  if($('#hwagain2'))$('#hwagain2').onclick=hwRetake;
  if($('#hwgo'))$('#hwgo').onclick=()=>{if(!ST.name.trim()){const m=$('#hwmsg');m.style.display='';m.textContent='Please type your full name first — it goes on your result.';$('#name').focus();return}
    startHwPart(next)};
  window.scrollTo(0,0);
}
function startHwPart(k){
  const p=ST.hw.p[k],P=hwProg();if(ST.hwPrevChs===undefined)ST.hwPrevChs=ST.chs;
  if(!P.t0)P.t0=Date.now();
  ST.chs=p.c;save('gk-settings',ST);
  start(p.g,Object.assign({},p.o||{},{hw:1,hwPart:k,hwN:p.n,forceTest:p.m==='test'?1:undefined,forceLearn:p.m==='learn'?1:undefined}));
}
/* called from scoreCard() when a homework part ends */
function hwPartDone(){
  clearTimers();stopSprint();removeDock();clearResume();restoreHwChs();
  const h=ST.hw,P=hwProg(),k=SES.opt.hwPart;
  P.res[k]={pts:SES.pts,poss:SES.poss};
  P.miss=(P.miss||[]).concat((SES.missQ||[]).map(m=>({miss:m.miss,long:m.long||''}))).slice(0,40);
  HW_MISSQ=HW_MISSQ.concat((SES.missQ||[]).filter(m=>m.q).map(m=>({q:m.q,g:SES.game})));
  const left=h.p.findIndex((_,i)=>!P.res[i]);
  if(left<0){
    const pts=P.res.reduce((a,r)=>a+r.pts,0),poss=P.res.reduce((a,r)=>a+r.poss,0),pct=poss?Math.round(100*pts/poss):0;
    ST.hwAtt=ST.hwAtt||{};const att=(ST.hwAtt[h.id]||0)+1;ST.hwAtt[h.id]=att;
    const t=Date.now(),late=hwDue(h.d).late,sl=slipsSince(P.t0||t);
    const lines=[`📝 Greek homework · ${h.t} · #${h.id}`,ST.name.trim()||'Student',
      ...h.p.map((p,i)=>`${i+1}. ${hwPartLabel(p)}: ${P.res[i].pts}/${P.res[i].poss}`),
      `Total ${pts}/${poss} (${pct}%) · attempt ${att} · ${lateStr(late)}`,slipsLine(sl),`${whenStr(t)} · ${devTag()}`];
    const s=signedText(lines);
    P.done=true;P.last={text:s.text,code:s.code,pts,poss,pct,att,late,t};
    save('gk-settings',ST);SES=null;return hwFinalCard();
  }
  save('gk-settings',ST);
  const r=P.res[k],pct=r.poss?Math.round(100*r.pts/r.poss):0;SES=null;
  app.innerHTML=`<div class="topbar"><div></div><div class="ttl">📝 ${esc(h.t)}</div><div class="sub">Part ${k+1} of ${h.p.length} done</div></div>
    <div class="hwbig"><div class="hwk">Part ${k+1} · ${esc(GAMES[h.p[k].g].title)}</div><div class="sc-score">${r.pts} / ${r.poss}</div><div>${pct>=90?'Excellent! 🌟':pct>=70?'Good work 👍':'Keep going 💪'}</div></div>
    ${h.p.map((p,i)=>`<div class="hwpart${P.res[i]?' done':i===left?' next':''}"><span class="hwn">${P.res[i]?'✓':i+1}</span><span><b>${GAMES[p.g].icon} ${esc(GAMES[p.g].title)}</b><small>${P.res[i]?`${P.res[i].pts} / ${P.res[i].poss}`:i===left?`Next · ${p.n} ${hwUnit(p.g)}`:`${p.n} ${hwUnit(p.g)}`}</small></span></div>`).join('')}
    <p class="sub">Mistakes are explained at the end, after the last part. Need a break? Your progress is saved; the homework banner brings you back.</p>
    <button class="btn primary wide startb" id="hwgo">▶ Start part ${left+1}</button>
    <button class="btn ghost wide" id="hwlater" style="margin-top:8px">Take a break</button>`;
  $('#hwgo').onclick=()=>startHwPart(left);$('#hwlater').onclick=home;window.scrollTo(0,0);
}
/* practise one part of the homework in Learn mode, with the homework's chapters */
function hwPractise(k){const p=ST.hw.p[k];if(ST.hwPrevChs===undefined)ST.hwPrevChs=ST.chs;ST.chs=p.c;save('gk-settings',ST);
  start(p.g,Object.assign({},p.o||{},{hw:1,forceLearn:1,qclock:undefined,clock:undefined}))}
function hwFinalCard(){
  hideTabbar();const h=ST.hw,P=hwProg(),L=P.last;if(!L)return homeworkScreen();
  const lines=L.text.split('\n'),low=L.pct<65;
  const sl=(lines.find(l=>l.startsWith('Slips: '))||'').replace('Slips: ','');
  let wk=0,wp=2;h.p.forEach((p,i)=>{const r=P.res[i];const q=r&&r.poss?r.pts/r.poss:1;if(q<wp){wp=q;wk=i}});
  const nm=HW_MISSQ.length;
  const B={miss:nm?`<button class="bs2 ${low?'hi':''}" id="hwmiss"><span class="ic">🎯</span><span><b>Practise what you missed</b><small>${nm} question${nm>1?'s':''} · Learn mode with explanations</small></span></button>`:'',
    game:`<button class="bs2" id="hwlearn"><span class="ic">📖</span><span><b>Practise ${esc(GAMES[h.p[wk].g].title)} in Learn mode</b><small>Fresh questions, hints on</small></span></button>`,
    retake:`<button class="bs2" id="again"><span class="ic">🔁</span><span><b>Retake the whole homework</b><small>Attempt ${L.att+1} · new questions · sends a new result</small></span></button>`};
  app.innerHTML=`<div class="scorecard">
    <div class="sc-head">Biblical Greek 1 · Homework</div>
    <div class="sc-name">${esc(lines[1])}</div><div class="sc-game">${esc(h.t)}</div>
    <div class="sc-score">${L.pts} / ${L.poss}</div><div class="sc-pct">${L.pct}% · ${L.pct>=90?'Excellent! 🌟':L.pct>=70?'Good work 👍':L.pct>=50?'Getting there':'Keep practising 💪'}</div>
    ${h.p.length>1?`<div class="hwlines">${h.p.map((p,i)=>`<div><span>${i+1}. ${esc(GAMES[p.g].title)}</span><b>${P.res[i].pts} / ${P.res[i].poss}</b></div>`).join('')}</div>`:''}
    ${sl&&sl!=='none'?`<div class="sc-meta" style="color:var(--terra)">Slips: ${esc(sl)}</div>`:''}
    <div class="sc-meta">Attempt ${L.att} · ${lateStr(L.late)} · ${esc(whenStr(L.t))}</div>
    <div class="sc-code"><span>${esc(devTag())}</span><b>Check: ${L.code}</b></div>
  </div>
  <button class="btn primary wide" id="hwsend">📤 Send result</button>
  <p class="center sub" id="sharemsg">Opens WhatsApp with your result. Post it where your teacher asked.</p>
  <div class="ngrp" style="margin-top:6px">Now learn from it</div>
  ${low?'<div class="tv-note" style="margin-bottom:8px">A few things to fix. Practise the ones you missed first, then retake when you’re ready.</div>':''}
  ${low?B.miss+B.game+B.retake:B.miss+B.retake+B.game}
  ${P.miss&&P.miss.length?`<details class="mist scx"><summary><b>See why: ${P.miss.length} mistake${P.miss.length>1?'s':''}</b></summary>${P.miss.map(m=>`<div class="scx-i"><div class="gk scx-m">✗ ${esc(m.miss)}</div><div class="scx-l">${m.long||''}</div></div>`).join('')}</details>`:''}
  <div class="row2" style="margin-top:8px"><button class="btn" id="share">🖼 Send the picture too</button><button class="btn" id="hm">Home</button></div>
  <footer class="copy">© Thomas Mathew</footer>`;
  $('#hwsend').onclick=()=>shareText(L.text,$('#sharemsg'));
  $('#again').onclick=hwRetake;
  if($('#hwmiss'))$('#hwmiss').onclick=()=>start('retry',{forceLearn:1,list:HW_MISSQ.map(m=>m.q)});
  $('#hwlearn').onclick=()=>hwPractise(wk);
  $('#hm').onclick=()=>{if(ST.hwNext){hwSet(ST.hwNext);save('gk-settings',ST)}home()};
  const card={head:'Biblical Greek 1 · Homework',name:lines[1],game:h.t,score:`${L.pts} / ${L.poss}`,sub:`${L.pct}%`,
    msg:h.p.length>1?'':(L.pct>=70?'Good work':'Keep practising'),lines:h.p.length>1?h.p.map((p,i)=>`${i+1}. ${GAMES[p.g].title}: ${P.res[i].pts}/${P.res[i].poss}`):[],
    meta:`Attempt ${L.att} · ${lateStr(L.late)} · ${whenStr(L.t)}`,miss:[],more:0,code:L.code,foot:devTag(),text:L.text};
  $('#share').onclick=()=>shareCard(card);
  window.scrollTo(0,0);
}

/* ---- the coach report a student can send (My coach → Send my coach report) ---- */
function coachReport(){
  const P=activePatterns().slice(0,5),answered=HIST.filter(e=>e.k&&Date.now()-e.t<WINDOW).length;
  const lines=[`🧭 Greek coach report · ${ST.name.trim()||'Student'}`,`${whenStr(Date.now())} · last 3 weeks · ${answered} answers`,
    ...(P.length?P.map((p,i)=>`${i+1}. ${SLIP_SHORT[p.m.id]||p.m.t} ×${p.n}`):['No repeated slips']),devTag()];
  return signedText(lines);
}
document.addEventListener('click',e=>{const b=e.target.closest('[data-coachsend]');if(!b)return;e.stopPropagation();
  if(!ST.name.trim()){const v=prompt('Your full name, as on the class register:','');if(!v||!v.trim())return;ST.name=v.trim();save('gk-settings',ST)}
  shareText(coachReport().text,b.parentElement.querySelector('.coachmsg'))},true);
