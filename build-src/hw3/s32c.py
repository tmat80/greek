# 32c. Chapter 8: paradigm tables, other moods, Why, gender clues, Which Article?, notes, coach
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s32c COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

R("function flashDeck(kind){","Object.assign(FREQ,FREQ8);\nfunction flashDeck(kind){")

# ---------- Paradigm Builder: new tables, appended at the end (homework links store the position) ----------
R("""  {id:'om_ew',label:'Other moods, contract verb',sub:'φιλει, φιλειν, φιλων · φιλησον…',ch:7,om:'ew'}
];""","""  {id:'om_ew',label:'Other moods, contract verb',sub:'φιλει, φιλειν, φιλων · φιλησον…',ch:7,om:'ew'},
  // ---- Chapter 8
  {id:'dep',label:'Deponent verb',sub:'like ῥυομαι',ch:8,vt:'m'},
  {id:'dep_fut',label:'Future, deponent',sub:'like ῥυσομαι',ch:8,vt:'dep',tid:'fut'},
  {id:'dep_impf',label:'Imperfect, deponent',sub:'like ἐρυομην',ch:8,vt:'m',tid:'impf'},
  {id:'dep_aor',label:'Aorist, deponent',sub:'like ἐρυσαμην',ch:8,vt:'dep',tid:'aor'},
  {id:'om_dep',label:'Other moods, deponent',sub:'ῥυου, ῥυεσθαι, ῥυομενος · ῥυσαι…',ch:8,om:'m'},
  {id:'eimi_fut',label:'εἰμι: future',sub:'ἐσομαι · ἐσῃ · ἐσται…',ch:8,eimi:'fut'},
  {id:'eimi_impf',label:'εἰμι: imperfect',sub:'ἠμην · ἠς · ἠν…',ch:8,eimi:'impf'},
  {id:'ma_eta',label:'Masculine nouns like προφητης',sub:'προφητης, μαθητης',ch:8,d:'ma_eta'},
  {id:'o_f',label:'Feminine nouns like λογος',sub:'ὁδος',ch:8,d:'o_f'}
];
// which verbs a table takes: 'any' = any normal verb, 'dep' = any deponent verb
const vtOK=(P,x)=>P.vt==='any'?!isDep(x):P.vt==='dep'?isDep(x):x.type===P.vt;""")
R("""hint=()=>`<h3>${P.label} (${P.sub})</h3>`+nounTable(NOUNS.find(x=>x.lex===({o_m:'λογος',o_n:'ἐργον',eta:'ἀρχη',alpha:'ἡμερα',mixed:'θαλασσα'})[P.d]));""",
  """hint=()=>`<h3>${P.label} (${P.sub})</h3>`+nounTable(NOUNS.find(x=>x.lex===({o_m:'λογος',o_n:'ἐργον',eta:'ἀρχη',alpha:'ἡμερα',mixed:'θαλασσα',ma_eta:'προφητης',o_f:'ὁδος'})[P.d]))+(isTrap(n)?`<p class="sub">${trapNote(n)} The article follows the real gender.</p>`:'');""")
R("""    let cands=verbPool().filter(x=>(P.vt==='any'||x.type===P.vt)&&x[P.tid]);
    if(!cands.length)cands=VERBS.filter(x=>(P.vt==='any'||x.type===P.vt)&&x[P.tid]&&chUpTo(x.ch));
    const v=pick(cands);word=v.lex;""","""    let cands=verbPool().filter(x=>vtOK(P,x)&&x[P.tid]);
    if(!cands.length)cands=VERBS.filter(x=>vtOK(P,x)&&x[P.tid]&&chUpTo(x.ch));
    const v=pick(cands);word=v.lex;const TL=(isDep(v)?DEPT:VT)[P.tid];""")
R("""    title=`<span class="gk">${v.lex}</span> <span class="sub">· ${T.label.toLowerCase()} · “${vEn(v,P.tid,false,true)""",
  """    title=`<span class="gk">${v.lex}</span> <span class="sub">· ${TL.label.toLowerCase()} · “${vEn(v,P.tid,false,true)""")
