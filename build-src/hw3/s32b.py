# 32b. Chapter 8 in the games
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s32b COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

# ---- augment note for ῥυομαι (Duff prints ἐρυ-) ----
R("""    else if(v.lex==='ἐχω')N.push('ἐχω is unusual""","""    else if(v.lex==='ῥυομαι')N.push('ἐ + ῥυ- → <span class="gk">ἐρυ-</span> (the ῥ loses its breathing inside the word).');
    else if(v.lex==='ἐχω')N.push('ἐχω is unusual""")

# ---- augment colouring: ῥυομαι's augment is only the ἐ of ἐρυ- ----
R("if(tid==='impf'&&!v.euNo){const [a,b]=diffSpan(st,v.stem);if(b>a)marks.push([a,b,'aug'])}",
  "if(tid==='impf'&&!v.euNo){const [a,b]=v.augEnd?[0,v.augEnd]:diffSpan(st,v.stem);if(b>a)marks.push([a,b,'aug'])}")
R("if(!v.euNo){const [a,b]=diffSpan(st,v.fut);if(b>a)marks.push([a,b,'aug'])}",
  "if(!v.euNo){const [a,b]=v.augEnd?[0,v.augEnd]:diffSpan(st,v.fut);if(b>a)marks.push([a,b,'aug'])}")

# ---- Who's Doing It? ----
R("""function genVerb(){
  if(hasCh(5)&&Math.random()<0.12)return genEimi();
  const v=pick(verbPool()),""","""function genVerbDep(){return genVerb(1)}
function genVerb(depOnly){
  if(depOnly!==1&&hasCh(5)&&Math.random()<0.12)return genEimi();
  const v=pick(depOnly===1?depPool():verbPool()),""")
R("""        (v.type==='ew'&&tid==='impf'?contractTip(v,tid,i):'')+(v.type==='ew'&&tid==='pres'?`<p class="tip">Contract verb: ${UNCON[i]}</p>`:'')+
        `<p class="sub">${T.label} endings: ${T.endsLine}</p>`;
      showFb(root,ok,exp,`<p>Answer: <b>${PERS[i]}</b></p>`);
      if(!ok)slip(root,'person',""","""        (v.type==='ew'&&tid==='impf'?contractTip(v,tid,i):'')+(v.type==='ew'&&tid==='pres'?`<p class="tip">Contract verb: ${UNCON[i]}</p>`:'')+depTip(v,tid)+
        `<p class="sub">${T.label} endings: ${T.endsLine}</p>`;
      showFb(root,ok,exp,`<p>Answer: <b>${PERS[i]}</b></p>`);
      if(!ok)slip(root,isDep(v)?'dep-person':'person',""")
R("""function genEimi(){
  const i=rand(6),form=EIMI.forms[i];""","""// a short note on deponent verbs (Duff 8.1.2): different endings, same meaning
function depTip(v,tid){if(!isDep(v))return '';
  return `<p class="tip">Deponent verb: its endings are different (${tid==='aor'?'-αμην, -ω, -ατο…':tid==='impf'?'-ομην, -ου, -ετο…':'-ομαι, -ῃ, -εται…'}), but it means the same as a normal verb.${v.type==='em'&&(tid==='pres'||tid==='impf')?' The stem’s ε merges with the ending, as in φιλεω.':''}${v.lex==='ἀρχομαι'&&tid==='impf'?' Careful: the imperfect of ἀρχομαι (ἠρχ-) looks just like the imperfect of ἐρχομαι.':''}</p>`}
function genEimi(){
  if(hasCh(8)&&Math.random()<0.6)return genEimi8();
  const i=rand(6),form=EIMI.forms[i];""")
R("""/* ================= GAME 2: ENDING SORTER ================= */""","""// εἰμι future and imperfect (Duff 8.2)
const eimi8Table=(tid,hi)=>{const E=EIMI8[tid];return `<table class="pt"><tr><th></th><th>Form</th><th>Meaning</th></tr>${E.forms.map((f,i)=>`<tr><th>${PNAME[i]}</th><td class="gk ${i===hi?'hl':''}">${f}${E.alt&&E.alt[i].length?' <span class="sub">(or '+E.alt[i].join(', ')+')</span>':''}</td><td>${E.en[i]}</td></tr>`).join('')}</table>`};
function genEimi8(){
  const tid=pick(['fut','impf']),E=EIMI8[tid],i=rand(6),form=E.forms[i];
  return {forms:['eimi:'+form],words:['εἰμι'],key:`Verbs · εἰμι ${PNAME[i]}`,render(root,api){
    api.setHint(()=>`<h3>εἰμι — ${tid==='fut'?'future':'imperfect'}</h3>`+eimi8Table(tid,i));
    root.innerHTML=`<p class="prompt">Who is it about?</p><div class="gk big">${form}</div><p class="sub center">from <span class="gk">εἰμι</span> (I am) · <span class="chip">${tid==='fut'?'future':'imperfect'}</span></p>
      <div class="choices g3">${PERS.map((p,j)=>`<button class="choice" data-j="${j}">${p}<small>${PNAME[j]}</small></button>`).join('')}</div><div class="fb"></div>`;
    root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
      const j=+b.dataset.j,ok=j===i;
      root.querySelectorAll('.choice').forEach(x=>x.disabled=true);
      b.classList.add(ok?'ok':'bad');if(!ok)root.querySelector(`[data-j="${i}"]`).classList.add('missed');
      showFb(root,ok,`<p><span class="gk">${form}</span> = “${E.en[i]}” (${PNAME[i]})</p><p class="sub">${tid==='fut'?'Future of εἰμι: ἐσ + deponent endings (ἐσομαι, ἐσῃ, but ἐσται not ἐσεται).':'Imperfect of εἰμι: ἠμην · ἠς · ἠν · ἠμεν · ἠτε · ἠσαν — ἠ at the front (the augment on ἐ).'}</p>`,`<p>Answer: <b>${PERS[i]}</b></p>`);
      api.finish(ok?1:0,1,ok?null:`${form} = ${E.en[i]}`);
    });
  }};
}

/* ================= GAME 2: ENDING SORTER ================= */""")

