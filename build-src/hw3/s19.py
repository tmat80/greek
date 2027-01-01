# 19. Adaptive help: harder preposition choices, named paradigm slips, hint offer, missed questions return, old confusions, warm-up, mode tip
s=open(OUT,encoding='utf-8').read()
def rep7(a,b,cnt=1):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,cnt)

HELPERS=r'''
/* ================= ADAPTIVE HELP (all kept on this phone) ================= */
// ---- confusions: “for this answer, the student once chose that one”. Each confusion needs two right answers (with it on screen) to fade. ----
const CONF=(()=>{try{const c=JSON.parse(localStorage.getItem('gk-conf'));return c&&typeof c==='object'?c:{}}catch(e){return {}}})();
function confAdd(k,wrong){if(!k||wrong==null)return;const m=CONF[k]=CONF[k]||{};m[wrong]=Math.min(4,(m[wrong]||0)+2);const ks=Object.keys(CONF);if(ks.length>300)delete CONF[ks[0]];save('gk-conf',CONF)}
function confRight(k,shown){const m=CONF[k];if(!m)return;let ch=0;for(const w of shown)if(m[w]){m[w]--;ch=1;if(m[w]<=0)delete m[w]}if(!Object.keys(m).length)delete CONF[k];if(ch)save('gk-conf',CONF)}
const confOf=k=>Object.keys(CONF[k]||{});
// ---- look-alike words for the Vocab Quiz ----
const plainGk=x=>x.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function lev(a,b){const d=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){let p=d[0];d[0]=i;for(let j=1;j<=b.length;j++){const t=d[j];d[j]=Math.min(d[j]+1,d[j-1]+1,p+(a[i-1]===b[j-1]?0:1));p=t}}return d[b.length]}
function lookAlike(w,L){const b=plainGk(w.g);if(b.length<3)return [];
  return shuffle(L.filter(x=>{const a=plainGk(x.g);if(a===b||a.length<3)return false;return lev(a,b)<=(b.length>=5?2:1)||(a.slice(0,3)===b.slice(0,3)&&a.slice(-2)===b.slice(-2))}))}
// ---- prepositions: wrong choices that teach ----
const PGRP={into:'m',outof:'m',from:'m',towards:'m',through:'m',onto:'m',alongside:'m',in:'p',on:'p',above:'p',under:'p',beside:'p',behind:'p',front:'p',outside:'p',around:'p',before:'t',after:'t',until:'t',with:'c',against:'c'};
const PTWIN={into:['outof','in','towards'],outof:['into','from'],from:['outof','towards'],towards:['into','from'],through:['into','alongside'],onto:['on','into'],on:['onto','above','in'],in:['into','on'],
  above:['under','on'],under:['above','on'],before:['after','until'],after:['before','with'],until:['before','after'],with:['beside','after'],beside:['with','alongside'],alongside:['beside','through'],
  behind:['front','beside'],front:['behind','beside'],outside:['in','around'],around:['outside','beside'],against:['towards','with']};
const prepId=p=>p.lex+'|'+p.c;
const prepById=id=>prepsOn().find(q=>prepId(q)===id);
/* Order of wrong choices: a 2-case preposition always shows its other case; ἐπι and παρα (3 cases, close meanings) never show their other cases.
   Then this student's own past confusions, then the look-alike pictures / meanings, then the rest. */
function prepRivals(p,pool){
  const same=prepsOn().filter(q=>q.lex===p.lex&&q!==p),three=same.length>=2;
  const conf=confOf('p:'+prepId(p)).map(prepById).filter(Boolean);
  const twin=(PTWIN[p.pic]||[]).flatMap(x=>pool.filter(q=>q.pic===x));
  const grp=pool.filter(q=>q.pic&&PGRP[q.pic]&&PGRP[q.pic]===PGRP[p.pic]);
  const kind=pool.filter(q=>q.kinds.some(k=>p.kinds.includes(k)));
  return uniq([...(three?[]:same),...shuffle(conf),...shuffle(twin),...shuffle(grp),...shuffle(kind),...shuffle(pool)]).filter(q=>q!==p&&!(three&&q.lex===p.lex));
}
function prepSlip(root,p,o){
  if(!o)return;confAdd('p:'+prepId(p),prepId(o));
  if(o.lex===p.lex)slip(root,'prepcase',`${p.lex} + ${p.c}. = ${p.short}, not “${o.short}”`);
  else slip(root,'prepconf',`${o.lex} (${o.short}) for ${p.lex} (${p.short})`);
}
// ---- Paradigm Builder: what kind of slip was it? ----
function paraKinds(cells,wr,P){
  const out=[],seen=new Set();
  for(const [i,f] of wr){if(f==null)continue;const x=cells[i];let tag=null,why='';
    const D=x.pre?'-':'',ys=cells.filter((y,j)=>j!==i&&y.ans===f);
    const at=`<b>${x.lbl}</b>: you put ${D}${f}, the answer is ${D}${x.ans}.`;
    if(x.pi!=null){
      if(ys.length){tag='person';why=`${at} ${D}${f} is the ${ys[0].lbl.split(' — ')[0]} ending.`}
      else if(P.tid){tag='p-tense';why=`${at} ${D}${f} is not an ending of this tense.`}
      else why=`${at} ${D}${f} does not belong in this table.`;
    }else if(x.c!=null){
      const y=ys.find(y=>y.num===x.num&&y.g===x.g)||ys.find(y=>y.c===x.c&&y.g===x.g)||ys.find(y=>y.c===x.c&&y.num===x.num)||ys[0];
      const yl=y?y.lbl.toLowerCase():'';
      if(P.d==='mixed'&&/^(ας|ᾳ)$/.test(f)&&/^(ης|ῃ)$/.test(x.ans))why=`${at} δοξα-type nouns have η in the genitive and dative singular.`;
      else if(P.d==='alpha'&&/^(ης|ῃ|ην|η)$/.test(f)){tag='p-alpha';why=`${at} After ε, ι or ρ the α stays all through the singular.`}
      else if(!y){if(x.g==='n'&&/^(ος|οι|ους)$/.test(f)){tag='p-neut';why=`${at} That is a masculine ending. Neuters have -ον / -α in the nominative and accusative.`}else why=`${at} ${D}${f} does not belong in this table.`}
      else if(y.num===x.num&&y.g===x.g){const pair=[x.c,y.c].sort().join();
        if(pair==='1,2'){tag='p-gendat';why=`${at} ${D}${f} is the ${yl}. Genitive = “of”, dative = “to, for”.`}
        else if(pair==='0,3'){tag='p-nomacc';why=`${at} ${D}${f} is the ${yl}. Nominative = the subject, accusative = the object.`}
        else why=`${at} ${D}${f} is the ${yl}.`}
      else if(y.c===x.c&&y.g===x.g){tag='p-num';why=`${at} ${D}${f} is the ${NUMN[y.num]}. Check the column.`}
      else if(y.c===x.c&&y.num===x.num){tag='p-gender';why=`${at} ${D}${f} is the ${GEN[y.g]}. Check the column.`}
      else why=`${at} ${D}${f} is the ${yl}.`;
    }else continue;
    const sk=tag||('#'+i);if(seen.has(sk))continue;seen.add(sk);
    out.push({tag,why,ex:`${x.art?x.art+' ':''}${x.pre}${f} → ${x.pre}${x.ans}`});
  }
  return out;
}
// ---- Learn mode: a missed question comes back 3 questions later (at most twice) ----
const pattKey=q=>!q||!q.key?null:q.key.startsWith('Prepositions')?'Prepositions':q.key.startsWith('Vocab')?null:q.key.replace(/\s*\(.*\)$/,'');
const canBack=q=>SES&&SES.mode==='learn'&&!SES.sprint&&!(SES.opt&&(SES.opt.list||SES.opt.hw))&&!q.noAuto&&SES.game!=='gender'&&(q._backN||0)<2;
function backDue(){if(!SES||!SES.back||!SES.back.length)return null;const j=SES.back.findIndex(b=>b.at<=SES.i);if(j<0)return null;const q=SES.back.splice(j,1)[0].q;q._again=1;return q}
// ---- ▶ Practise now: the day's first round starts with up to 3 questions from the last few days' slips ----
function warmGens(){
  const t0=new Date();t0.setHours(0,0,0,0);const T=t0.getTime(),from=T-3*DAY,out=[];
  for(const e of HIST.filter(e=>e.g&&e.t<T&&e.t>=from).reverse()){const m=TAG2M[e.g];const g=m&&m.games.map(genOf).find(Boolean);if(g&&!out.includes(g))out.push(g);if(out.length>=3)break}
  if(out.length<3)for(const e of HIST.filter(e=>e.k&&!e.ok&&e.t<T&&e.t>=from).reverse()){
    let g=null;if(e.k.startsWith('Vocab · ')){const w=VBYG[e.k.slice(8)];if(w&&chUpTo(w.ch||2))g=()=>genVocab(w)}else{const m=KEYGEN.find(([p])=>e.k.startsWith(p));g=m&&m[1]()}
    if(g&&!out.includes(g))out.push(g);if(out.length>=3)break}
  return out.slice(0,3);
}
// ---- score card: when to switch modes ----
function modeTip(pct){
  if(!SES||SES.sprint||(SES.opt&&(SES.opt.hw||SES.opt.list))||['retry','rain','flash','sound'].includes(SES.game))return '';
  if(SES.mode==='learn'&&SES.poss>=8&&pct>=85)return `<button class="btn wide modetip" id="tryTest">🏆 You’re ready — try this as a test</button>`;
  if(SES.mode==='test'&&SES.poss>=5&&pct<60)return `<button class="btn wide modetip" id="tryLearn">📖 Practise this in Learn mode first (10 questions with explanations)</button>`;
  return '';
}
'''
rep7("/* ================= GAME: PARADIGM BUILDER ================= */",HELPERS+"\n/* ================= GAME: PARADIGM BUILDER ================= */")