R("""    const pool=uniq(VTENSES.filter(t=>t.ch<=6).flatMap(t=>[...t.end.w,...t.end.ew])).filter(e=>!ans.includes(e));
    tiles=[...ans,...shuffle(pool).slice(0,Math.max(3,9-ans.length))];
    hint=()=>`<h3>${T.label}</h3>`+verbTable(VBY[P.vt==='ew'?'φιλεω':'λυω'],-1,P.tid);""","""    const pool=uniq(isDep(v)?[...VTENSES.flatMap(t=>t.end.m),'ω','ομεν','αμεν']:VTENSES.filter(t=>t.ch<=6).flatMap(t=>[...t.end.w,...t.end.ew])).filter(e=>!ans.includes(e));
    tiles=[...ans,...shuffle(pool).slice(0,Math.max(3,9-ans.length))];
    hint=()=>`<h3>${TL.label}</h3>`+verbTable(VBY[isDep(v)?'ῥυομαι':P.vt==='ew'?'φιλεω':'λυω'],-1,P.tid);""")
R("""    tiles=[...ans,...shuffle(['ω','ομεν','ετε','α','αμεν','ουσι(ν)'].filter(e=>!ans.includes(e))).slice(0,3)];
    hint=()=>`<h3>The other moods</h3>`+moodTable(VBY[P.om==='ew'?'φιλεω':'λυω']);""","""    tiles=[...ans,...shuffle((P.om==='m'?['ε','ετε','ειν','ων','ον','ας']:['ω','ομεν','ετε','α','αμεν','ουσι(ν)']).filter(e=>!ans.includes(e))).slice(0,3)];
    hint=()=>`<h3>The other moods</h3>`+moodTable(VBY[P.om==='m'?'ῥυομαι':P.om==='ew'?'φιλεω':'λυω']);""")
R("""  }else if(P.id==='eimi'){""","""  }else if(P.eimi){
    const E=EIMI8[P.eimi];word='εἰμι';dash=false;
    title=`<span class="gk">εἰμι</span> <span class="sub">· ${P.eimi==='fut'?'future · I will be':'imperfect · I was'}</span>`;
    tables=[{cols:['Form'],rows:PNAME.map((p,i)=>`${p}<small>${PERS[i]}</small>`)}];
    for(let i=0;i<6;i++)cells.push({t:0,r:i,k:0,art:'',pre:'',ans:E.forms[i],alt:E.alt?E.alt[i]:[],key:`Verbs · εἰμι ${PNAME[i]}`,lbl:`${PNAME[i]} — ${E.en[i]}`,pi:i});
    tiles=[...E.forms,...(P.eimi==='fut'?['ἐσεται','ἐστε']:['ἠσθα','ἐσμεν'])];
    hint=()=>`<h3>εἰμι — ${P.eimi==='fut'?'future':'imperfect'}</h3>`+eimi8Table(P.eimi,-1);
  }else if(P.id==='eimi'){""")
R("""    const v=pick(verbPool().filter(x=>x.type===P.vt));word=v.lex;""","""    let vc=verbPool().filter(x=>x.type===P.vt);if(!vc.length)vc=VERBS.filter(x=>x.type===P.vt&&chUpTo(x.ch));const v=pick(vc);word=v.lex;""")
R("""    tiles=[...VEND[P.vt],...(P.vt==='w'?['ουμεν','ειτε','ες']:['ομεν','ετε','εω'])]; // -εω accepted for 1st sg of contract verbs (dictionary form)
    hint=()=>verbTable(VERBS.find(x=>x.lex===(P.vt==='w'?'λυω':'φιλεω')),-1);""","""    tiles=[...VEND[P.vt],...(P.vt==='w'?['ουμεν','ειτε','ες']:P.vt==='m'?['ομην','ετο','ουσι(ν)']:['ομεν','ετε','εω'])]; // -εω accepted for 1st sg of contract verbs (dictionary form)
    hint=()=>verbTable(VERBS.find(x=>x.lex===(P.vt==='w'?'λυω':P.vt==='m'?'ῥυομαι':'φιλεω')),-1);""")

