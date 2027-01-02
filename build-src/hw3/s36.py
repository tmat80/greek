# 36. Chapter 10 (Duff pp. 111-122): the relative pronoun, slanted questions, ὁτι, time expressions
# Accents only where Duff uses them to tell forms apart: relative ἥ, ὅ, οἵ, αἵ (the article is ἡ, ὁ, οἱ, αἱ).
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s36 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

# ---------- nouns, verbs, prepositions ----------
R("""  N('ποτηριον','ποτηρι','o_n','n',9,1,['cup','cups'])
);""","""  N('ποτηριον','ποτηρι','o_n','n',9,1,['cup','cups']),
  // Chapter 10
  N('ἀληθεια','ἀληθει','alpha','f',10,1,['truth'],{sgOnly:1,enNoThe:1}),
  N('Πιλατος','Πιλατ','o_m','m',10,1,['Pilate'],{who:'h',sgOnly:1,noThe:1})
);""")
R("""  V('ῥυομαι','ῥυ','m',8,['rescue','rescues','rescued','rescuing'],['H'],{fut:'ῥυσ',impf:'ἐρυ',aor:'ἐρυσ',augEnd:1})
);""","""  V('ῥυομαι','ῥυ','m',8,['rescue','rescues','rescued','rescuing'],['H'],{fut:'ῥυσ',impf:'ἐρυ',aor:'ἐρυσ',augEnd:1}),
  // Chapter 10 (ἡγεομαι: present and future only — its augment doesn't show, η stays η)
  V('ἐγγιζω','ἐγγιζ','w',10,['approach','approaches','approached','approaching'],['H'],{dat:1,fut:'ἐγγισ',impf:'ἠγγιζ',aor:'ἠγγισ'}),
  V('ἡγεομαι','ἡγ','em',10,['lead','leads','led','leading'],[],{star:0,fut:'ἡγησ'}),
  V('θαυμαζω','θαυμαζ','w',10,['marvel','marvels','marvelled','marvelling'],[],{fut:'θαυμασ',impf:'ἐθαυμαζ',aor:'ἐθαυμασ'}),
  V('θεραπευω','θεραπευ','w',10,['heal','heals','healed','healing'],['H'],{fut:'θεραπευσ',impf:'ἐθεραπευ',aor:'ἐθεραπευσ'}),
  V('καθευδω','καθευδ','w',10,['sleep','sleeps','slept','sleeping'],[],{impf:'ἐκαθευδ'})
);""")
R("""const prepsOn=()=>PREPS.filter(p=>chUpTo(p.ch));""","""// Chapter 10: four prepositions that take only the genitive
PREPS.push(Object.assign(PR('ἐμπροσθεν','gen','in front of','in front of','front',['person','place'],1),{ch:10}),
  Object.assign(PR('ἑνεκα','gen','for the sake of','for the sake of',null,['idea','person'],0),{ch:10}),
  Object.assign(PR('περαν','gen','on the other side of','on the other side of',null,['place'],0),{ch:10}),
  Object.assign(PR('χωρις','gen','separate, apart from','apart from',null,['person','idea'],1),{ch:10}));
const prepsOn=()=>PREPS.filter(p=>chUpTo(p.ch));""")

# ---------- the relative pronoun (Duff p. 113) ----------
R("""const demForm=(w,g,c,num)=>""","""const REL={m:{sg:['ὁς','οὑ','ᾡ','ὁν'],pl:['οἵ','ὡν','οἱς','οὑς']},f:{sg:['ἥ','ἡς','ᾑ','ἡν'],pl:['αἵ','ὡν','αἱς','ἁς']},n:{sg:['ὅ','οὑ','ᾡ','ὅ'],pl:['ἁ','ὡν','οἱς','ἁ']}};
const relParses=f=>{const r=[];for(const g of 'mfn')for(const num of ['sg','pl'])for(const c of CO)if(REL[g][num][c]===f)r.push({c,num,g});return r};
const relTable=()=>`<table class="pt"><tr><th></th><th>Masc</th><th>Fem</th><th>Neut</th></tr>${['sg','pl'].map(num=>CO.map(c=>`<tr${c===0&&num==='pl'?' class="sep"':''}><th>${CASES[c]}${num==='pl'?' pl':''}</th>${[...'mfn'].map(g=>`<td class="gk">${REL[g][num][c]} <span class="sub">${ART[g][num][c]}</span></td>`).join('')}</tr>`).join('')).join('')}</table><p class="sub">Grey: the article, for comparison. A short word with a rough breathing is almost always the relative: put τ in place of the breathing and you have the article. ἥ, ὅ, οἵ, αἵ carry an accent to tell them from the article ἡ, ὁ, οἱ, αἱ.</p>`;
const demForm=(w,g,c,num)=>""")

