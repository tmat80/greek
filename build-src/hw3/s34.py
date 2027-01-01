# 34. Chapter 9 (Duff pp. 100-110): οὑτος / ἐκεινος, uses of αὐτος, ἐγω / συ, reflexives, possessives, conjunctions
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s34 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

# ---------- forms (internal case order: nom, gen, dat, acc) ----------
R("""const NBY=Object.fromEntries(NOUNS.map(n=>[n.lex,n]));""","""// ---- Chapter 9: four more neuter nouns
NOUNS.push(
  N('ἀρνιον','ἀρνι','o_n','n',9,1,['lamb','lambs']),
  N('δενδρον','δενδρ','o_n','n',9,0,['tree','trees']),
  N('μυστηριον','μυστηρι','o_n','n',9,0,['mystery','mysteries']),
  N('ποτηριον','ποτηρι','o_n','n',9,1,['cup','cups'])
);
const NBY=Object.fromEntries(NOUNS.map(n=>[n.lex,n]));""")
R("""const PRON_EN={""","""// ---- Chapter 9 pronouns (Duff 9.1–9.3)
const DEM_OUTOS={m:{sg:['οὑτος','τουτου','τουτῳ','τουτον'],pl:['οὑτοι','τουτων','τουτοις','τουτους']},
  f:{sg:['αὑτη','ταυτης','ταυτῃ','ταυτην'],pl:['αὑται','τουτων','ταυταις','ταυτας']},
  n:{sg:['τουτο','τουτου','τουτῳ','τουτο'],pl:['ταυτα','τουτων','τουτοις','ταυτα']}};
const EKEIN={m:{stem:'ἐκειν',d:'o_m',g:'m'},f:{stem:'ἐκειν',d:'eta',g:'f'},n:{stem:'ἐκειν',d:'pron_n',g:'n'}};
const REFL={m:{stem:'ἑαυτ',d:'o_m',g:'m'},f:{stem:'ἑαυτ',d:'eta',g:'f'},n:{stem:'ἑαυτ',d:'pron_n',g:'n'}};
const PERS_F={'ἐγω':{sg:['ἐγω','ἐμου','ἐμοι','ἐμε'],pl:['ἡμεις','ἡμων','ἡμιν','ἡμας'],alt:{sg:[[],['μου'],['μοι'],['με']],pl:[[],[],[],[]]},
    en:{sg:['I','of me, my','to / for me','me'],pl:['we','of us, our','to / for us','us']}},
  'συ':{sg:['συ','σου','σοι','σε'],pl:['ὑμεις','ὑμων','ὑμιν','ὑμας'],en:{sg:['you','of you, your','to / for you','you'],pl:['you (pl)','of you, your (pl)','to / for you (pl)','you (pl)']}}};
// a form of οὑτος, ἐκεινος, αὐτος or ὁλος
const demForm=(w,g,c,num)=>w==='οὑτος'?DEM_OUTOS[g][num][c]:w==='ἐκεινος'?EKEIN[g].stem+DECL[EKEIN[g].d][num][c]
  :w==='αὐτος'?PRON[g].stem+DECL[PRON[g].d][num][c]:w==='ὁλος'?'ὁλ'+DECL[g==='m'?'o_m':g==='n'?'o_n':'eta'][num][c]:'';
const DEM_WHO={m:['man','men'],f:['woman','women'],n:['thing','things']};
const demEn=(w,g,c,num)=>`${c===1?'of ':c===2?'to / for ':''}${w==='οὑτος'?(num==='pl'?'these':'this'):(num==='pl'?'those':'that')} (${DEM_WHO[g][num==='pl'?1:0]})`;
const demTitle=w=>w==='οὑτος'?'οὑτος αὑτη τουτο':'ἐκεινος ἐκεινη ἐκεινο';
const demTable=w=>gTable((g,num,c)=>w==='ἐκεινος'?`ἐκειν<span class="end">${DECL[EKEIN[g].d][num][c]}</span>`:demForm(w,g,c,num));
const persTable=p=>{const E=PERS_F[p];return `<table class="pt"><tr><th></th><th>Singular</th><th>Plural</th></tr>${CO.map(c=>`<tr><th>${CASES[c]}</th>${['sg','pl'].map(num=>`<td><span class="gk">${E[num][c]}${E.alt&&E.alt[num][c].length?' / '+E.alt[num][c].join(' / '):''}</span><br><small>${E.en[num][c]}</small></td>`).join('')}</tr>`).join('')}</table>`};
const reflTable=()=>{const RC=[3,1,2];return ['sg','pl'].map(num=>`<table class="pt"><tr><th>${num==='sg'?'Singular':'Plural'}</th><th>Masc</th><th>Fem</th><th>Neut</th></tr>${RC.map(c=>`<tr><th>${CASES[c]}</th>${[...'mfn'].map(g=>`<td class="gk">ἑαυτ<span class="end">${DECL[REFL[g].d][num][c]}</span></td>`).join('')}</tr>`).join('')}</table>`).join('')};
const PRON_EN={""")