# --- CSS
rep7("/* paradigm v2 */","""/* adaptive help */
.againtag{margin:0 0 6px;font-size:.85rem;color:var(--terra);font-weight:600}
.warmtag{margin:0 0 6px;font-size:.85rem;color:var(--blue);font-weight:600}
.hintoffer{display:block;width:100%;margin:0 0 10px;padding:10px 12px;border-radius:12px;border:2px dashed var(--gold);background:var(--soft);color:var(--ink);font:inherit;font-weight:600;text-align:left;cursor:pointer}
.modetip{margin:0 0 10px}
/* paradigm v2 */""")

# --- mistakes: new patterns
rep7("const MBY=Object.fromEntries(MISTAKES.map(m=>[m.id,m]));","""MISTAKES.find(m=>m.id==='prepcase').tags.push('prepcase');
MISTAKES.push(
 {id:'pgendat',ch:2,t:'Mixing up genitive and dative endings',bad:'τῳ λογου · της ἀρχῃ',good:'τῳ λογῳ (dative) · της ἀρχης (genitive)',fix:'Genitive = “of”: -ου, -ων, -ης / -ας. Dative = “to, for”: -ῳ, -οις, -ῃ / -ᾳ, -αις. The dative has the little ι (under the vowel, or in -οις / -αις).',notes:['cases','decl2'],games:['paradigm','sorter'],tags:['p-gendat'],stat:'Nouns ·'},
 {id:'pnomacc',ch:2,t:'Mixing up nominative and accusative endings',bad:'τον λογος · ὁ λογον',good:'τον λογον (accusative) · ὁ λογος (nominative)',fix:'Nominative = the subject: -ος, -οι, -η, -αι. Accusative = the object: -ον, -ους, -ην, -ας. The article changes too: ὁ / τον, ἡ / την.',notes:['cases','decl2'],games:['paradigm','sorter'],tags:['p-nomacc'],stat:'Nouns ·'},
 {id:'pnum',ch:2,t:'Swapping singular and plural endings',bad:'του λογων · τοις λογῳ',good:'του λογου · τοις λογοις',fix:'Check the column first: singular or plural. Then the case.',notes:['decl2'],games:['paradigm','sorter'],tags:['p-num'],stat:'Nouns ·'},
 {id:'pgender',ch:2,t:'Taking the ending from the wrong gender',bad:'της for the masculine genitive',good:'του (masculine) · της (feminine)',fix:'Check the column: masculine, feminine or neuter. Masculine and neuter share most endings; the feminine has its own η / α endings.',notes:['article'],games:['paradigm','partner'],tags:['p-gender'],stat:'Nouns ·'},
 {id:'pneut',ch:3,t:'Giving a neuter noun masculine endings',bad:'το ἐργος · τα ἐργοι',good:'το ἐργον · τα ἐργα',fix:'Neuters: nominative and accusative are the same — -ον in the singular, -α in the plural. Genitive and dative are like λογος.',notes:['decl2'],games:['paradigm','sorter'],tags:['p-neut'],stat:'Nouns ·'},
 {id:'palpha',ch:3,t:'ἡμερα-type nouns: η where it should be α',bad:'της ἡμερης · τῃ καρδιῃ',good:'της ἡμερας · τῃ καρδιᾳ',fix:'After ε, ι or ρ the 1st declension keeps α all through the singular: ἡμερα, ἡμερας, ἡμερᾳ, ἡμεραν.',notes:['decl1'],games:['paradigm','sorter'],tags:['p-alpha'],stat:'Nouns ·'},
 {id:'prepconf',ch:4,t:'Mixing up two prepositions',bad:'εἰς τον οἰκον → “out of the house”',good:'“into the house” — εἰς = into, ἐκ = out of',fix:'Learn them in pairs: εἰς / ἐκ, ἐν / εἰς, ὑπερ / ὑπο, προ / μετα + acc. The picture chart helps.',notes:['preps'],games:['preps'],tags:['prepconf'],stat:'Prepositions ·'},
 {id:'prepform',ch:4,t:'Using the wrong case after a preposition',bad:'ἐν τον οἰκον',good:'ἐν τῳ οἰκῳ — ἐν always takes the dative',fix:'Learn each preposition with its case: ἐν + dat., εἰς + acc., ἐκ / ἀπο + gen.',notes:['preps'],games:['preps'],tags:['prepform'],stat:'Prepositions ·'},
 {id:'ptense',ch:6,t:'Using the endings of another tense',bad:'ἐλυσομεν',good:'ἐλυσαμεν — aorist -αμεν',fix:'Imperfect: -ον -ες -ε -ομεν -ετε -ον. Aorist: -α -ας -ε -αμεν -ατε -αν. The future has the present endings after σ.',notes:['tenses'],games:['paradigm','tmachine'],tags:['p-tense'],stat:'Verbs ·'}
);
const MBY=Object.fromEntries(MISTAKES.map(m=>[m.id,m]));""")
rep7("dials:'genDialsMix',","dials:'genDialsMix',preps:'genPrep',")