# ---------- word lists ----------
R("""  'ἀρνιον':'lamb, sheep',""","""  'ἀληθεια':'truth','Πιλατος':'Pilate','ἐγγιζω':'I approach, come near','ἡγεομαι':'I lead','θαυμαζω':'I am amazed','θεραπευω':'I heal','καθευδω':'I sleep',
  'ἀρνιον':'lamb, sheep',""")
R("""{const j=VOCAB.find(w=>w.lex==='Ἰωαννης');""","""// Chapter 10 (Duff p. 120)
VOCAB.push(...[
  ['ἀληθινος','ἀληθινος ἀληθινη ἀληθινον','true, genuine, real',0,'a','adjective · like ἀγαθος'],
  ['ἐγγυς','ἐγγυς','near',0,'x','adverb'],['ἐκει','ἐκει','there (in that place)',1,'x','adverb'],['ἐκειθεν','ἐκειθεν','from there',0,'x','adverb'],
  ['εὐθυς','εὐθυς','immediately',1,'x','adverb'],['καθως','καθως','just as',1,'x','adverb'],['καλως','καλως','appropriately, well',0,'x','adverb'],
  ['ναι','ναι','yes, of course',0,'x','particle'],['ὁμοιος','ὁμοιος ὁμοια ὁμοιον','similar, like',0,'a','adjective · like ἁγιος (α after ι) · usually + dative: ὁμοιος αὐτῳ = like him'],
  ['ὁμοιως','ὁμοιως','likewise',1,'x','adverb'],['ὁπου','ὁπου','where',1,'x','adverb'],
  ['ὁς','ὁς ἥ ὅ','who, which, what',1,'x','relative pronoun · gender and number from the noun it refers to, case from its own clause · ἥ, ὅ, οἵ, αἵ are accented to tell them from the article'],
  ['ὁτι','ὁτι','that, because, or “ (marking the beginning of speech)',1,'x','conjunction · three uses: speech marks, “that”, “because”'],
  ['οὑ','οὑ','where',0,'x','adverb · looks like the relative οὑ (of whom, of which)'],['οὐδε','οὐδε','and not',1,'x','conjunction'],
  ['οὐτε','οὐτε','neither',1,'x','conjunction · οὐτε … οὐτε = neither … nor'],['οὑτως','οὑτως','in this manner, thus',1,'x','adverb'],
  ['οὐχι','οὐχι','not, no',1,'x','a stronger οὐ · in a question it expects “yes”'],['πλην','πλην','however, yet',0,'x','conjunction'],
  ['ποθεν','ποθεν;','from where?',0,'x','question word'],['ὡδε','ὡδε','here',1,'x','adverb']
].map(([lex,g,gl,star,cat,info])=>({lex,g,gl,ch:10,star,cat,info})));
{const j=VOCAB.find(w=>w.lex==='Ἰωαννης');""")
R("""const FREQ9={""","""const FREQ10={'ἀληθεια':109,'ἀληθινος':28,'ἐγγυς':31,'ἐκει':105,'ἐκειθεν':37,'εὐθυς':51,'καθως':182,'καλως':37,'ναι':33,'ὁμοιος':45,'ὁμοιως':30,'ὁπου':82,'ὁς':1398,'ὁτι':1296,
  'οὑ':24,'οὐδε':143,'οὐτε':87,'οὑτως':208,'οὐχι':54,'πλην':31,'ποθεν':29,'ὡδε':61,'ἐμπροσθεν':48,'ἑνεκα':26,'περαν':23,'χωρις':41,'Πιλατος':55,'ἐγγιζω':42,'ἡγεομαι':28,'θαυμαζω':43,'θεραπευω':43,'καθευδω':22};
const FREQ9={""")
R("Object.assign(FREQ,FREQ8,FREQ9);","Object.assign(FREQ,FREQ8,FREQ9,FREQ10);")
R("""    if(v.euIn)N.push(""","""    if(v.lex==='ἡγεομαι')N.push('ἡγεομαι already starts with η, so an augment would not show.');
    if(v.euIn)N.push(""")