# objects for the new nouns in sentence games (they only appear once Chapter 9 is chosen)
R("""const depPool=()=>""","""[['βλεπω',['ἀρνιον','δενδρον']],['ἐχω',['ποτηριον','ἀρνιον']],['λαμβανω',['ποτηριον']],['δεχομαι',['ποτηριον']],['λαλεω',['μυστηριον']],['ἀποκαλυπτω',['μυστηριον']]]
  .forEach(([l,o])=>{const v=VBY[l];if(v)o.forEach(x=>{if(!v.obj.includes(x))v.obj.push(x)})});
const depPool=()=>""")

# ---------- word lists ----------
R("""  'Βαρναβας':'Barnabas',""","""  'ἀρνιον':'lamb, sheep','δενδρον':'tree','μυστηριον':'mystery, secret','ποτηριον':'cup',
  'Βαρναβας':'Barnabas',""")
R("""{const j=VOCAB.find(w=>w.lex==='Ἰωαννης');""","""// Chapter 9 (Duff p. 107–108): sixteen pronouns or personal adjectives, twelve conjunctions
VOCAB.push(...[
  ['ἀλληλος','ἀλληλος','each other, one another',1,'x','pronoun · never nominative: ἀλληλων, ἀλληλοις, ἀλληλους · declines like ἐκεινος'],
  ['ἀλλος','ἀλλος ἀλλη ἀλλο','other',1,'a','adjective · declines like ἐκεινος (neuter ἀλλο) · normal position: οἱ ἀλλοι μαθηται · with accents, ἄλλα (other things) ≠ ἀλλά (but)'],
  ['ἑαυτος','ἑαυτον','himself, herself, itself (reflexive)',1,'x','reflexive pronoun · declines like αὐτος · no nominative · plural ἑαυτων, ἑαυτοις, ἑαυτους = ourselves, yourselves, themselves'],
  ['ἐγω','ἐγω, ἡμεις','I, we',1,'x','pronoun · ἐμε or με, ἐμου or μου, ἐμοι or μοι · the nominative only for emphasis'],
  ['ἐκεινος','ἐκεινος ἐκεινη ἐκεινο','that (pl. those)',1,'x','pronoun or adjective · with the article, outside it: ἐκεινος ὁ ἀνθρωπος = that man'],
  ['ἐμαυτος','ἐμαυτον','myself',0,'x','reflexive pronoun · declines like αὐτος · no nominative'],
  ['ἐμος','ἐμος ἐμη ἐμον','my, mine',0,'a','possessive adjective · like ἀγαθος · with the article: ὁ ἐμος λογος'],
  ['κἀγω','κἀγω','and I (= και + ἐγω)',1,'x','και + ἐγω run together'],
  ['ὁλος','ὁλος ὁλη ὁλον','whole, entire',1,'a','adjective · like ἀγαθος, but placed like οὑτος: ὁλος ὁ ὀχλος = the whole crowd'],
  ['οὑτος','οὑτος αὑτη τουτο','this (pl. these)',1,'x','pronoun or adjective · with the article, outside it: οὑτος ὁ ἀδελφος = this brother · αὑτη (this) ≠ αὐτη (she)'],
  ['ποιος','ποιος ποια ποιον','of what kind?',0,'a','question word'],
  ['ποσος','ποσος ποση ποσον','how great? how much?',0,'a','question word'],
  ['σεαυτος','σεαυτον','yourself',1,'x','reflexive pronoun · declines like αὐτος · no nominative'],
  ['σος','σος ση σον','your, yours (sg)',0,'a','possessive adjective · like ἀγαθος · with the article: ὁ σος λογος'],
  ['συ','συ, ὑμεις','you (sg), you (pl)',1,'x','pronoun · σε, σου, σοι · ὑμας, ὑμων, ὑμιν · the nominative only for emphasis'],
  ['τοιουτος','τοιουτος τοιαυτη τοιουτο','of such a kind, such',0,'a','adjective'],
  ['ἀρα','ἀρα','so',0,'x','conjunction · “timid”: never first in its clause'],
  ['γαρ','γαρ','because, for',1,'x','conjunction · “timid”: never first in its clause'],
  ['γε','γε','indeed',0,'x','conjunction · “timid”: never first in its clause'],
  ['δε','δε','but',1,'x','conjunction · “timid” · a weak “but”, often left untranslated · ὁ δε = and he (a new subject)'],
  ['διο','διο','therefore',1,'x','conjunction'],
  ['διοτι','διοτι','because',0,'x','conjunction'],
  ['εἰτε','εἰτε','if',1,'x','conjunction · εἰτε … εἰτε = if … if, whether … or'],
  ['ἐπει','ἐπει','since',0,'x','conjunction'],
  ['μεν','μεν','on the one hand',1,'x','conjunction · “timid” · μεν … δε = on the one hand … on the other · οἱ μεν … οἱ δε = some … others'],
  ['μηποτε','μηποτε','never',0,'x','conjunction'],
  ['οὐν','οὐν','therefore, consequently',1,'x','conjunction · “timid”: never first in its clause'],
  ['τε','τε','and',1,'x','conjunction · “timid” · τε … και = both … and']
].map(([lex,g,gl,star,cat,info])=>({lex,g,gl,ch:9,star,cat,info})));
{const j=VOCAB.find(w=>w.lex==='Ἰωαννης');""")
R("""const FREQ8={""","""const FREQ9={'ἀλληλος':100,'ἀλλος':155,'ἑαυτος':319,'ἐγω':2666,'ἐκεινος':265,'ἐμαυτος':37,'ἐμος':76,'κἀγω':84,'ὁλος':109,'οὑτος':1387,'ποιος':33,'ποσος':27,'σεαυτος':43,'σος':27,'συ':2907,'τοιουτος':57,
  'ἀρα':49,'γαρ':1041,'γε':25,'δε':2792,'διο':53,'διοτι':23,'εἰτε':65,'ἐπει':26,'μεν':179,'μηποτε':25,'οὐν':499,'τε':215,'ἀρνιον':30,'δενδρον':25,'μυστηριον':28,'ποτηριον':31};
const FREQ8={""")
R("Object.assign(FREQ,FREQ8);","Object.assign(FREQ,FREQ8,FREQ9);")