# --- prepositions: rewrite the three choice questions
a=s.index('function qPicToPrep(){');b=s.index('function qWhichCase(){')
s=s[:a]+r'''function qPicToPrep(){
  const pool=prepPool().filter(p=>p.pic),p=pick(pool),same=prepsOn().filter(q=>q.pic===p.pic);
  const ds=[];for(const q of prepRivals(p,prepsOn().filter(q=>q.pic)))if(q.pic&&q.pic!==p.pic&&!ds.some(d=>d.pic===q.pic)&&ds.length<3)ds.push(q);
  const opts=shuffle([p,...ds]);
  return {forms:['pp:'+p.pic],words:[p.lex],key:prepKey(p),render(root,api){
    api.setHint(prepChartHtml);
    root.innerHTML=`<p class="prompt">Which preposition matches the picture?</p>
      <div class="scenebig">${sceneSvg(p.pic,'big')}</div><p class="sub center">${['before','after','until'].includes(p.pic)?'● = when something happens · ■ = the event':'● = the person or thing · ■ = the place'}</p>
      <div class="choices g2">${opts.map((o,i)=>`<button class="choice popt" data-i="${i}">${prepLabel(o)}</button>`).join('')}</div><div class="fb"></div>`;
    root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
      const o=opts[+b.dataset.i],ok=o.pic===p.pic;
      root.querySelectorAll('.choice').forEach(x=>{x.disabled=true;if(!ok&&opts[+x.dataset.i].pic===p.pic)x.classList.add('missed')});
      b.classList.add(ok?'ok':'bad');
      const ex=prepExplain(p,same.length>1?`<p class="sub">Also: ${same.filter(q=>q!==p).map(prepLabel).join(', ')}</p>`:'');
      showFb(root,ok,ex+(ok?'':`<p class="sub">You chose ${prepLabel(o)} = ${esc(o.gl)}</p>`),ex);
      if(ok)confRight('p:'+prepId(p),opts.map(prepId));else prepSlip(root,p,o);
      api.finish(ok?1:0,1,ok?null:`picture “${p.short}” = ${p.lex} + ${p.c}. (you chose ${o.lex} + ${o.c}.)`);
    });
  }};
}
function qPhraseToPic(){
  const pool=prepPool().filter(p=>p.pic&&!p.kinds.includes('idea')),p=pick(pool),n=prepNoun(p),num=prepNum(p,n),ph=prepPhrase(p,n,num);
  const ds=[],by={};for(const q of prepRivals(p,prepsOn().filter(q=>q.pic)))if(q.pic&&q.pic!==p.pic&&!ds.includes(q.pic)&&ds.length<3){ds.push(q.pic);by[q.pic]=q}
  const pics=shuffle([p.pic,...ds]);
  return {forms:['pf:'+ph.gk],words:[p.lex],key:prepKey(p),render(root,api){
    api.setHint(prepChartHtml);
    root.innerHTML=`<p class="prompt">Which picture shows this phrase?</p><div class="gk big phr">${ph.gk}</div>
      <div class="pictiles">${pics.map((x,i)=>`<button class="choice ptile" data-i="${i}">${sceneSvg(x,'tile')}</button>`).join('')}</div><div class="fb"></div>`;
    root.querySelectorAll('.ptile').forEach(b=>b.onclick=()=>{
      const ok=pics[+b.dataset.i]===p.pic;
      root.querySelectorAll('.ptile').forEach(x=>{x.disabled=true;if(!ok&&pics[+x.dataset.i]===p.pic)x.classList.add('missed')});
      b.classList.add(ok?'ok':'bad');
      const ex=prepExplain(p,`<p><span class="gk">${ph.html}</span> = “${esc(ph.en)}”</p>`);
      showFb(root,ok,ex,ex);
      if(ok)confRight('p:'+prepId(p),Object.values(by).map(prepId));else prepSlip(root,p,by[pics[+b.dataset.i]]);
      api.finish(ok?1:0,1,ok?null:`${ph.gk} = ${ph.en}`);
    });
  }};
}
function qPhraseToMeaning(){
  const p=pick(prepPool()),n=prepNoun(p),num=prepNum(p,n),ph=prepPhrase(p,n,num);
  const ds=[];for(const q of prepRivals(p,prepsOn())){const e=`${q.short} ${np(n,num)}`;if(e!==ph.en&&!ds.some(d=>d.e===e)&&ds.length<3)ds.push({e,q})}
  const opts=shuffle([{e:ph.en,q:p},...ds]);
  return {forms:['pm:'+ph.gk],words:[p.lex],key:prepKey(p),render(root,api){
    api.setHint(prepChartHtml);
    root.innerHTML=`<p class="prompt">What does this phrase mean? Look at the <b>case</b>!</p><div class="gk big phr">${ph.gk}</div>
      <div class="choices">${opts.map((o,i)=>`<button class="choice" data-i="${i}">${esc(o.e)}</button>`).join('')}</div><div class="fb"></div>`;
    root.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
      const o=opts[+b.dataset.i],ok=o.e===ph.en;
      root.querySelectorAll('.choice').forEach(x=>{x.disabled=true;if(!ok&&opts[+x.dataset.i].e===ph.en)x.classList.add('missed')});
      b.classList.add(ok?'ok':'bad');
      const ex=prepExplain(p,`<p><span class="gk">${ph.html}</span> — ${CASE_FULL[p.c]} → “${esc(ph.en)}”</p>`);
      showFb(root,ok,ex,ex);
      if(ok)confRight('p:'+prepId(p),opts.map(x=>prepId(x.q)));else prepSlip(root,p,o.q);
      api.finish(ok?1:0,1,ok?null:`${ph.gk} = ${ph.en}`);
    });
  }};
}
'''+s[b:]
# qPhraseToMeaning used to sit before qPicToPrep? remove the old copy if it is still outside the replaced range
if s.count('function qPhraseToMeaning(){')>1:
    a=s.index('function qPhraseToMeaning(){');b=s.index('\n}\n',a)+3
    s=s[:a]+s[b:]