# ---------- Paradigm Builder: the relative, appended ----------
R("""  {id:'heauton',label:'ἑαυτον (himself, herself, itself)',sub:'no nominative',ch:9,refl:1}
];""","""  {id:'heauton',label:'ἑαυτον (himself, herself, itself)',sub:'no nominative',ch:9,refl:1},
  // ---- Chapter 10
  {id:'rel',label:'The relative: who, which',sub:'ὁς ἥ ὅ',ch:10,rel:1}
];""")
R("""  }else if(P.dem){""","""  }else if(P.rel){
    word='ὁς';dash=false;
    title='<span class="gk">ὁς ἥ ὅ</span> <span class="sub">· who, which, what</span>';
    tables=['Singular','Plural'].map(t=>({title:t,cols:['Masc','Fem','Neut'],rows:CO.map(c=>CASES[c])}));
    ['sg','pl'].forEach((num,t)=>[...'mfn'].forEach((g,k)=>CO.forEach((c,r)=>cells.push({t,r,k,art:'',pre:'',ans:REL[g][num][c],key:'Relatives · forms',lbl:`${CASEN[c]} ${NUMN[num]} ${GEN[g]}`,c,num,g}))));
    tiles=[...uniq(cells.map(x=>x.ans)),'τον','την','ἡ'];
    hint=()=>'<h3>ὁς ἥ ὅ — the relative</h3>'+relTable();
  }else if(P.dem){""")

# ---------- Parsing Dials: relative forms ----------
R("""  if(chOK(9)&&Math.random()<0.3){
    const w=pick(['οὑτος','ἐκεινος'])""","""  if(chOK(10)&&Math.random()<0.3){
    const g=pick(['m','f','n']),num=pick(['sg','pl']),c=rand(4),form=REL[g][num][c],parses=relParses(form);
    return dialsQ({word:'ὁς:'+form,display:form,parses:parses.map(toP),rows:NOUN_ROWS,key:'Relatives · forms',sub:'a form of the relative <span class="gk">ὁς ἥ ὅ</span> (who, which)',
      hint:()=>'<h3>ὁς ἥ ὅ</h3>'+relTable(),
      explain:()=>`<ul>${parses.map(p=>`<li>${plabel(p.c,p.num,p.g)} — like the article <span class="gk">${ART[p.g][p.num][p.c]}</span></li>`).join('')}</ul>`+(parses.length>1?'<p class="tip">💡 More than one answer is possible — the noun it refers to decides.</p>':'')+
        (/[ἥὅ]|οἵ|αἵ/.test(form)?`<p class="tip">The accent shows this is the relative, not the article ${ART[g][num][c]}.</p>`:'<p class="sub">Rough breathing in place of τ → the relative.</p>')});
  }
  if(chOK(9)&&Math.random()<0.3){
    const w=pick(['οὑτος','ἐκεινος'])""")