# ---------- Other moods for deponents (Duff p. 92) ----------
R("""const MOODN={ind:'Indicative',""","""// Chapter 8: deponent other moods. Present: ῥυου / ῥυεσθε, ῥυεσθαι, ῥυομενος. Aorist: ῥυσαι / ῥυσασθε, ῥυσασθαι, ῥυσαμενος.
Object.assign(OM.impv.pres,{m:['ου','εσθε'],em:['ου','εισθε']});Object.assign(OM.inf.pres,{m:'εσθαι',em:'εισθαι'});Object.assign(OM.ptc.pres,{m:['ομενος','ομενοι'],em:['ουμενος','ουμενοι']});
const OM_AOR=v=>isDep(v)?{impv:['αι','ασθε'],inf:'ασθαι',ptc:['αμενος','αμενοι']}:{impv:OM.impv.aor,inf:OM.inf.aor,ptc:OM.ptc.aor};
const MOODN={ind:'Indicative',""")
R("""  if(aor){[0,1].forEach(n=>add('impv','aor',n,v.fut,OM.impv.aor[n]));add('inf','aor',null,v.fut,OM.inf.aor);[0,1].forEach(n=>add('ptc','aor',n,v.fut,OM.ptc.aor[n]))}
  L.forEach(f=>{f.parse=moodParse(f);f.en=moodEn(v,f)});""","""  if(aor){const A=OM_AOR(v);[0,1].forEach(n=>add('impv','aor',n,v.fut,A.impv[n]));add('inf','aor',null,v.fut,A.inf);[0,1].forEach(n=>add('ptc','aor',n,v.fut,A.ptc[n]))}
  L.forEach(f=>{f.dep=isDep(v);f.parse=moodParse(f);f.en=moodEn(v,f)});""")
R("""const moodParse=f=>`${f.tid==='pres'?'present':'aorist'} active ${""","""const moodParse=f=>`${f.tid==='pres'?'present':'aorist'} ${f.dep?'middle (deponent)':'active'} ${""")
R("""const PP={saw:'seen',""","""const PP={began:'begun',saw:'seen',""")
R("""const MOOD_ROWS=[""","""const MOOD_ROWS_DEP=()=>[{...MOOD_ROWS[0],tip:'deponent: -ου/-σαι = command · -εσθαι/-σασθαι = “to …” · -ομενος/-σαμενος = participle'},MOOD_ROWS[1]];
const MOOD_ROWS=[""")
R("""  if(P.some(p=>p.m==='impv'&&p.t==='aor'))notes.push(`Looks like a future (σ, no ἐ)? Check the ending: <span class="gk">-σον / -σατε</span> is an aorist command; the future would be <span class="gk">${v.fut}ω, ${v.fut}ετε</span>.`);""",
  """  if(P.some(p=>p.m==='impv'&&p.t==='aor'))notes.push(isDep(v)?`Looks like a future (σ, no ἐ)? Check the ending: <span class="gk">-σαι / -σασθε</span> is an aorist command; the future would be <span class="gk">${v.fut}ομαι, ${v.fut}εσθε</span>.`:`Looks like a future (σ, no ἐ)? Check the ending: <span class="gk">-σον / -σατε</span> is an aorist command; the future would be <span class="gk">${v.fut}ω, ${v.fut}ετε</span>.`);
  if(isDep(v)&&P.some(p=>p.m==='impv'&&p.t==='aor')&&form.endsWith('σαι'))notes.push(`For a deponent verb, <span class="gk">-σαι</span> is the command (“${esc(cap(v.en[0]))}!”); “to ${esc(v.en[0])}” is <span class="gk">${v.fut}ασθαι</span>.`);
  if(isDep(v))notes.push('Deponent verb: the same moods and tenses as λυω, with the deponent endings.');""")