# ---------- Paradigm Builder: five tables, appended ----------
R("""  {id:'o_f',label:'Feminine nouns like λογος',sub:'ὁδος',ch:8,d:'o_f'}
];""","""  {id:'o_f',label:'Feminine nouns like λογος',sub:'ὁδος',ch:8,d:'o_f'},
  // ---- Chapter 9
  {id:'outos',label:'οὑτος (this)',sub:'οὑτος αὑτη τουτο',ch:9,dem:'οὑτος'},
  {id:'ekeinos',label:'ἐκεινος (that)',sub:'ἐκεινος ἐκεινη ἐκεινο',ch:9,dem:'ἐκεινος'},
  {id:'ego',label:'ἐγω, ἡμεις (I, we)',sub:'ἐγω · ἐμε or με…',ch:9,pers:'ἐγω'},
  {id:'su',label:'συ, ὑμεις (you)',sub:'συ · σε · σου…',ch:9,pers:'συ'},
  {id:'heauton',label:'ἑαυτον (himself, herself, itself)',sub:'no nominative',ch:9,refl:1}
];""")
R("""  }else if(P.eimi){""","""  }else if(P.dem){
    const w=P.dem,full=w==='οὑτος';word=w;dash=!full;
    title=`<span class="gk">${demTitle(w)}</span> <span class="sub">· ${full?'this, these':'that, those'}</span>`;
    tables=['Singular','Plural'].map(t=>({title:t,cols:['Masc','Fem','Neut'],rows:CO.map(c=>CASES[c])}));
    ['sg','pl'].forEach((num,t)=>[...'mfn'].forEach((g,k)=>CO.forEach((c,r)=>{const f=demForm(w,g,c,num);
      cells.push({t,r,k,art:'',pre:full?'':'ἐκειν',ans:full?f:f.slice('ἐκειν'.length),key:'Pronouns · '+w,lbl:`${CASEN[c]} ${NUMN[num]} ${GEN[g]}`,c,num,g})})));
    const ans=uniq(cells.map(x=>x.ans));tiles=full?[...ans,'αὐτη','ταυτου','τουτη']:[...ans,'ον','ᾳ'];
    hint=()=>`<h3>${demTitle(w)}</h3>`+demTable(w)+(full?'<p class="sub">τ in most forms, but a rough breathing in οὑτος, αὑτη, οὑτοι, αὑται. ου before an ο sound in the ending, αυ before η or α.</p>':'<p class="sub">Like αὐτος: neuter ἐκεινο (not -ον).</p>');
  }else if(P.pers){
    const E=PERS_F[P.pers];word=P.pers;dash=false;
    title=`<span class="gk">${P.pers==='ἐγω'?'ἐγω, ἡμεις':'συ, ὑμεις'}</span> <span class="sub">· ${P.pers==='ἐγω'?'I, we':'you (sg), you (pl)'}</span>`;
    tables=[{cols:['Singular','Plural'],rows:CO.map(c=>CASES[c])}];
    ['sg','pl'].forEach((num,k)=>CO.forEach((c,r)=>cells.push({t:0,r,k,art:'',pre:'',ans:E[num][c],alt:E.alt?E.alt[num][c]:[],key:'Pronouns · '+P.pers,lbl:`${CASEN[c]} ${NUMN[num]} — ${E.en[num][c]}`,c,num})));
    tiles=[...E.sg,...E.pl,...(E.alt?E.alt.sg.flat():[]),...(P.pers==='ἐγω'?['ὑμεις','σου']:['ἡμεις','μου'])];
    hint=()=>`<h3>${P.pers==='ἐγω'?'ἐγω, ἡμεις':'συ, ὑμεις'}</h3>`+persTable(P.pers)+'<p class="sub">The nominative is used only for emphasis: λυομεν already means “we untie”.</p>';
  }else if(P.refl){
    word='ἑαυτος';const RC=[3,1,2];
    title='<span class="gk">ἑαυτον ἑαυτην ἑαυτο</span> <span class="sub">· himself, herself, itself · themselves</span>';
    tables=['Singular','Plural'].map(t=>({title:t,cols:['Masc','Fem','Neut'],rows:RC.map(c=>CASES[c])}));
    ['sg','pl'].forEach((num,t)=>[...'mfn'].forEach((g,k)=>RC.forEach((c,r)=>cells.push({t,r,k,art:'',pre:'ἑαυτ',ans:DECL[REFL[g].d][num][c],key:'Pronouns · ἑαυτος',lbl:`${CASEN[c]} ${NUMN[num]} ${GEN[g]}`,c,num,g}))));
    const ans=uniq(cells.map(x=>x.ans));tiles=[...ans,'ος','η','οι'];
    hint=()=>'<h3>ἑαυτον — reflexive</h3>'+reflTable()+'<p class="sub">No nominative: “himself” can’t be the subject. ἐμαυτον (myself) and σεαυτον (yourself) go the same way; the plural ἑαυτων, ἑαυτοις, ἑαυτους also means ourselves, yourselves.</p>';
  }else if(P.eimi){""")

