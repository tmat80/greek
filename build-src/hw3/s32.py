# 32. Chapter 8 (Duff pp. 91-99): deponent verbs, εἰμι future/imperfect, nouns of confusing gender, Which Article?
# Forms Duff doesn't show use the standard NT forms. Homework lists (PARAS, RAIN_KINDS) are only appended to.
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s32 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

# ---------- 1. groundwork: homework links accept the new chapters ----------
R("const c=+ch;if(!(c>=2&&c<=7))return null;","const c=+ch;if(!(c>=2&&c<=Math.max(7,...CHAPTERS)))return null;")

# ---------- 2. noun patterns ----------
R("""  iesous:{label:'irregular',sg:['ους','ου','ου','ουν'],pl:null}
};""","""  iesous:{label:'irregular',sg:['ους','ου','ου','ουν'],pl:null},
  // Chapter 8: nouns whose endings mislead (internal order nom, gen, dat, acc)
  ma_eta:{label:'masculine, like προφητης',sg:['ης','ου','ῃ','ην'],pl:['αι','ων','αις','ας']},
  ma_alpha:{label:'masculine, like Ἰουδας',sg:['ας','α','ᾳ','αν'],pl:['αι','ων','αις','ας']},
  ma_ou:{label:'masculine, like Ἰουδας but genitive -ου',sg:['ας','ου','ᾳ','αν'],pl:['αι','ων','αις','ας']},
  o_f:{label:'feminine, but like λογος',sg:['ος','ου','ῳ','ον'],pl:['οι','ων','οις','ους']}
};""")

R("""const NBY=Object.fromEntries(NOUNS.map(n=>[n.lex,n]));""","""// ---- Chapter 8: six masculine nouns like μαθητης, four like Ἰουδας, three feminine nouns like λογος
NOUNS.push(
  N('Ἡρῳδης','Ἡρῳδ','ma_eta','m',8,0,['Herod'],{who:'h',sgOnly:1,noThe:1}),
  N('Ἰωαννης','Ἰωανν','ma_eta','m',8,1,['John'],{who:'h',sgOnly:1,noThe:1}),
  N('μαθητης','μαθητ','ma_eta','m',8,1,['disciple','disciples'],{who:'h'}),
  N('προφητης','προφητ','ma_eta','m',8,1,['prophet','prophets'],{who:'h'}),
  N('στρατιωτης','στρατιωτ','ma_eta','m',8,1,['soldier','soldiers'],{who:'h'}),
  N('ὑπηρετης','ὑπηρετ','ma_eta','m',8,0,['servant','servants'],{who:'h'}),
  N('Βαρναβας','Βαρναβ','ma_alpha','m',8,0,['Barnabas'],{who:'h',sgOnly:1,noThe:1}),
  N('Ἰουδας','Ἰουδ','ma_alpha','m',8,1,['Judas'],{who:'h',sgOnly:1,noThe:1}),
  N('Σατανας','Σαταν','ma_alpha','m',8,0,['Satan'],{sgOnly:1,noThe:1}),
  N('Ἠλιας','Ἠλι','ma_ou','m',8,1,['Elijah'],{who:'h',sgOnly:1,noThe:1}),
  N('Αἰγυπτος','Αἰγυπτ','o_f','f',8,0,['Egypt'],{sgOnly:1,noThe:1}),
  N('ἐρημος','ἐρημ','o_f','f',8,1,['wilderness'],{sgOnly:1}),
  N('ὁδος','ὁδ','o_f','f',8,1,['way','ways'])
);
// nouns that look like one gender but are another (Duff 8.3)
const isTrap=n=>n.d==='o_f'||n.d==='ma_eta'||n.d==='ma_alpha'||n.d==='ma_ou';
const trapNote=n=>n.d==='o_f'?`<span class="gk">${n.lex}</span> ends like <span class="gk">λογος</span> but is <b>feminine</b> (one of three: ὁδος, ἐρημος, Αἰγυπτος).`
  :`<span class="gk">${n.lex}</span> ends like ${n.d==='ma_eta'?'<span class="gk">ἀρχη</span>':'<span class="gk">ἡμερα</span>'} but is <b>masculine</b> (like ${n.d==='ma_eta'?'προφητης, μαθητης':'Ἰουδας, Βαρναβας'}).`;
const NBY=Object.fromEntries(NOUNS.map(n=>[n.lex,n]));""")
R("const NKIND={place:['οἰκος','οἰκια','ἱερον','πλοιον','θαλασσα','οὐρανος','γη','κοσμος','συναγωγη','τοπος','Γαλιλαια']",
  "const NKIND={place:['οἰκος','οἰκια','ἱερον','πλοιον','θαλασσα','οὐρανος','γη','κοσμος','συναγωγη','τοπος','Γαλιλαια','ἐρημος','Αἰγυπτος']")