R("""  return dialsQ({word:v.lex,display:form,formKey:'ms:'+form,parses:P,rows:MOOD_ROWS,""","""  return dialsQ({word:v.lex,display:form,formKey:'ms:'+form,parses:P,rows:isDep(v)?MOOD_ROWS_DEP():MOOD_ROWS,""")
R("""    <p class="sub">No augment in these moods. Present = a process (“keep on …”), aorist = the default. ${v.aor?'':'(This verb’s aorist comes in a later chapter.)'}</p>`;""",
  """    <p class="sub">No augment in these moods. Present = a process (“keep on …”), aorist = the default. ${v.aor?'':'(This verb’s aorist comes in a later chapter.)'}${isDep(v)?' Deponent endings: the participles have a distinctive -μεν-.':''}</p>`;""")
# While or After?: a deponent participle
R("""ptc=(tid==='pres'?pv.stem+OM.ptc.pres[pv.type][n]:pv.fut+OM.ptc.aor[n]);""","""ptc=(tid==='pres'?pv.stem+OM.ptc.pres[pv.type][n]:pv.fut+OM_AOR(pv).ptc[n]);""")
R("""<span class="end">'+OM.ptc.aor[n]+'</span>'""","""<span class="end">'+OM_AOR(pv).ptc[n]+'</span>'""")
# Time Machine (moods): realistic wrong answers for deponents
R("""      if(f.mood==='impv')ds.push(v.fut+(f.n?'ετε':'ω'));                                  // the future""",
  """      if(f.mood==='impv')ds.push(v.fut+(isDep(v)?(f.n?'εσθε':'ομαι'):(f.n?'ετε':'ω')));              // the future
      if(isDep(v))ds.push(v.fut+(f.mood==='impv'?(f.n?'ατε':'ον'):f.mood==='inf'?'αι':(f.n?'αντες':'ας')));  // normal (active) endings""")
R("""    else{ds.push(f.tid==='pres'?v.fut+'αι':v.stem+'ειν',v.aor+'αι',v.stem+'ειν'.replace('ειν','ε'))}""",
  """    else if(isDep(v)){ds.push(v.fut+'ασθαι',v.stem+'ειν',v.stem+'εσθε',v.aor+'ασθαι')}
    else{ds.push(f.tid==='pres'?v.fut+'αι':v.stem+'ειν',v.aor+'αι',v.stem+'ειν'.replace('ειν','ε'))}""")

# ---------- Why Is It That?: deponent voice ----------
R("""      const T=VT[s.tid||'pres'],R=whyVerbRows();rows=R.rows;""","""      const T=(isDep(s.v)?DEPT:VT)[s.tid||'pres'],R=whyVerbRows();rows=R.rows;""")
R("""<li><b>Active</b> — the subject does it.</li>""","""<li>${isDep(s.v)?'<b>Middle (deponent)</b> — a deponent verb: its own endings, but the subject does it, just as with a normal verb.':'<b>Active</b> — the subject does it.'}</li>""")

# ---------- Tense Spotter hint ----------
R("""σ joins a consonant (π+σ → ψ, κ+σ → ξ, ζ+σ → σ).</p>`;""","""σ joins a consonant (π+σ → ψ, κ+σ → ξ, ζ+σ → σ).</p>${hasCh(8)?'<p class="sub">Deponent verbs work the same way, with their own endings: <span class="gk">ῥυομαι · ῥυ<span class="sig">σ</span>ομαι · <span class="aug">ἐ</span>ρυομην · <span class="aug">ἐ</span>ρυ<span class="sig">σ</span>αμην</span>.</p>':''}`;""")