# ---------- Parsing Dials: forms of οὑτος and ἐκεινος ----------
R("""  if(chOK(3)&&Math.random()<0.25){
    const g=pick(['m','f','n']),num=pick(['sg','pl']),c=rand(4),form=nform(PRON[g],c,num);""","""  if(chOK(9)&&Math.random()<0.3){
    const w=pick(['οὑτος','ἐκεινος']),g=pick(['m','f','n']),num=pick(['sg','pl']),c=rand(4),form=demForm(w,g,c,num);
    const parses=[];for(const g2 of 'mfn')for(const n2 of ['sg','pl'])for(const c2 of CO)if(demForm(w,g2,c2,n2)===form)parses.push({c:c2,num:n2,g:g2});
    return dialsQ({word:w+':'+form,display:form,parses:parses.map(toP),rows:NOUN_ROWS,key:'Pronouns · '+w,sub:`a form of <span class="gk">${demTitle(w)}</span> (${w==='οὑτος'?'this':'that'})`,
      hint:()=>`<h3>${demTitle(w)}</h3>`+demTable(w),
      explain:()=>`<ul>${parses.map(p=>`<li>${plabel(p.c,p.num,p.g)} → “${demEn(w,p.g,p.c,p.num)}”</li>`).join('')}</ul>`+(parses.length>1?`<p class="tip">💡 More than one answer is possible — context decides.</p>`:'')+
        (w==='οὑτος'&&/^(αὑτ|οὑτ)/.test(form)?`<p class="tip">No τ here: οὑτος, αὑτη, οὑτοι, αὑται start with a rough breathing instead.${form==='αὑτη'?' Don’t confuse αὑτη (this) with αὐτη (she).':''}</p>`:'')});
  }
  if(chOK(3)&&Math.random()<0.25){
    const g=pick(['m','f','n']),num=pick(['sg','pl']),c=rand(4),form=nform(PRON[g],c,num);""")