# ---------- NEW GAME: Who, Which, What? ----------
R("""/* ================= GAME 5: WHO DID WHAT TO WHOM? ================= */""","""/* ================= GAME: WHO, WHICH, WHAT? (Chapter 10) =================
   A sentence with the relative missing. Gender and number come from the noun it points back to; case from its own clause (Duff 10.1.3). */
const REL_PREP=[{p:'εἰς',c:3,gk:'ἐρχονται',en:'they are coming',pe:'into',kind:'place'},{p:'ἐξ',c:1,gk:'ἐξερχονται',en:'they are going',pe:'out of',kind:'place'},
  {p:'ἐν',c:2,gk:'διδασκει',en:'he is teaching',pe:'in',kind:'place'},{p:'περι',c:1,gk:'λαλει',en:'he is speaking',pe:'about',kind:'idea'}];
function genRelative(){
  const VV=VERBS.filter(v=>chUpTo(v.ch)&&!v.dat&&!v.gen&&v.obj.length),NN=NOUNS.filter(n=>chUpTo(n.ch)&&!n.noThe&&n.d!=='iesous');
  const fits=(v,n)=>v.obj.some(o=>o==='P'?!!n.who:o==='H'?n.who==='h':o===n.lex);
  const pres=(v,i)=>verbForm(v,i,'pres').replace('(ν)','ν');
  for(let t=0;t<300;t++){
    const role=pick(['subj','subj','obj','obj','prep']);let A,relC,clauseGk,clauseEn,pre='',V2=null,RP=null;
    if(role==='prep'){RP=pick(REL_PREP);const L=NN.filter(n=>NKIND[RP.kind].includes(n.lex));if(!L.length)continue;A=pick(L);relC=RP.c;pre=RP.p+' ';clauseGk=RP.gk;clauseEn=RP.en}
    else if(role==='subj'){const L=NN.filter(n=>n.who);if(!L.length)continue;A=pick(L);V2=pick(VV);const O=pick(NN.filter(n=>n!==A&&fits(V2,n)));if(!O)continue;
      relC=0;var on=pick(O.sgOnly||GROUPS.includes(O.lex)?['sg']:['sg','pl']);var numA=pick(nums(A));clauseGk=`${pres(V2,numA==='sg'?2:5)} ${ART[O.g][on][3]} ${nform(O,3,on)}`;clauseEn=`${numA==='sg'?V2.en[1]:V2.en[0]} ${np(O,on)}`}
    else{V2=pick(VV);const L=NN.filter(n=>fits(V2,n));if(!L.length)continue;A=pick(L);relC=3;clauseGk=pres(V2,2);clauseEn=`he ${V2.en[1]}`}
    const num=role==='subj'?numA:pick(nums(A));
    // main clause: “This is the …” (antecedent nominative) or “The … sees the …” (antecedent accusative)
    let mainC,mainGk,mainEn;
    const V1s=VV.filter(v=>fits(v,A)),S=pick(NN.filter(n=>n.who==='h'&&n!==A));
    if((Math.random()<0.5||!V1s.length||!S)&&!(A.g==='n'&&num==='pl')){mainC=0;mainGk=`${demForm('οὑτος',A.g,0,num)} ${num==='sg'?'ἐστιν':'εἰσιν'} ${ART[A.g][num][0]} ${nform(A,0,num)}`;mainEn=`${num==='sg'?'This is':'These are'} ${np(A,num)}`}
    else if(V1s.length&&S){const V1=pick(V1s);mainC=3;mainGk=`${ART[S.g].sg[0]} ${nform(S,0,'sg')} ${pres(V1,2)} ${ART[A.g][num][3]} ${nform(A,3,num)}`;mainEn=`${cap(np(S,'sg'))} ${V1.en[1]} ${np(A,num)}`}
    else continue;
    const right=REL[A.g][num][relC],who=!!A.who&&!GROUPS.includes(A.lex);
    const relEn=role==='prep'?`${RP.pe} which`:role==='subj'?(who?'who':'which'):(who?'whom':'which');
    const enLine=`${mainEn} <u>${relEn}</u> ${clauseEn}.`;
    const gkLine=`${mainGk} ${pre}<span class="blank">＿</span> ${clauseGk}.`;
    const og=[...'mfn'].filter(g=>g!==A.g).map(g=>REL[g][num][relC]).filter(f=>f!==right);
    const trapCase=REL[A.g][num][mainC],trapNum=REL[A.g][num==='sg'?'pl':'sg'][relC],trapArt=ART[A.g][num][relC];
    const opts=shuffle(uniq([right,...[trapCase,pick(og.length?og:[trapNum]),trapNum,trapArt].filter(f=>f&&f!==right)]).slice(0,4));
    if(opts.length<3)continue;
    const job=role==='subj'?`the <b>subject</b> of <span class="gk">${clauseGk.split(' ')[0]}</span> → nominative`:role==='obj'?`the <b>object</b> of <span class="gk">${clauseGk}</span> → accusative`:`after <span class="gk">${RP.p}</span> → ${CASEN[relC].toLowerCase()}`;
    return {forms:['rl:'+gkLine],words:['rel:'+A.lex],key:'Relatives · '+(role==='prep'?'after a preposition':role==='subj'?'subject':'object'),render(root,api){
      api.setHint(()=>'<h3>Two steps</h3><ol><li>Find the noun it points back to → its <b>gender</b> and <b>number</b>.</li><li>Find its job in its own clause → its <b>case</b>.</li></ol>'+relTable());
      root.innerHTML=`<p class="prompt">Which relative fills the gap?</p><div class="gk" style="font-size:1.35rem;line-height:1.6;text-align:center">${gkLine}</div><p class="sub center">${enLine}</p>
        <div class="choices g2">${opts.map(o=>`<button class="choice gk" style="font-size:1.5rem" data-o="${o}">${o}</button>`).join('')}</div><div class="fb"></div>`;
      root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
        const o=b.dataset.o,ok=o===right;
        root.querySelectorAll('.choice').forEach(x=>{x.disabled=true;if(!ok&&x.dataset.o===right)x.classList.add('missed')});
        b.classList.add(ok?'ok':'bad');
        const exp=`<p>1. It points back to <span class="gk">${nform(A,mainC,num)}</span> → <b>${GEN[A.g]} ${NUMN[num]}</b>.</p><p>2. In its own clause it is ${job}.</p><p>So: <span class="gk">${pre}${right}</span> (${plabel(relC,num,A.g).toLowerCase()})</p>`+
          (ok?'':o===trapCase?'<p class="tip">💡 That copies the case of the noun it points back to. The relative takes its case from its <b>own</b> clause.</p>'
            :o===trapArt?'<p class="tip">💡 That is the article. The relative has a rough breathing where the article has τ.</p>'
            :`<p class="tip">💡 Match the gender and number of <span class="gk">${A.lex}</span> (${GEN[A.g]}).</p>`);
        showFb(root,ok,exp,`<p>Answer: <span class="gk">${right}</span></p>`);
        if(!ok)slip(root,o===trapCase?'rel-case':'rel-agree',`${pre}${right}, not ${o}`);
        api.finish(ok?1:0,1,ok?null:`${mainGk} ${pre}${right} ${clauseGk} (you chose ${o})`);
      });
    }};
  }
  return genDialsNoun();
}

/* ---- οὐ or μη?: slanted questions (Duff 10.2) ---- */
function genSlant(){
  for(let t=0;t<100;t++){
    const v=pick(VERBS.filter(x=>chUpTo(x.ch)&&x.obj.length&&!x.dat&&!x.gen)),NN=NOUNS.filter(n=>chUpTo(n.ch)&&n.d!=='iesous');
    const S=pick(NN.filter(n=>n.who==='h'&&!GROUPS.includes(n.lex))),O=pick(NN.filter(n=>n!==S&&!n.noThe&&v.obj.some(o=>o==='P'?!!n.who:o==='H'?n.who==='h':o===n.lex)));if(!S||!O)continue;
    const on=pick(O.sgOnly||GROUPS.includes(O.lex)?['sg']:['sg','pl']),vf=verbForm(v,2,'pres').replace('(ν)','ν'),yes=Math.random()<0.5;
    const first=bare(vf[0]),rough=vf.normalize('NFD').includes('\\u0314');
    const neg=yes?(Math.random()<0.3?'οὐχι':'αεηιουω'.includes(first)?(rough?'οὐχ':'οὐκ'):'οὐ'):(Math.random()<0.3?'μητι':'μη');
    const gk=`${neg} ${vf} ${ART[S.g].sg[0]} ${nform(S,0,'sg')} ${ART[O.g][on][3]} ${nform(O,3,on)};`;
    const he=S.g==='f'?'she':'he',sE=cap(np(S,'sg')),oE=np(O,on);
    const en=yes?`${sE} ${v.en[1]} ${oE}, doesn’t ${he}?`:`${sE} doesn’t ${v.en[0]} ${oE}, does ${he}?`;
    const en2=yes?`Surely ${np(S,'sg')} ${v.en[1]} ${oE}?`:`Surely ${np(S,'sg')} doesn’t ${v.en[0]} ${oE}?`;
    return {forms:['sq:'+gk],words:[v.lex],key:'Moods · slanted questions',render(root,api){
      api.setHint(()=>'<h3>Slanted questions</h3><table class="pt"><tr><th class="gk">μη … ; μητι … ;</th><td>expects “no”: Surely … not …? / … doesn’t …, does he?</td></tr><tr><th class="gk">οὐ … ; οὐχι … ;</th><td>expects “yes”: … isn’t it? / … doesn’t he?</td></tr></table><p class="sub">As question words they come first in the sentence.</p>');
      root.innerHTML=`<p class="prompt">Which answer does the question expect?</p><div class="gk big" style="font-size:1.6rem">${gk}</div>
        <div class="choices g2"><button class="choice" data-y="1">Yes<small>“…, doesn’t ${he}?”</small></button><button class="choice" data-y="0">No<small>“Surely … not?”</small></button></div><div class="fb"></div>`;
      root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
        const ok=(b.dataset.y==='1')===yes;
        root.querySelectorAll('.choice').forEach(x=>{x.disabled=true;if(!ok&&(x.dataset.y==='1')===yes)x.classList.add('missed')});
        b.classList.add(ok?'ok':'bad');
        showFb(root,ok,`<p>“${esc(en)}” or “${esc(en2)}”</p><p class="tip"><span class="gk">${neg}</span> at the start of a question expects <b>${yes?'yes':'no'}</b>.${yes?'':' (As a plain negative μη would not go with an indicative — so here it must be the question word.)'}</p>`,`<p>Answer: <b>${yes?'Yes':'No'}</b></p>`);
        if(!ok)slip(root,'slant',`${neg} … ; expects “${yes?'yes':'no'}”`);
        api.finish(ok?1:0,1,ok?null:`${gk} expects “${yes?'yes':'no'}”`);
      });
    }};
  }
  return null;
}

/* ---- Why Is It That?: time expressions (Duff 10.4) ---- */
const TIME_X=[{gk:'δυο ἡμερας',c:3,en:'For two days',n:'ἡμερας',note:'ἡμερας could be genitive singular, but δυο (two) shows it is plural.'},{gk:'πολλας ἡμερας',c:3,en:'For many days',n:'ἡμερας'},{gk:'ὁλην την ἡμεραν',c:3,en:'The whole day',n:'ἡμεραν'},
  {gk:'της ἡμερας',c:1,en:'During the day (by day)',n:'ἡμερας',note:'ἡμερας could be accusative plural, but της shows it is genitive singular.'},{gk:'του σαββατου',c:1,en:'During the Sabbath',n:'σαββατου'},{gk:'ἐκεινης της ὡρας',c:1,en:'During that hour',n:'ὡρας'},
  {gk:'τῃ ἡμερᾳ ἐκεινῃ',c:2,en:'On that day',n:'ἡμερᾳ'},{gk:'τῳ σαββατῳ',c:2,en:'On the Sabbath',n:'σαββατῳ'},{gk:'ἐκεινῃ τῃ ὡρᾳ',c:2,en:'At that hour',n:'ὡρᾳ'}];
const TIME_T=[['ἀκουουσιν του κυριου','they listen to the Lord'],['προσευχεται','he prays'],['διδασκει τους μαθητας','he teaches the disciples'],['ἐρχονται εἰς το ἱερον','they come into the temple']];
const TIME_OPT={3:'How long (“for …”)',1:'During which time (“during”, “by”)',2:'At which time (“on”, “at”)'};
function genTimeExp(){
  const X=pick(TIME_X),T=pick(TIME_T),gk=`${X.gk} ${T[0]}.`,right=TIME_OPT[X.c];
  return {forms:['tx:'+gk],words:['ἡμερα'],key:'Why · time expressions',render(root,api){
    api.setHint(()=>'<h3>Time without a preposition</h3><table class="pt"><tr><th>Accusative</th><td>how long — “for two days”</td></tr><tr><th>Genitive</th><td>during — “by day”</td></tr><tr><th>Dative</th><td>at which — “on the day”</td></tr></table>');
    root.innerHTML=`<p class="prompt">Why is <span class="gk">${X.n}</span> ${CASEN[X.c].toLowerCase()}?</p><div class="gk big" style="font-size:1.5rem">${gk}</div>
      <div class="choices">${[3,1,2].map(c=>`<button class="choice" data-c="${c}">${TIME_OPT[c]}</button>`).join('')}</div><div class="fb"></div>`;
    root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
      const ok=+b.dataset.c===X.c;
      root.querySelectorAll('.choice').forEach(x=>{x.disabled=true;if(!ok&&+x.dataset.c===X.c)x.classList.add('missed')});
      b.classList.add(ok?'ok':'bad');
      showFb(root,ok,`<p>“${X.en} ${T[1]}.”</p><p class="tip">A time phrase with no preposition: ${CASEN[X.c].toLowerCase()} = ${TIME_OPT[X.c].toLowerCase()}.</p>${X.note?`<p class="sub">${X.note}</p>`:''}`,`<p>Answer: ${right}</p>`);
      if(!ok)slip(root,'time-case',`${X.gk}: ${CASEN[X.c].toLowerCase()} = ${right}`);
      api.finish(ok?1:0,1,ok?null:`${X.gk} (${CASEN[X.c].toLowerCase()}) = ${right}`);
    });
  }};
}

/* ================= GAME 5: WHO DID WHAT TO WHOM? ================= */""")
R("""function genNeg(){""","""function genNeg(){
  if(hasCh(10)&&Math.random()<0.35){const q=genSlant();if(q)return q}""")