# ---------- Gender clues ----------
R("""<p class="sub">Names: Ἰησους, Παυλος, Πετρος are masculine; Μαρια is feminine.</p>`);""","""<p class="sub">Names: Ἰησους, Παυλος, Πετρος are masculine; Μαρια is feminine.</p>${hasCh(8)?'<p class="sub"><b>Watch out (Chapter 8):</b> προφητης, μαθητης and Ἰουδας are masculine; ὁδος, ἐρημος, Αἰγυπτος are feminine.</p>':''}`);""")
R("""      if(!ok)showFb(root,false,line,line);
      if(!ok&&g!==null)slip(null,'gender',""","""      if(!ok)showFb(root,false,line+(isTrap(n)?`<p class="tip">💡 ${trapNote(n)}</p>`:''),line);
      if(!ok&&g!==null)slip(null,isTrap(n)?'art-ending':'gender',""")

# ---------- NEW GAME: Which Article? (Duff 8.3: the article follows the gender, not the ending) ----------
R("""/* ================= GAME 5: WHO DID WHAT TO WHOM? ================= */""","""/* ================= GAME: WHICH ARTICLE? (Chapter 8) =================
   A noun form with its article missing. Half the nouns are the Chapter 8 ones whose endings mislead. */
function genWhichArt(){
  const chosen=nounPool(),traps=NOUNS.filter(n=>isTrap(n)&&chUpTo(n.ch)),plain=NOUNS.filter(n=>!isTrap(n)&&chUpTo(n.ch)&&n.d!=='iesous');
  const n=traps.length&&Math.random()<0.55?pick(traps.filter(x=>chosen.includes(x)).length?traps.filter(x=>chosen.includes(x)):traps):pick(plain.length?plain:chosen);
  const num=pick(nums(n)),c=rand(4),form=nform(n,c,num),parses=parsesOf(n,form);
  const valid=new Set(parses.map(p=>ART[n.g][p.num][p.c])),correct=ART[n.g][num][c];
  // the trap: the article the ending seems to ask for (ὁδον → τον, προφητην → την)
  const lookG=n.d==='o_f'?'m':isTrap(n)?'f':null;
  const lookD=n.d==='o_f'?'o_m':n.d==='ma_eta'?'eta':n.d==='ma_alpha'||n.d==='ma_ou'?'alpha':null;
  const look=lookG?uniq(parsesOfEnding(lookD,form.slice(n.stem.length)).map(p=>ART[lookG][p.num][p.c])).filter(a=>!valid.has(a)):[];
  const same=shuffle(uniq([...ART[n.g].sg,...ART[n.g].pl]).filter(a=>!valid.has(a)&&!look.includes(a)));
  const other=shuffle(ALLART.filter(a=>!valid.has(a)&&!same.includes(a)&&!look.includes(a)));
  const opts=shuffle(uniq([correct,...look.slice(0,1),...same.slice(0,2),...other]).slice(0,4));
  return {forms:['wa:'+form],words:[n.lex],key:'Articles · '+(isTrap(n)?'tricky gender':'gender and case'),render(root,api){
    api.setHint(()=>`<h3>${n.lex} — ${GEN[n.g]}</h3>`+nounTable(n,[])+(isTrap(n)?`<p class="sub">${trapNote(n)}</p>`:''));
    root.innerHTML=`<p class="prompt">Which article goes with this noun?</p>
      <div class="gk big"><span style="color:var(--muted)">___</span> ${form}</div><p class="sub center">from <span class="gk">${n.lex}</span>${SES.mode==='learn'?` · ${esc(GL[n.lex]||n.en[0])}`:''}</p>
      <div class="choices g2">${opts.map(a=>`<button class="choice gk" style="font-size:1.5rem" data-a="${a}">${a}</button>`).join('')}</div><div class="fb"></div>`;
    root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
      const a=b.dataset.a,ok=valid.has(a);
      root.querySelectorAll('.choice').forEach(x=>{x.disabled=true;if(!ok&&valid.has(x.dataset.a))x.classList.add('missed')});
      b.classList.add(ok?'ok':'bad');
      const exp=`<p><span class="gk">${ART[n.g].sg[0]} ${n.lex}</span> is <b>${GEN[n.g]}</b>. <span class="gk">${nhtml(n,c,num)}</span> is ${parses.map(p=>plabel(p.c,p.num).toLowerCase()).join(' or ')}.</p>
        <p>So: ${parses.map(p=>`<span class="gk">${ART[n.g][p.num][p.c]} ${form}</span>`).join(' or ')}</p>`+
        (isTrap(n)?`<p class="tip">💡 ${trapNote(n)} The article goes by the gender, not by how the ending looks.</p>`:'')+
        (ok?'':`<p class="sub"><span class="gk">${a}</span> is ${describeArt(a)}.</p>`);
      showFb(root,ok,exp,`<p>Answer: <span class="gk">${[...valid].join(' / ')} ${form}</span></p>`);
      if(!ok)slip(root,look.includes(a)?'art-ending':artParses(a).some(p=>p.g===n.g)?'firstparse':'gender',`${[...valid].join(' / ')} ${form}, not ${a} ${form}`);
      api.finish(ok?1:0,1,ok?null:`___ ${form} → ${[...valid].join(' / ')} (you chose ${a})`);
    });
  }};
}
// the case/number readings an ending has in a noun pattern (used for the trap article)
const parsesOfEnding=(d,e)=>{const r=[];for(const num of ['sg','pl'])for(const c of CO)if(DECL[d][num]&&DECL[d][num][c]===e)r.push({c,num});return r};

/* ================= GAME 5: WHO DID WHAT TO WHOM? ================= */""")