rep7("const ex=prepExplain(p);showFb(root,ok,ex,ex);","const ex=prepExplain(p);showFb(root,ok,ex,ex);if(!ok)slip(root,'prepform',`${p.lex} + ${p.c}. = ${p.gl}`);")
rep7("api.finish(ok?1:0,1,ok?null:`${p.lex} ${right} = ","if(!ok)slip(root,'prepform',`${p.lex} + ${p.c}. (${p.short})`);api.finish(ok?1:0,1,ok?null:`${p.lex} ${right} = ")

# --- vocab: own confusions and one look-alike among the wrong choices
rep7("const ranked=uniq([...fromPool.filter(x=>x.cat===w.cat),...fromPool,...fromAll.filter(x=>x.cat===w.cat),...fromAll]);",
 "const cfw=confOf('v:'+w.g).map(g=>VBYG[g]).filter(x=>x&&okD(x)).slice(0,2),look=lookAlike(w,fromPool).slice(0,1);\n  const ranked=uniq([...cfw,...look,...fromPool.filter(x=>x.cat===w.cat),...fromPool,...fromAll.filter(x=>x.cat===w.cat),...fromAll]);")
rep7("const o=opts[+b.dataset.i],ok=o===w;","const o=opts[+b.dataset.i],ok=o===w;if(ok)confRight('v:'+w.g,opts.map(x=>x.g));else confAdd('v:'+w.g,o.g);")