# ---------- Attributive or Predicative?: what the position means (Duff 9.1.2, 9.2.1) ----------
R("""function genAttrPred(){""","""const WHOLE_N=['ὀχλος','κοσμος','οἰκος','οἰκια','γη','ἡμερα','θαλασσα','λαος','ἐκκλησια','συναγωγη','νομος','βιβλιον','ἱερον','πλοιον','ἐρημος'];
function genPosMean(){
  const pool0=nounPool().filter(n=>!n.noThe&&n.d!=='iesous'),pool=pool0.length?pool0:NOUNS.filter(x=>!x.noThe&&chUpTo(x.ch));
  const n=pick(pool),kinds=['this','that','same','self','self'];if(WHOLE_N.includes(n.lex))kinds.push('whole','whole');
  const k=pick(kinds),num=k==='whole'||n.sgOnly?'sg':pick(nums(n)),c=pick(CO),g=n.g,art=ART[g][num][c],nf=nform(n,c,num),after=Math.random()<0.4;
  const D=w=>demForm(w,g,c,num);
  const gk=k==='this'?(after?`${art} ${nf} ${D('οὑτος')}`:`${D('οὑτος')} ${art} ${nf}`):k==='that'?(after?`${art} ${nf} ${D('ἐκεινος')}`:`${D('ἐκεινος')} ${art} ${nf}`)
    :k==='same'?`${art} ${D('αὐτος')} ${nf}`:k==='self'?(after?`${art} ${nf} ${D('αὐτος')}`:`${D('αὐτος')} ${art} ${nf}`):`${D('ὁλος')} ${art} ${nf}`;
  const w0=num==='pl'?n.en[1]:n.en[0],selfW=num==='pl'?'themselves':!n.who||GROUPS.includes(n.lex)?'itself':g==='f'?'herself':'himself';
  const EN={this:`${num==='pl'?'these':'this'} ${w0}`,that:`${num==='pl'?'those':'that'} ${w0}`,same:`the same ${w0}`,self:`the ${w0} ${selfW}`,whole:`the whole ${w0}`};
  const pre=c===1?'of ':c===2?'to / for ':'',right=pre+EN[k];
  const others=['this','that','same','self','whole'].filter(x=>x!==k&&(x!=='whole'||num==='sg'));
  // the classic slip first: “same” ↔ “himself”
  const ds=(k==='same'?['self']:k==='self'?['same']:[]).concat(shuffle(others.filter(x=>!(k==='same'&&x==='self')&&!(k==='self'&&x==='same'))));
  const opts=shuffle([right,...uniq(ds).slice(0,3).map(x=>pre+EN[x])]);
  const WHY={this:`<span class="gk">${D('οὑτος')}</span> (this) stands outside the article and noun — the predicative position — but it still just means “this”. It never goes between the article and the noun.`,
    that:`<span class="gk">${D('ἐκεινος')}</span> (that) stands outside the article and noun — the predicative position — but it still just means “that”.`,
    same:`<span class="gk">${D('αὐτος')}</span> sits <b>between</b> the article and the noun (attributive position) → “the <b>same</b> …”.`,
    self:`<span class="gk">${D('αὐτος')}</span> stands <b>outside</b> the article and noun (predicative position) → emphatic “${selfW}”.`,
    whole:`<span class="gk">${D('ὁλος')}</span> (whole) is placed like οὑτος, outside the article and noun: “the whole …”.`};
  return {forms:['pm:'+gk],words:[n.lex],key:'Adjectives · position',render(root,api){
    api.setHint(()=>`<h3>What the position means</h3><table class="pt"><tr><th>Greek</th><th>English</th></tr>
      <tr><td class="gk">οὑτος ὁ λογος · ὁ λογος οὑτος</td><td>this word</td></tr><tr><td class="gk">ἐκεινος ὁ λογος · ὁ λογος ἐκεινος</td><td>that word</td></tr>
      <tr><td class="gk">ὁ αὐτος λογος</td><td>the same word</td></tr><tr><td class="gk">αὐτος ὁ λογος · ὁ λογος αὐτος</td><td>the word itself</td></tr>
      <tr><td class="gk">ὁλος ὁ ὀχλος</td><td>the whole crowd</td></tr></table><p class="sub">Only αὐτος changes its meaning with its position.</p>`);
    root.innerHTML=`<p class="prompt">What does it mean?</p><div class="gk big" style="font-size:1.7rem">${gk}</div>
      <div class="choices">${opts.map(o=>`<button class="choice" data-o="${esc(o)}">${esc(o)}</button>`).join('')}</div><div class="fb"></div>`;
    root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
      const o=b.dataset.o,ok=o===right;
      root.querySelectorAll('.choice').forEach(x=>{x.disabled=true;if(!ok&&x.dataset.o===right)x.classList.add('missed')});
      b.classList.add(ok?'ok':'bad');
      showFb(root,ok,`<p class="gk" style="font-size:1.3rem">${gk}</p><p>“${esc(right)}”</p><p class="tip">${WHY[k]}</p>`,`<p>Answer: “${esc(right)}”</p>`);
      if(!ok){const wrongSame=o===pre+EN.same||o===pre+EN.self;slip(root,(k==='same'||k==='self')&&wrongSame?'pos-autos':'attrpred',`${gk} = “${right}”, not “${o}”`)}
      api.finish(ok?1:0,1,ok?null:`${gk} = ${right} (you chose “${o}”)`);
    });
  }};
}
function genAttrPred(){
  if(hasCh(9)&&Math.random()<0.4)return genPosMean();""")