R("""function genWhy(){""","""function genWhy(){
  if(hasCh(10)&&Math.random()<0.25)return genTimeExp();""")

# ---------- register ----------
R("""  article:{title:'Which Article?',""","""  relative:{title:'Who, Which, What?',icon:'🪢',ch:10,desc:'Chapter 10 · the relative: gender and number from the noun, case from its own clause',gen:genRelative},
  article:{title:'Which Article?',""")
R("""'tmean','mixed','article'];""","""'tmean','mixed','article','relative'];""",2)
R("""  {t:'Reading',items:['hub:read','preps']},""","""  {t:'Reading',items:['hub:read','preps','relative']},""")
R("""games:['sentence','subjobj','chain','why','preps']""","""games:['sentence','subjobj','chain','why','preps','relative']""")
R("""article:'Chapter 8 · the article goes by the gender',""","""article:'Chapter 8 · the article goes by the gender',relative:'Chapter 10 · who, which, what',""")
R("testLength:{article:12,","testLength:{relative:12, article:12,")
R("""  article:['ar','e',8,""","""  relative:['rl','s',10,'A sentence with the relative missing. Pick it: gender and number from the noun it points back to, case from its own clause.','the relative pronoun','sentences',12,'questions',10],
  article:['ar','e',8,""")
R("""  if(!T.settings.core8){""","""  if(!T.settings.core10){if(!T.settings.core.includes('relative'))T.settings.core.push('relative');T.settings.core10=1}
  if(!T.settings.core8){""")