# ---------- 3. deponent endings (type 'm' like ῥυομαι, 'em' contract like ἀρνεομαι) ----------
R("""   end:{w:['ω','εις','ει','ομεν','ετε','ουσι(ν)'],ew:['ω','εις','ει','ουμεν','ειτε','ουσι(ν)']},
   endsLine:'-ω I""","""   end:{w:['ω','εις','ει','ομεν','ετε','ουσι(ν)'],ew:['ω','εις','ει','ουμεν','ειτε','ουσι(ν)'],m:['ομαι','ῃ','εται','ομεθα','εσθε','ονται'],em:['ουμαι','ῃ','ειται','ουμεθα','εισθε','ουνται']},
   endsLine:'-ω I""")
R("""   end:{w:['ω','εις','ει','ομεν','ετε','ουσι(ν)'],ew:['ω','εις','ει','ομεν','ετε','ουσι(ν)']},
   endsLine:'σ + present""","""   end:{w:['ω','εις','ει','ομεν','ετε','ουσι(ν)'],ew:['ω','εις','ει','ομεν','ετε','ουσι(ν)'],m:['ομαι','ῃ','εται','ομεθα','εσθε','ονται'],em:['ομαι','ῃ','εται','ομεθα','εσθε','ονται']},
   endsLine:'σ + present""")
R("""   end:{w:['ον','ες','ε(ν)','ομεν','ετε','ον'],ew:['ουν','εις','ει','ουμεν','ειτε','ουν']},""",
  """   end:{w:['ον','ες','ε(ν)','ομεν','ετε','ον'],ew:['ουν','εις','ει','ουμεν','ειτε','ουν'],m:['ομην','ου','ετο','ομεθα','εσθε','οντο'],em:['ουμην','ου','ειτο','ουμεθα','εισθε','ουντο']},""")
R("""   end:{w:['α','ας','ε(ν)','αμεν','ατε','αν'],ew:['α','ας','ε(ν)','αμεν','ατε','αν']},""",
  """   end:{w:['α','ας','ε(ν)','αμεν','ατε','αν'],ew:['α','ας','ε(ν)','αμεν','ατε','αν'],m:['αμην','ω','ατο','αμεθα','ασθε','αντο'],em:['αμην','ω','ατο','αμεθα','ασθε','αντο']},""")
R("""const VT=Object.fromEntries(VTENSES.map(t=>[t.id,t]));""","""const VT=Object.fromEntries(VTENSES.map(t=>[t.id,t]));
// Chapter 8: deponent verbs (Duff 8.1). Same ἐ and σ as λυω, their own endings. Duff: call them “deponent” (technically middle voice).
const isDep=v=>!!v&&(v.type==='m'||v.type==='em');
const DEPT={
  pres:{...VT.pres,ch:8,label:'Present indicative (deponent)',voice:'middle',endsLine:'-ομαι I · -ῃ you · -εται he/she/it · -ομεθα we · -εσθε you (pl) · -ονται they'},
  fut:{...VT.fut,ch:8,label:'Future indicative (deponent)',voice:'middle',endsLine:'σ + present deponent endings: -σομαι · -σῃ · -σεται · -σομεθα · -σεσθε · -σονται'},
  impf:{...VT.impf,ch:8,label:'Imperfect indicative (deponent)',voice:'middle',endsLine:'ἐ + -ομην I · -ου you · -ετο he/she/it · -ομεθα we · -εσθε you (pl) · -οντο they'},
  aor:{...VT.aor,ch:8,label:'Aorist indicative (deponent)',voice:'middle',endsLine:'ἐ + σ + -αμην I · -ω you · -ατο he/she/it · -αμεθα we · -ασθε you (pl) · -αντο they'}
};
const VOX={active:'active',middle:'middle (deponent)'};""")