# ---------- chart: the Chapter 9 pronouns ----------
R("""  return `<h4 data-k="art">The article ὁ ἡ το</h4>${articleTable([])}${hasCh(3)?`<h4 data-k="pron">αὐτος αὐτη αὐτο — he, she, it</h4>${pronTable([])}`:''}`;""",
  """  return `<h4 data-k="art">The article ὁ ἡ το</h4>${articleTable([])}${hasCh(3)?`<h4 data-k="pron">αὐτος αὐτη αὐτο — he, she, it</h4>${pronTable([])}`:''}`+
    (hasCh(9)?`<h4 data-k="outos">οὑτος αὑτη τουτο — this</h4>${demTable('οὑτος')}<h4 data-k="ekeinos">ἐκεινος ἐκεινη ἐκεινο — that</h4>${demTable('ἐκεινος')}
      <h4 data-k="ego">ἐγω, ἡμεις — I, we</h4>${persTable('ἐγω')}<h4 data-k="su">συ, ὑμεις — you</h4>${persTable('συ')}<h4 data-k="heauton">ἑαυτον — himself, herself, itself</h4>${reflTable()}
      <p class="sub">οὑτος and ἐκεινος go outside the article: οὑτος ὁ λογος (this word). ὁ αὐτος λογος = the same word; αὐτος ὁ λογος = the word itself.</p>`:'');""")