# --- paradigm: cell details + named slips
rep7("key:nkey(c,num,n.g),lbl:`${CASEN[c]} ${NUMN[num]}`}","key:nkey(c,num,n.g),lbl:`${CASEN[c]} ${NUMN[num]}`,c,num,g:n.g}")
rep7("lbl:`${PNAME[i]} — ${verbEn(v,i,P.tid)}`}","lbl:`${PNAME[i]} — ${verbEn(v,i,P.tid)}`,pi:i}")
rep7("lbl:`${CASEN[c]} ${NUMN[num]} ${GEN[g]}`})})));","lbl:`${CASEN[c]} ${NUMN[num]} ${GEN[g]}`,c,num,g})})));")
rep7("lbl:`${CASEN[c]} ${NUMN[num]} ${GEN[g]}`}))));","lbl:`${CASEN[c]} ${NUMN[num]} ${GEN[g]}`,c,num,g}))));")
rep7("lbl:`${PNAME[i]} — ${EIMI.en[i]}`}","lbl:`${PNAME[i]} — ${EIMI.en[i]}`,pi:i}")
rep7("lbl:`${PNAME[i]} — ${PERS[i]}`}","lbl:`${PNAME[i]} — ${PERS[i]}`,pi:i}")
rep7("        api.finish(N-wrong.length,N,wrong.length?missList:null);",
"""        const pk=paraKinds(cells,wrong.map(i=>[i,fill[i]]),P);pk.forEach(k=>{if(k.tag)slip(null,k.tag,k.ex)});
        if(SES.mode==='learn'&&pk.length)fb.insertAdjacentHTML('beforeend',pk.slice(0,3).map(k=>`<div class="coachline">🧭 ${k.why}</div>`).join(''));
        api.finish(N-wrong.length,N,wrong.length?missList:null);""")