# ---------- 4. the 19 deponent verbs (ἐρχομαι and compounds: present and imperfect only, Duff p. 98) ----------
R("""const VBY=Object.fromEntries(VERBS.map(v=>[v.lex,v]));""","""VERBS.push(
  V('ἐρχομαι','ἐρχ','m',8,['come','comes','came','coming'],[],{impf:'ἠρχ'}),
  V('ἀπερχομαι','ἀπερχ','m',8,['depart','departs','departed','departing'],[],{pre:'ἀπο',impf:'ἀπηρχ'}),
  V('διερχομαι','διερχ','m',8,['cross over','crosses over','crossed over','crossing over'],[],{star:0,pre:'δια',impf:'διηρχ'}),
  V('εἰσερχομαι','εἰσερχ','m',8,['enter','enters','entered','entering'],[],{pre:'εἰς',impf:'εἰσηρχ'}),
  V('ἐξερχομαι','ἐξερχ','m',8,['go out','goes out','went out','going out'],[],{pre:'ἐκ',impf:'ἐξηρχ'}),
  V('παρερχομαι','παρερχ','m',8,['pass by','passes by','passed by','passing by'],[],{star:0,pre:'παρα',impf:'παρηρχ'}),
  V('προσερχομαι','προσερχ','m',8,['approach','approaches','approached','approaching'],[],{pre:'προς',impf:'προσηρχ'}),
  V('συνερχομαι','συνερχ','m',8,['come together','comes together','came together','coming together'],[],{star:0,pre:'συν',impf:'συνηρχ'}),
  V('ἁπτομαι','ἁπτ','m',8,['touch','touches','touched','touching'],['H','ἱματιον'],{star:0,gen:1,fut:'ἁψ',impf:'ἡπτ',aor:'ἡψ'}),
  V('ἀρνεομαι','ἀρν','em',8,['deny','denies','denied','denying'],['P','Σατανας'],{fut:'ἀρνησ',impf:'ἠρν',aor:'ἠρνησ'}),
  V('ἀρχομαι','ἀρχ','m',8,['begin','begins','began','beginning'],[],{fut:'ἀρξ',impf:'ἠρχ',aor:'ἠρξ'}),
  V('ἀσπαζομαι','ἀσπαζ','m',8,['greet','greets','greeted','greeting'],['H'],{fut:'ἀσπασ',impf:'ἠσπαζ',aor:'ἠσπασ'}),
  V('δεχομαι','δεχ','m',8,['receive','receives','received','receiving'],['H','λογος','εὐαγγελιον','βιβλιον'],{fut:'δεξ',impf:'ἐδεχ',aor:'ἐδεξ'}),
  V('ἐργαζομαι','ἐργαζ','m',8,['work','works','worked','working'],[],{fut:'ἐργασ',impf:'ἠργαζ',aor:'ἠργασ'}),
  V('εὐαγγελιζομαι','εὐαγγελιζ','m',8,['proclaim good news','proclaims good news','proclaimed good news','proclaiming good news'],[],{euIn:1,fut:'εὐαγγελισ',impf:'εὐηγγελιζ',aor:'εὐηγγελισ'}),
  V('λογιζομαι','λογιζ','m',8,['consider','considers','considered','considering'],[],{star:0,fut:'λογισ',impf:'ἐλογιζ',aor:'ἐλογισ'}),
  V('προσευχομαι','προσευχ','m',8,['pray','prays','prayed','praying'],[],{pre:'προς',fut:'προσευξ',impf:'προσηυχ',aor:'προσηυξ'}),
  V('προσκαλεομαι','προσκαλ','em',8,['summon','summons','summoned','summoning'],['H'],{star:0,pre:'προς',fut:'προσκαλεσ',impf:'προσεκαλ',aor:'προσεκαλεσ'}),
  V('ῥυομαι','ῥυ','m',8,['rescue','rescues','rescued','rescuing'],['H'],{fut:'ῥυσ',impf:'ἐρυ',aor:'ἐρυσ',augEnd:1})
);
const VBY=Object.fromEntries(VERBS.map(v=>[v.lex,v]));
const depPool=()=>{const p=verbPool().filter(isDep);return p.length?p:VERBS.filter(isDep)};""")