R("""  eimi_fut:['verbs','eimi8'],""","""  outos:['art','outos'],ekeinos:['art','ekeinos'],ego:['art','ego'],su:['art','su'],heauton:['art','heauton'],eimi_fut:['verbs','eimi8'],""")
R("""  if(w.startsWith('αὐτος:'))return {tab:'art',k:'pron'};""","""  if(w.startsWith('αὐτος:'))return {tab:'art',k:'pron'};
  if(w.startsWith('οὑτος:')&&hasCh(9))return {tab:'art',k:'outos'};if(w.startsWith('ἐκεινος:')&&hasCh(9))return {tab:'art',k:'ekeinos'};
  if(key==='Adjectives · position'&&hasCh(9))return {tab:'art',k:'pron'};""")

# ---------- notes, coach, plan ----------
R("""
 {id:'sound',ch:2,icon:'🗣️',title:'Reading aloud (Erasmian)',""","""
 {id:'dem',ch:9,icon:'👉',title:'This, that, same, himself',game:'attrpred',
  nut:['<span class="gk">οὑτος</span> = this, <span class="gk">ἐκεινος</span> = that. As adjectives they take the article and stand <b>outside</b> it: <span class="gk">οὑτος ὁ ἀδελφος</span> = this brother. So does <span class="gk">ὁλος</span>: ὁλος ὁ ὀχλος = the whole crowd.',
    '<span class="gk">ὁ αὐτος λογος</span> = the same word · <span class="gk">αὐτος ὁ λογος</span> = the word itself.'],
  body:()=>`<h4>οὑτος αὑτη τουτο</h4>${demTable('οὑτος')}<p class="sub">τ in most forms, a rough breathing in οὑτος, αὑτη, οὑτοι, αὑται (like ὁ, ἡ, οἱ, αἱ). ου before an ο sound, αυ before η or α. Don’t confuse <span class="gk">αὑτη</span> (this) with <span class="gk">αὐτη</span> (she).</p><h4>ἐκεινος ἐκεινη ἐκεινο</h4>${demTable('ἐκεινος')}`,
  more:()=>`<p>As pronouns, supply “man”, “woman” or “thing”: <span class="gk">ἐβλεψα ἐκεινους</span> = I saw those people; <span class="gk">ἀρξεται ταυτα</span> = he will begin these things.</p>
    <p><span class="gk">ἑαυτον</span> is the reflexive “himself” (<span class="gk">ὁ κυριος σωζει ἑαυτον</span> = the Lord saves himself); <span class="gk">αὐτος</span> before the article is the emphatic “himself” (<span class="gk">αὐτος ὁ κυριος σωζει τον λαον</span> = the Lord himself saves the people). Duff’s test: delete “himself” — if the meaning stays, it was emphatic.</p>`},
 {id:'pers',ch:9,icon:'🙋',title:'I, you, myself, my',game:'paradigm',
  nut:['<span class="gk">ἐγω, ἡμεις</span> (I, we) and <span class="gk">συ, ὑμεις</span> (you). The nominative is only for emphasis — the verb ending already says who.','“My words” = <span class="gk">οἱ λογοι μου</span>, not λογοι μου: the article is needed.'],
  body:()=>`${persTable('ἐγω')}${persTable('συ')}<h4>Reflexives (no nominative)</h4>${reflTable()}<p class="sub">ἐμαυτον = myself · σεαυτον = yourself · plural ἑαυτων, ἑαυτοις, ἑαυτους for ourselves, yourselves, themselves.</p>`,
  more:()=>`<p>Possessives: <span class="gk">ἐμος</span> (my) and <span class="gk">σος</span> (your, singular) decline like ἀγαθος and also take the article: <span class="gk">ἐκ των προβατων των ἐμων</span> = of my sheep. More often Greek just uses <span class="gk">μου, σου, ἡμων, ὑμων</span>.</p>`},
 {id:'conj',ch:9,icon:'🔗',title:'Timid words and μεν … δε',game:'vocab',
  nut:['“Timid” words never come first in their clause: <span class="gk">ἀρα, γαρ, δε, μεν, οὐν, τε</span> (and γε, ποτε). In English, move them one word earlier.','<span class="gk">μεν … δε</span> = on the one hand … on the other · <span class="gk">οἱ μεν … οἱ δε</span> = some … others.'],
  body:()=>`<ul class="tips"><li><span class="gk">πολλους γαρ ἐθεραπευσεν</span> — because he healed many.</li><li><span class="gk">δε</span> is a weak “but”, often left untranslated; <span class="gk">ἀλλα</span> is the strong “but”. <span class="gk">ὁ δε</span> = and he (a change of subject).</li><li><span class="gk">και</span> = “and”; when “and” isn’t needed, “also” or “even”. <span class="gk">τε … και</span> = both … and.</li></ul>`,
  more:()=>`<p>Greek links almost every sentence to the one before, usually with δε. English doesn’t need that, so δε is often not translated at all.</p>`},
 {id:'sound',ch:2,icon:'🗣️',title:'Reading aloud (Erasmian)',""")