# --- play(): pattern misses, come-back questions, hint offer, labels
rep7("function play(q){\n  clearTimers();removeDock();","function play(q){\n  clearTimers();removeDock();const again=q._again;q._again=0;")
rep7("      if(poss>0&&p<poss){SES.missQ=SES.missQ||[];SES.missQ.push({q,long:SES.lastLong||'',miss:[].concat(miss||[]).join('; ')})}",
"""      if(poss>0&&p<poss){SES.missQ=SES.missQ||[];SES.missQ.push({q,long:SES.lastLong||'',miss:[].concat(miss||[]).join('; ')})}
      if(poss>0){const pk=pattKey(q);if(pk){SES.keyMiss=SES.keyMiss||{};SES.keyMiss[pk]=p<poss?(SES.keyMiss[pk]||0)+1:Math.max(0,(SES.keyMiss[pk]||0)-1)}}
      if(poss>0&&p<poss&&canBack(q)){(SES.back=SES.back||[]).push({q,at:SES.i+3});q._backN=(q._backN||0)+1}""")
rep7("  if($('#hint')){if(hintFn)$('#hint').onclick=()=>{SES.qHint=true;openHint(hintFn(),SES.game)};else $('#hint').remove()}\n  window.scrollTo(0,0);\n}",
"""  if($('#hint')){if(hintFn)$('#hint').onclick=()=>{SES.qHint=true;openHint(hintFn(),SES.game)};else $('#hint').remove()}
  {const qr=$('#q'),pk=pattKey(q);
    if(SES.mode==='learn'&&hintFn&&pk&&(SES.keyMiss||{})[pk]>=2&&$('#hint')){qr.insertAdjacentHTML('afterbegin','<button class="hintoffer" id="hoffer">💡 This kind tripped you up twice. Look at the help first?</button>');
      $('#hoffer').onclick=()=>{$('#hoffer').remove();$('#hint').click()}}
    if(again){qr.insertAdjacentHTML('afterbegin','<p class="againtag">🔁 Again — you missed this a moment ago</p>');const ch=qr.querySelector('.choices');if(ch)[...ch.children].sort(()=>Math.random()-.5).forEach(c=>ch.append(c))}
    else if(q._warm)qr.insertAdjacentHTML('afterbegin','<p class="warmtag">☀️ Warm-up · from your recent slips</p>')}
  window.scrollTo(0,0);
}""")
rep7("play(SES.opt.list?SES.opt.list[SES.i-1]:fresh(GAMES[SES.game].gen));","play(SES.opt.list?SES.opt.list[SES.i-1]:backDue()||fresh(GAMES[SES.game].gen));")