R("""const GAMEGEN={article:'genWhichArt',""","""const GAMEGEN={relative:'genRelative',article:'genWhichArt',""")
R("""const KEYGEN=[['Articles ·',()=>genWhichArt],""","""const KEYGEN=[['Relatives ·',()=>genRelative],['Moods · slanted',()=>genSlant],['Why · time',()=>genTimeExp],['Articles ·',()=>genWhichArt],""")
R("""  if(top>=9&&gameOn('paradigm')){""","""  if(top>=10&&gameOn('relative')){L.push([genRelative,4],[genTimeExp,1],[genDialsNoun,1]);if(gameOn('negq'))L.push([genSlant,2]);why.push('🆕 Chapter 10 relatives, questions, time')}
  else if(top>=9&&gameOn('paradigm')){""")
R("""  const newest=top>=9?""","""  const newest=top>=10?['relative','Who, which, what?']:top>=9?""")

# ---------- chart, help, notes, coach ----------
R("""      <p class="sub">οὑτος and ἐκεινος go outside the article: οὑτος ὁ λογος (this word). ὁ αὐτος λογος = the same word; αὐτος ὁ λογος = the word itself.</p>`:'');""",
  """      <p class="sub">οὑτος and ἐκεινος go outside the article: οὑτος ὁ λογος (this word). ὁ αὐτος λογος = the same word; αὐτος ὁ λογος = the word itself.</p>`:'')+
    (hasCh(10)?`<h4 data-k="rel">ὁς ἥ ὅ — who, which, what</h4>${relTable()}`:'');""")