R("""attrpred:['attrpred','eimi'],""","""attrpred:['attrpred','eimi','dem'],""")
R("""paradigm:['map','decl2','decl1','article','pron','verbs','contract','adj','adjforms','eimi','tenses','dep','eimi8','confgender'],""",
  """paradigm:['map','decl2','decl1','article','pron','verbs','contract','adj','adjforms','eimi','tenses','dep','eimi8','confgender','dem','pers'],""")
R("""dials:['map','pron','adj','verbs','tenses','dep'],""","""dials:['map','pron','adj','verbs','tenses','dep','dem'],""")
R("""const GAME_NOTES={vocab:['vocab'],""","""const GAME_NOTES={vocab:['vocab','conj'],""")
R(""" {id:'artending',ch:8,""",""" {id:'posautos',ch:9,t:'Mixing up “the same” and “himself”',bad:'ὁ αὐτος κυριος → “the Lord himself”',good:'“the same Lord” — αὐτος between the article and the noun',fix:'αὐτος inside (ὁ αὐτος κυριος) = same. αὐτος outside (αὐτος ὁ κυριος) = himself.',notes:['dem'],games:['attrpred'],tags:['pos-autos'],stat:'Adjectives · position'},
 {id:'artending',ch:8,""")
R("""Object.assign(SLIP_SHORT,{depend:""","""Object.assign(SLIP_SHORT,{posautos:'“same” vs “himself” (αὐτος)'});
Object.assign(SLIP_SHORT,{depend:""")
R("""  if(top>=8&&gameOn('article')){""","""  if(top>=9&&gameOn('paradigm')){L.push([genPosMean,3],[genDialsNoun,2],[genPara,2],[genWhichArt,1]);why.push('🆕 Chapter 9 pronouns')}
  else if(top>=8&&gameOn('article')){""")
R("""  const newest=top>=8?['article','Pick the article']""","""  const newest=top>=9?['dials','Parse the pronouns']:top>=8?['article','Pick the article']""")

open(OUT,'w',encoding='utf-8').write(s)
print('chapter 9 ok')