# ---- Parsing Dials: a Voice row once Chapter 8 is chosen ----
R("""function verbRowsInfo(){
  const ts=activeTenses();""","""function verbRowsInfo(){
  const ts=activeTenses().concat(hasCh(8)?activeTenses().map(t=>DEPT[t.id]):[]);""")
R("""    if(vals.length>1)rows.push({k:D.k,name:D.name,vals,labels:vals.map(x=>x==='imperfect'?'Imperf.':cap(x)),full:vals});""",
  """    if(vals.length>1)rows.push({k:D.k,name:D.name,vals,labels:vals.map(x=>x==='imperfect'?'Imperf.':x==='middle'?'Middle (dep.)':cap(x)),full:vals.map(x=>VOX[x]||x)});""")
R("""    sub:`from <span class="gk">${v.lex}</span>`+(fixed?` · <span class="chip">${fixed.includes('present')?'present ':''}active indicative</span>`:''),""",
  """    sub:`from <span class="gk">${v.lex}</span>`+(fixed?` · <span class="chip">${fixed}</span>`:''),""")
R("""      (v.type==='ew'&&T.id==='impf'?contractTip(v,'impf',i):'')+(v.type==='ew'&&T.id==='pres'?`<p class="tip">Contract verb: ${UNCON[i]}</p>`:'')+
      `<p class="sub">${T.label} endings: ${T.endsLine}</p>`});""","""      (v.type==='ew'&&T.id==='impf'?contractTip(v,'impf',i):'')+(v.type==='ew'&&T.id==='pres'?`<p class="tip">Contract verb: ${UNCON[i]}</p>`:'')+depTip(v,T.id)+
      `<p class="sub">${T.label} endings: ${T.endsLine}</p>`});""")
R("""const DTIPS={c:'look at the ending (and the article)',""","""const DTIPS={v:'normal endings (-ω, -ον, -α) = active · deponent endings (-ομαι, -ομην, -αμην) = middle',c:'look at the ending (and the article)',""")

# ---- Who Did What to Whom?: deponent verbs, and ἁπτομαι + genitive ----
R("""    const subs=v.dat?persons.filter(n=>n.who==='h'):persons;""","""    const subs=v.dat||v.gen?persons.filter(n=>n.who==='h'):persons;""")
R("""on=pick(sNums(O,v)),oc=v.dat?2:3;
    return buildSentence""","""on=pick(sNums(O,v)),oc=v.dat?2:v.gen?1:3;
    return buildSentence""")
R("""  const vTxt=v.stem+(vi===5?'ουσιν':VEND[v.type][vi]);""","""  const vTxt=isDep(v)?verbForm(v,vi):v.stem+(vi===5?'ουσιν':VEND[v.type][vi]);""")
R("""  const oExp=`<p><span class="gk">${oTxt}</span> is <b>${v.dat?'dative':'accusative'}</b> ${NUMN[on]} (article <span class="gk">${oArt}</span>) → the <b>object</b>.${v.dat?` <span class="gk">${v.lex}</span> takes its object in the dative.`:''}</p>`;""",
  """  const oExp=`<p><span class="gk">${oTxt}</span> is <b>${v.dat?'dative':v.gen?'genitive':'accusative'}</b> ${NUMN[on]} (article <span class="gk">${oArt}</span>) → the <b>object</b>.${v.dat?` <span class="gk">${v.lex}</span> takes its object in the dative.`:v.gen?` <span class="gk">${v.lex}</span> takes its object in the genitive.`:''}</p>`;""")