# ---------- register the game ----------
R("""  tense:{title:'Tense Spotter',icon:'⏳',ch:6,""","""  article:{title:'Which Article?',icon:'🏷️',ch:8,desc:'Chapter 8 · pick the article: go by the gender, not the look of the ending',gen:genWhichArt},
  tense:{title:'Tense Spotter',icon:'⏳',ch:6,""")
R("""const APP_CORE=['flash','vocab','gender','verbs','sorter','rain','partner','paradigm','dials','preps','agree','tense','tmachine','moodspot','sentence','why','tmean','mixed'];""",
  """const APP_CORE=['flash','vocab','gender','verbs','sorter','rain','partner','paradigm','dials','preps','agree','tense','tmachine','moodspot','sentence','why','tmean','mixed','article'];""")
R("""games:['paradigm','sorter','verbs','partner','dials']},""","""games:['paradigm','sorter','verbs','partner','dials','article']},""")
R("""  {t:'Endings',items:['paradigm','sorter','hub:parse']},""","""  {t:'Endings',items:['paradigm','sorter','hub:parse','article']},""")
R("""preps:'Prepositions and their cases',""","""preps:'Prepositions and their cases',article:'Chapter 8 · the article goes by the gender',""")
R("testLength:{mixed:15,","testLength:{article:12, mixed:15,")
R("""  mixed:['mt','m',2,'A mix of everything up to the chapter, weighted to the newest.',""","""  article:['ar','e',8,'See a noun form and pick its article. Some nouns look like one gender but are another (προφητης, ὁδος).','choosing the article by gender','nouns',12,'questions',8],
  mixed:['mt','m',2,'A mix of everything up to the chapter, weighted to the newest.',""")
R("""const HW_CORE_DEF=['vocab','gender','verbs','sorter','rain','partner','paradigm','dials','preps','agree','tense','tmachine','moodspot','sentence','why','tmean','mixed'];""",
  """const HW_CORE_DEF=['vocab','gender','verbs','sorter','rain','partner','paradigm','dials','preps','agree','tense','tmachine','moodspot','sentence','why','tmean','mixed','article'];""")