R("""  outos:['art','outos'],""","""  rel:['art','rel'],outos:['art','outos'],""")
R("""  if(w.startsWith('οὑτος:')&&hasCh(9))""","""  if((w.startsWith('ὁς:')||w.startsWith('rel:'))&&hasCh(10))return {tab:'art',k:'rel'};
  if(w.startsWith('οὑτος:')&&hasCh(9))""")
R("""  vocab:[[9,`""","""  negq:[[10,`<p><b>Chapter 10 — slanted questions:</b> some questions start with <span class="gk">μη</span> or <span class="gk">οὐ</span>. μη (μητι) expects “no”; οὐ (οὐχι) expects “yes”.</p>`]],
  why:[[10,`<p><b>Chapter 10 — time:</b> with no preposition, accusative = how long, genitive = during, dative = at which time.</p>`]],
  preps:[[10,`<p><b>Chapter 10:</b> ἐμπροσθεν, ἑνεκα, περαν, χωρις take only the genitive.</p>`]],
  vocab:[[9,`""")
R("""  paradigm:[[8,`""","""  paradigm:[[10,`<p><b>Chapter 10:</b> the relative table (ὁς ἥ ὅ) is built from whole words. Compare the article: the relative has a rough breathing where the article has τ.</p>`],[8,`""")
R("""    [9,`<p><b>Chapter 9:</b> some forms are from""","""    [10,`<p><b>Chapter 10:</b> some forms are from the relative <span class="gk">ὁς ἥ ὅ</span>. Often more than one parse fits (οὑ, ᾡ, ὡν); any right one counts.</p>`],
    [9,`<p><b>Chapter 9:</b> some forms are from""")
R("""  article:{t:'Which Article?',""","""  relative:{t:'Who, Which, What?',b:`<p>A sentence has the relative (who, which) missing. Tap the right form.</p><ol><li>Find the noun it points back to → <b>gender</b> and <b>number</b>.</li><li>Find its job in its own clause → <b>case</b> (subject → nominative, object → accusative, after a preposition → that preposition’s case).</li></ol>
    <p><span class="gk">ὁ κυριος ἐπεμψεν τον ἀγγελον ὁς ἐβλεψεν την θαλασσαν</span> — ἀγγελον is masculine singular; “who” is the subject of ἐβλεψεν → <span class="gk">ὁς</span>.</p><p class="sub">The English line shows the meaning. The underlined word is the one to find.</p>`},
  article:{t:'Which Article?',""")