R("""'<p class="sub">Verb: -ει = he/she/it · -ουσι(ν) = they</p>');""","""'<p class="sub">Verb: -ει = he/she/it · -ουσι(ν) = they</p>'+(hasCh(8)?'<p class="sub">Deponent verb: -εται = he/she/it · -ονται = they</p>':''));""")
# verbs whose object is not accusative stay out of games that put the object in the accusative
R("vp=verbPool().filter(v=>!v.dat&&v.obj.length&&(!o.tense","vp=verbPool().filter(v=>!v.dat&&!v.gen&&v.obj.length&&(!o.tense")
R("const vp=verbPool().filter(v=>!v.dat);","const vp=verbPool().filter(v=>!v.dat&&!v.gen);",3)
R("verbPool().filter(v=>v.aor&&!v.dat&&v.obj.length&&v!==M)","verbPool().filter(v=>v.aor&&!v.dat&&!v.gen&&v.obj.length&&v!==M)")
R("verbPool().filter(x=>x.obj.length&&!x.dat));if(!v)break;","verbPool().filter(x=>x.obj.length&&!x.dat&&!x.gen));if(!v)break;")
R("""if(v.dat)exp+=`""","""if(v.dat||v.gen)exp+=`""")

# ---- word lists: glosses, frequencies, verb info ----
R("""  'καταργεω':'I make ineffective, abolish','μαρτυρεω':'I bear witness, testify','μελλω':'I intend, am about (to)','μετανοεω':'I repent, change my mind'
};""","""  'καταργεω':'I make ineffective, abolish','μαρτυρεω':'I bear witness, testify','μελλω':'I intend, am about (to)','μετανοεω':'I repent, change my mind',
  // Chapter 8 (Duff p. 97–98)
  'ἐρχομαι':'I come, go','ἀπερχομαι':'I depart, go away','διερχομαι':'I cross over','εἰσερχομαι':'I go into, enter','ἐξερχομαι':'I go out, go away',
  'παρερχομαι':'I go by, pass by','προσερχομαι':'I come to, go to, approach','συνερχομαι':'I come together','ἁπτομαι':'I touch','ἀρνεομαι':'I refuse, deny',
  'ἀρχομαι':'I begin','ἀσπαζομαι':'I greet','δεχομαι':'I receive','ἐργαζομαι':'I work','εὐαγγελιζομαι':'I proclaim good news','λογιζομαι':'I calculate, consider',
  'προσευχομαι':'I pray','προσκαλεομαι':'I summon','ῥυομαι':'I rescue',
  'Ἡρῳδης':'Herod','Ἰωαννης':'John','μαθητης':'disciple','προφητης':'prophet','στρατιωτης':'soldier','ὑπηρετης':'servant',
  'Βαρναβας':'Barnabas','Ἰουδας':'Judah, Judas','Σατανας':'Satan','Ἠλιας':'Elijah','Αἰγυπτος':'Egypt','ἐρημος':'wilderness, desolate land','ὁδος':'way, road'
};""")
R("""...VERBS.map(v=>({lex:v.lex,verb:v,g:v.lex+(v.dat?' + dat.':''),""","""...VERBS.map(v=>({lex:v.lex,verb:v,g:v.lex+(v.dat?' + dat.':v.gen?' + gen.':''),""")
R("""const STOPW=new Set(""","""{const j=VOCAB.find(w=>w.lex==='Ἰωαννης');if(j)j.info='<span class="gk">ὁ Ἰωαννης</span> (also spelled Ἰωανης) · masculine, like προφητης'}
const STOPW=new Set(""")
R("""const FREQ={""","""const FREQ8={'ἐρχομαι':634,'ἀπερχομαι':117,'διερχομαι':43,'εἰσερχομαι':194,'ἐξερχομαι':218,'παρερχομαι':29,'προσερχομαι':86,'συνερχομαι':30,'ἁπτομαι':39,
  'ἀρνεομαι':33,'ἀρχομαι':86,'ἀσπαζομαι':59,'δεχομαι':56,'ἐργαζομαι':41,'εὐαγγελιζομαι':54,'λογιζομαι':40,'προσευχομαι':85,'προσκαλεομαι':29,'ῥυομαι':17,
  'Ἡρῳδης':43,'Ἰωαννης':135,'μαθητης':261,'προφητης':144,'στρατιωτης':26,'ὑπηρετης':20,'Βαρναβας':28,'Ἰουδας':44,'Σατανας':36,'Ἠλιας':29,'Αἰγυπτος':25,'ἐρημος':48,'ὁδος':101};
const FREQ={""")
R("""    else if(w.verb)info=`verb${w.verb.type==='ew'?' · contract verb, like φιλεω':''}${w.verb.dat?' · takes the dative':''}`;""",
  """    else if(w.verb)info=`verb${w.verb.type==='ew'?' · contract verb, like φιλεω':w.verb.type==='em'?' · deponent, like ῥυομαι · contract (ε)':w.verb.type==='m'?' · deponent, like ῥυομαι':''}${w.verb.dat?' · takes the dative':w.verb.gen?' · takes the genitive':''}${w.verb.type==='m'&&!w.verb.fut&&w.verb.impf?' · future and aorist come later':''}`;""")

open(OUT,'w',encoding='utf-8').write(s)
exec(open('hw3/s32c.py',encoding='utf-8').read())