R("""T.settings=Object.assign({},TSET_DEF,T.settings||{});if(!Array.isArray(T.settings.core))T.settings.core=HW_CORE_DEF.slice();""",
  """T.settings=Object.assign({},TSET_DEF,T.settings||{});if(!Array.isArray(T.settings.core))T.settings.core=HW_CORE_DEF.slice();
  if(!T.settings.core8){if(!T.settings.core.includes('article'))T.settings.core.push('article');T.settings.core8=1}""")
R("""const GAMEGEN={verbs:'genVerb',""","""const GAMEGEN={article:'genWhichArt',verbs:'genVerb',""")
R("""const KEYGEN=[""","""const KEYGEN=[['Articles ·',()=>genWhichArt],""")
R("""  if(top>=7&&gameOn('moodspot')){""","""  if(top>=8&&gameOn('article')){L.push([genVerbDep,3],[genWhichArt,3],[genDialsVerb,2],[genMoodSpot,1]);why.push('🆕 Chapter 8 deponents and nouns')}
  else if(top>=7&&gameOn('moodspot')){""")
R("""  const newest=top>=6?['tense','Spot the tense']""","""  const newest=top>=8?['article','Pick the article']:top>=6?['tense','Spot the tense']""")
R("""gender:['gender','decl2','decl1'],verbs:['verbs','contract','eimi','tenses'],""","""gender:['gender','decl2','decl1','confgender'],verbs:['verbs','contract','eimi','tenses','dep','eimi8'],article:['confgender','article'],""")
R("""paradigm:['map','decl2','decl1','article','pron','verbs','contract','adj','adjforms','eimi','tenses'],""","""paradigm:['map','decl2','decl1','article','pron','verbs','contract','adj','adjforms','eimi','tenses','dep','eimi8','confgender'],""")
R("""dials:['map','pron','adj','verbs','tenses'],""","""dials:['map','pron','adj','verbs','tenses','dep'],""")