R("""
 {id:'sound',ch:2,icon:'🗣️',title:'Reading aloud (Erasmian)',""","""
 {id:'rel',ch:10,icon:'🪢',title:'The relative: who, which',game:'relative',
  nut:['<span class="gk">ὁς ἥ ὅ</span> = who, which, what. It looks like the article with a rough breathing in place of τ.','<b>Number and gender</b> from the noun it points back to; <b>case</b> from its job in its own clause.'],
  body:()=>relTable()+`<p><span class="gk">τηρουσιν τον νομον ὁν διδασκει</span> = they keep the law which he teaches (νομον: masculine singular; “which” is the object → ὁν).</p>`,
  more:()=>`<p>The relative clause often comes in the middle: <span class="gk">τα τεκνα ἁ ἐδιδασκον κραζει</span> = the children whom I was teaching are crying out. The noun it points back to is often left out: <span class="gk">ἁ βλεπω φιλω</span> = I like what I see.</p>`},
 {id:'slant',ch:10,icon:'❔',title:'Slanted questions, ὁτι',game:'negq',
  nut:['A question starting with <span class="gk">μη</span> (μητι) expects “no”: <span class="gk">μη και ὑμεις θελετε ὑπαγειν;</span> — you don’t want to go away too, do you?','One starting with <span class="gk">οὐ</span> (οὐχι) expects “yes”: … isn’t it?'],
  body:()=>`<h4>ὁτι has three uses</h4><ul class="tips"><li>Speech marks: <span class="gk">λεγει ὁτι …</span> = he says, “…”</li><li>“That” after saying or thinking: <span class="gk">θεωρω ὁτι προφητης εἰ συ</span> = I see that you are a prophet.</li><li>“Because”.</li></ul>`,
  more:()=>`<p>In reported speech Greek keeps the tense of the original words: <span class="gk">ἠκουσεν ὁτι Ἰησους ἐρχεται</span> = she heard that Jesus <b>was</b> coming (the original words: “Jesus is coming”).</p>`},
 {id:'timeexp',ch:10,icon:'⏰',title:'Time expressions',game:'why',
  nut:['No preposition, just the case: accusative = how long, genitive = during, dative = at which time.','<span class="gk">δυο ἡμερας</span> = for two days · <span class="gk">της ἡμερας</span> = by day · <span class="gk">τῃ ἡμερᾳ</span> = on the day.'],
  body:()=>`<table class="pt"><tr><th>Accusative</th><td class="gk">δυο ἡμερας ἀκουουσιν</td><td>For two days they listen</td></tr><tr><th>Genitive</th><td class="gk">της ἡμερας ἀκουουσιν</td><td>During the day they listen</td></tr><tr><th>Dative</th><td class="gk">τῃ ἡμερᾳ ἀκουουσιν</td><td>On the day they listen</td></tr></table><p class="sub">Sometimes ἐν is added to the dative (ἐν τῃ ἡμερᾳ) — same meaning.</p>`,
  more:()=>`<p>ἡμερας alone could be genitive singular or accusative plural. A word next to it decides: <span class="gk">δυο</span> (two) → plural; <span class="gk">της</span> → genitive singular.</p>`},
 {id:'sound',ch:2,icon:'🗣️',title:'Reading aloud (Erasmian)',""")
R("""const KEYGEN=[""","""Object.assign(GAME_NOTES,{relative:['rel']});GAME_NOTES.negq=(GAME_NOTES.negq||[]).concat('slant');GAME_NOTES.why=(GAME_NOTES.why||[]).concat('timeexp');
const KEYGEN=[""")
R(""" {id:'posautos',ch:9,""",""" {id:'relcase',ch:10,t:'Giving the relative the case of its noun',bad:'τον ἀγγελον ὁν ἐβλεψεν την θαλασσαν',good:'τον ἀγγελον ὁς ἐβλεψεν … — “who” is the subject of ἐβλεψεν',fix:'Gender and number from the noun; case from the relative’s own clause.',notes:['rel'],games:['relative'],tags:['rel-case'],stat:'Relatives ·'},
 {id:'relagree',ch:10,t:'Relative in the wrong gender or number',bad:'την συναγωγην εἰς ὁν ἐρχονται',good:'εἰς ἡν — συναγωγη is feminine singular',fix:'Check the noun it points back to: its gender and number.',notes:['rel'],games:['relative','dials'],tags:['rel-agree'],stat:'Relatives ·'},
 {id:'slanted',ch:10,t:'Reading slanted questions the wrong way round',bad:'μη … ; → expects “yes”',good:'μη expects “no”; οὐ expects “yes”',fix:'μη (μητι) → “Surely not?” · οὐ (οὐχι) → “…, isn’t it?”',notes:['slant'],games:['negq'],tags:['slant'],stat:'Moods · slanted'},
 {id:'timecase',ch:10,t:'Mixing up the time cases',bad:'δυο ἡμερας → “on two days”',good:'“for two days” — accusative = how long',fix:'Accusative how long · genitive during · dative at which time.',notes:['timeexp'],games:['why'],tags:['time-case'],stat:'Why · time'},
 {id:'posautos',ch:9,""")
R("""Object.assign(SLIP_SHORT,{posautos:""","""Object.assign(SLIP_SHORT,{relcase:'relative: case from its own clause',relagree:'relative: gender and number',slanted:'slanted questions',timecase:'time cases'});
Object.assign(SLIP_SHORT,{posautos:""")

open(OUT,'w',encoding='utf-8').write(s)
print('chapter 10 ok')