# εἰμι future and imperfect (Duff 8.2)
R("""const EIMI={lex:'εἰμι',ch:5,""","""const EIMI8={fut:{forms:['ἐσομαι','ἐσῃ','ἐσται','ἐσομεθα','ἐσεσθε','ἐσονται'],en:['I will be','you (sg) will be','he/she/it will be','we will be','you (pl) will be','they will be']},
  impf:{forms:['ἠμην','ἠς','ἠν','ἠμεν','ἠτε','ἠσαν'],alt:[[],['ἠσθα'],[],['ἠμεθα'],[],[]],en:['I was','you (sg) were','he/she/it was','we were','you (pl) were','they were']}};
const EIMI={lex:'εἰμι',ch:5,""")

# ---------- 5. the tense engine: a deponent verb's tenses carry deponent labels ----------
R("const tensesOf=v=>activeTenses().filter(t=>t.id==='pres'||v[t.id]);",
  "const tensesOf=v=>activeTenses().filter(t=>t.id==='pres'||v[t.id]).map(t=>isDep(v)?DEPT[t.id]:t);")
R("const fullVerbParse=(T,i)=>`${T.tense} ${T.voice} ${T.mood}",
  "const fullVerbParse=(T,i)=>`${T.tense} ${VOX[T.voice]||T.voice} ${T.mood}")
R("const fullVerbFromP=p=>`${p.t} ${p.v} ${p.m}","const fullVerbFromP=p=>`${p.t} ${VOX[p.v]||p.v} ${p.m}")
# tense notes: contract deponents lengthen ε like -εω verbs; εὐαγγελιζομαι augments inside
R("""    if(v.euNo)N.push(""","""    if(v.euIn)N.push(`A compound of εὐ + ἀγγελιζομαι: the augment goes inside, after εὐ → <span class="gk">${vstem(v,tid)}…</span>`);
    else if(v.euNo)N.push(""")
R("""    if(v.type==='ew')N.push(v.lex.endsWith('καλεω')?'καλεω keeps""","""    if(v.type==='ew'||v.type==='em')N.push(/καλε(ω|ομαι)$/.test(v.lex)?'καλεω keeps""")
# verb tables: note for deponents
R("""  if(v.type==='ew'&&(tid==='pres'||tid==='impf'))r+=`<p class="sub">Contract verb (like φιλεω): the stem's ε merges with the ending.</p>`;""",
  """  if(v.type==='ew'&&(tid==='pres'||tid==='impf'))r+=`<p class="sub">Contract verb (like φιλεω): the stem's ε merges with the ending.</p>`;
  if(isDep(v))r+=`<p class="sub">Deponent verb (like ῥυομαι): its own endings, but it means the same as a normal verb.${v.type==='em'&&(tid==='pres'||tid==='impf')?' The stem’s ε merges with the ending, as in φιλεω.':''}</p>`;""")

open(OUT,'w',encoding='utf-8').write(s)
exec(open('hw3/s32b.py',encoding='utf-8').read())