# --- warm-up in Practise now
rep7("function genPractise(){\n  const P=SES.plan||(SES.plan=practisePlan());",
"""function genPractise(){
  if(SES.warm===undefined){SES.warm=SES.mode==='learn'&&SES.game==='practise'&&ST.warmDay!==dayKey()&&!(SES.opt&&SES.opt.hw)?warmGens():[];if(SES.warm.length){ST.warmDay=dayKey();save('gk-settings',ST)}}
  if(SES.i<=SES.warm.length){const q=SES.warm[SES.i-1]();q._warm=1;return q}
  const P=SES.plan||(SES.plan=practisePlan());""")

# --- score card: mode tip
rep7("  ${(SES.missQ||[]).length?`<button class=\"btn primary wide\" id=\"retry\">","  ${modeTip(pct)}\n  ${(SES.missQ||[]).length?`<button class=\"btn primary wide\" id=\"retry\">")
rep7("  if($('#retry'))$('#retry').onclick=()=>retryMistakes(mq);",
"""  if($('#retry'))$('#retry').onclick=()=>retryMistakes(mq);
  if($('#tryTest'))$('#tryTest').onclick=()=>g==='practise'?start('mixed',{}):start(g,Object.assign({},o,{forceTest:1,forceLearn:0}));
  if($('#tryLearn'))$('#tryLearn').onclick=()=>g==='mixed'?start('practise',{}):start(g,Object.assign({},o,{forceLearn:1,forceTest:0}));""")
open(OUT,'w',encoding='utf-8').write(s)
print('adaptive step ok')
s=open(OUT,encoding='utf-8').read()
rep7("const SLIP_BY_SHORT=","Object.assign(SLIP_SHORT,{pgendat:'genitive / dative endings',pnomacc:'nominative / accusative endings',pnum:'singular / plural endings',pgender:'ending from the wrong gender',pneut:'masculine endings on a neuter',palpha:'η for α in ἡμερα nouns',prepconf:'two prepositions mixed up',prepform:'wrong case after a preposition',ptense:'endings of another tense'});\nconst SLIP_BY_SHORT=")
open(OUT,'w',encoding='utf-8').write(s)
print('slip names ok')