# ---------- Revision notes for Chapter 8 ----------
R("""
 {id:'sound',ch:2,icon:'🗣️',title:'Reading aloud (Erasmian)',""","""
 {id:'dep',ch:8,icon:'🪞',title:'Deponent verbs',game:'verbs',
  nut:['A second family of verbs with their <b>own endings</b> — but the meaning is just like a normal verb: <span class="gk">ἐρχεται</span> = he comes.','In the word list they end in <b>-ομαι</b> (<span class="gk">ῥυομαι</span>), not -ω. Same ἐ and σ as λυω.'],
  body:()=>`<table class="pt" style="font-size:.88em"><tr><th></th><th>Pres.</th><th>Fut.</th><th>Impf.</th><th>Aor.</th></tr>${[0,1,2,3,4,5].map(i=>`<tr><th>${PNAME[i]}</th>${['pres','fut','impf','aor'].map(t=>`<td class="gk">${tenseHtml(VBY['ῥυομαι'],i,t)}</td>`).join('')}</tr>`).join('')}</table>
    <ul class="tips"><li>The future has the same endings as the present, with σ: <span class="gk">ῥυσομαι</span>.</li><li>The aorist has ‘α’ sounds: <span class="gk">ἐρυσαμην, ἐρυσατο</span>.</li><li>Watch the 2nd singular: <span class="gk">-ῃ, -ου, -ω</span>.</li></ul>`,
  more:()=>moodTable(VBY['ῥυομαι'])+`<p>Parsing: Duff says you can call them <b>middle</b> or <b>deponent</b>. For now, think of two kinds of verb, normal and deponent, each with its own endings.</p>
    <p><span class="gk">ἐρχομαι</span> and its compounds are only used in the present and imperfect for now (their future and aorist are irregular). Careful: <span class="gk">ἠρχομην</span> can be from ἀρχομαι (I began) or ἐρχομαι (I was coming).</p>
    <p><span class="gk">ἁπτομαι</span> takes its object in the genitive: <span class="gk">ἁπτεται του ἱματιου</span> = he touches the garment.</p>`},
 {id:'eimi8',ch:8,icon:'🔹',title:'εἰμι: future and imperfect',game:'verbs',
  nut:['Future: <span class="gk">ἐσομαι, ἐσῃ, ἐσται, ἐσομεθα, ἐσεσθε, ἐσονται</span> — ἐσ + deponent endings (but ἐσται).','Imperfect: <span class="gk">ἠμην, ἠς, ἠν, ἠμεν, ἠτε, ἠσαν</span> — ἠ at the front. There is no aorist.'],
  body:()=>`<h4>Future</h4>`+eimi8Table('fut',-1)+`<h4>Imperfect</h4>`+eimi8Table('impf',-1)+`<p class="sub">Infinitive <span class="gk">εἰναι</span> (to be) · participle <span class="gk">ὠν / ὀντες</span> (being).</p>`,
  more:()=>`<p>The imperfect starts with η because the augment ἐ on ἐ- gives ἠ. There is no aorist: “being” in the past is a continuing state, so Greek uses the imperfect.</p>`},
 {id:'confgender',ch:8,icon:'🏷️',title:'Nouns that look like another gender',game:'article',
  nut:['<span class="gk">ὁ προφητης, ὁ μαθητης, ὁ Ἰουδας</span> are <b>masculine</b>, with endings like ἀρχη / ἡμερα.','<span class="gk">ἡ ὁδος, ἡ ἐρημος, ἡ Αἰγυπτος</span> are <b>feminine</b>, with the endings of λογος.'],
  body:()=>`<table class="pt"><tr><th></th><th>προφητης</th><th>Ἰουδας</th></tr>${CO.map(c=>`<tr><th>${CASES[c]}</th><td class="gk">${ART.m.sg[c]} ${nhtml(NBY['προφητης'],c,'sg')}</td><td class="gk">${ART.m.sg[c]} ${nhtml(NBY['Ἰουδας'],c,'sg')}</td></tr>`).join('')}</table>
    <p class="sub">Plural <span class="gk">οἱ προφηται, τους προφητας, των προφητων, τοις προφηταις</span>. Ἠλιας has genitive <span class="gk">Ἠλιου</span>.</p>`,
  more:()=>`<p>Agreement follows the <b>real</b> gender, not the look of the ending: <span class="gk">τον προφητην, της ὁδου, τῳ πιστῳ Βαρναβᾳ</span>. So learn these nouns with their article.</p>`},
 {id:'sound',ch:2,icon:'🗣️',title:'Reading aloud (Erasmian)',""")

# ---------- coach: two Chapter 8 slips ----------
R("""MISTAKES.find(m=>m.id==='prepcase').tags.push('prepcase');""","""MISTAKES.find(m=>m.id==='prepcase').tags.push('prepcase');
MISTAKES.push(
 {id:'depend',ch:8,t:'Misreading the deponent endings',bad:'ἐρχεσθε → “he comes”',good:'“you (pl) come” — deponent: -ομαι I · -ῃ you · -εται he · -ομεθα we · -εσθε you (pl) · -ονται they',fix:'Learn ῥυομαι’s table. The 2nd singular is the odd one: -ῃ, -ου, -ω.',notes:['dep'],games:['verbs','paradigm'],tags:['dep-person'],stat:'Verbs ·'},
 {id:'artending',ch:8,t:'Choosing the article from the ending, not the gender',bad:'τον ὁδον · την προφητην',good:'την ὁδον (ὁδος is feminine) · τον προφητην (προφητης is masculine)',fix:'The article follows the gender of the noun. Learn these nouns with ὁ / ἡ.',notes:['confgender'],games:['article','gender'],tags:['art-ending'],stat:'Articles ·'});""")
R("""Object.assign(SLIP_SHORT,{pgendat:""","""Object.assign(SLIP_SHORT,{depend:'deponent endings',artending:'article from the ending, not the gender'});
Object.assign(SLIP_SHORT,{pgendat:""")

open(OUT,'w',encoding='utf-8').write(s)
print('chapter 8 ok')
