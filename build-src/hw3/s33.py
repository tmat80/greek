# 33. Paradigm chart: opens at the table for the question on screen (Learn mode), and has the Chapter 8 tables
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s33 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

# remember the question on screen
R("""function play(q){
  clearTimers();removeDock();""","""function play(q){
  SES.curQ=q;clearTimers();removeDock();""")

# ---- Chapter 8 tables in the chart, and a key (data-k) on each table heading ----
R("""const CH_NOUNS=[['λογος',2,'masc'],['ἐργον',3,'neut'],['ἀρχη',3,'fem, η'],['ἡμερα',3,'fem, α'],['δοξα',3,'fem, mixed']];""",
  """const CH_NOUNS=[['λογος',2,'masc'],['ἐργον',3,'neut'],['ἀρχη',3,'fem, η'],['ἡμερα',3,'fem, α'],['δοξα',3,'fem, mixed'],['προφητης',8,'masc, like ἀρχη'],['ὁδος',8,'fem, like λογος']];""")
R("""  let h=`<h4>${L.length>1?'Nouns side by side':'λογος — 2nd declension masculine'}</h4><div class="scrollx"><table class="pt chartt"><tr><th></th>${L.map(([l,,s])=>`<th>${l}<small>${s}</small></th>`).join('')}</tr>`;
  for(const num of ['sg','pl'])for(const c of CO)h+=`<tr${c===0&&num==='pl'?' class="sep"':''}><th>${CASES[c]}${num==='pl'?' pl':''}</th>${L.map(([l])=>`<td class="gk">${nhtml(NBY[l],c,num)}</td>`).join('')}</tr>`;""",
  """  let h=`<h4 data-k="nouns">${L.length>1?'Nouns side by side':'λογος — 2nd declension masculine'}</h4><div class="scrollx"><table class="pt chartt"><tr><th></th>${L.map(([l,,s])=>`<th data-col="${l}">${l}<small>${s}</small></th>`).join('')}</tr>`;
  for(const num of ['sg','pl'])for(const c of CO)h+=`<tr${c===0&&num==='pl'?' class="sep"':''}><th>${CASES[c]}${num==='pl'?' pl':''}</th>${L.map(([l])=>`<td class="gk" data-col="${l}">${nhtml(NBY[l],c,num)}</td>`).join('')}</tr>`;""")
R("""  if(hasCh(3))h+=`<h4>Names</h4><table class="pt"><tr><th></th><th>Ἰησους</th></tr>${CO.map(c=>`<tr><th>${CASES[c]}</th><td class="gk">${nhtml(NBY['Ἰησους'],c,'sg')}</td></tr>`).join('')}</table>`;""",
  """  const NM=['Ἰησους',...(hasCh(8)?['Ἰουδας','Ἠλιας']:[])];
  if(hasCh(3))h+=`<h4 data-k="names">Names</h4><table class="pt"><tr><th></th>${NM.map(l=>`<th data-col="${l}">${l}</th>`).join('')}</tr>${CO.map(c=>`<tr><th>${CASES[c]}</th>${NM.map(l=>`<td class="gk" data-col="${l}">${nhtml(NBY[l],c,'sg')}</td>`).join('')}</tr>`).join('')}</table>`;
  if(hasCh(8))h+=`<p class="sub">προφητης and Ἰουδας are masculine; ὁδος (like ἐρημος, Αἰγυπτος) is feminine. The article follows the gender: τον προφητην, της ὁδου.</p>`;""")
R("""  return `<h4>The article ὁ ἡ το</h4>${articleTable([])}${hasCh(3)?`<h4>αὐτος αὐτη αὐτο — he, she, it</h4>${pronTable([])}`:''}`;""",
  """  return `<h4 data-k="art">The article ὁ ἡ το</h4>${articleTable([])}${hasCh(3)?`<h4 data-k="pron">αὐτος αὐτη αὐτο — he, she, it</h4>${pronTable([])}`:''}`;""")
R("""  return `<h4>${adjTitle(ABY['ἀγαθος'])} — like most adjectives</h4>${adjTable(ABY['ἀγαθος'])}
    <h4>${adjTitle(ABY['ἁγιος'])} — α after ε, ι, ρ</h4>${adjTable(ABY['ἁγιος'])}
    <h4>${adjTitle(ABY['πολυς'])} — much, many</h4>${adjTable(ABY['πολυς'])}
    <h4>${adjTitle(ABY['μεγας'])} — large, great</h4>${adjTable(ABY['μεγας'])}""",
  """  return `<h4 data-k="adj_ἀγαθος">${adjTitle(ABY['ἀγαθος'])} — like most adjectives</h4>${adjTable(ABY['ἀγαθος'])}
    <h4 data-k="adj_ἁγιος">${adjTitle(ABY['ἁγιος'])} — α after ε, ι, ρ</h4>${adjTable(ABY['ἁγιος'])}
    <h4 data-k="adj_πολυς">${adjTitle(ABY['πολυς'])} — much, many</h4>${adjTable(ABY['πολυς'])}
    <h4 data-k="adj_μεγας">${adjTitle(ABY['μεγας'])} — large, great</h4>${adjTable(ABY['μεγας'])}""")
R("""  let h=`<h4>λυω — I untie</h4>${chartVerbTable(VBY['λυω'])}<h4>φιλεω — I love (contract verb)</h4>${chartVerbTable(VBY['φιλεω'])}`;""",
  """  let h=`<h4 data-k="w">λυω — I untie</h4>${chartVerbTable(VBY['λυω'])}<h4 data-k="ew">φιλεω — I love (contract verb)</h4>${chartVerbTable(VBY['φιλεω'])}`;
  if(hasCh(8))h+=`<h4 data-k="dep">ῥυομαι — I rescue (deponent verb)</h4>${chartVerbTable(VBY['ῥυομαι'])}<p class="sub">Deponent verbs: own endings, same meaning. Contract deponents (ἀρνεομαι) merge the ε: ἀρνουμαι, ἠρνουμην.</p>`;""")
R("""  if(hasCh(7))h+=`<h4>Other moods — λυω</h4>${moodTable(VBY['λυω'])}<h4>Other moods — φιλεω</h4>${moodTable(VBY['φιλεω'])}<p class="sub">Negative with these moods: <span class="gk">μη</span> (not οὐ).</p>`;
  if(hasCh(5))h+=`<h4>εἰμι — I am</h4>${eimiTable(-1)}`;""",
  """  if(hasCh(7))h+=`<h4 data-k="om">Other moods — λυω</h4>${moodTable(VBY['λυω'])}<h4 data-k="om_ew">Other moods — φιλεω</h4>${moodTable(VBY['φιλεω'])}${hasCh(8)?`<h4 data-k="om_dep">Other moods — ῥυομαι (deponent)</h4>${moodTable(VBY['ῥυομαι'])}`:''}<p class="sub">Negative with these moods: <span class="gk">μη</span> (not οὐ).</p>`;
  if(hasCh(5))h+=`<h4 data-k="eimi">εἰμι — I am</h4>${eimiTable(-1)}`;
  if(hasCh(8))h+=`<h4 data-k="eimi8">εἰμι — future and imperfect</h4><div class="scrollx"><table class="pt chartt vt"><tr><th></th><th>Future</th><th>Imperfect</th></tr>${[0,1,2,3,4,5].map(i=>`<tr${i===3?' class="sep"':''}><th>${PNAME[i]}</th><td class="gk">${EIMI8.fut.forms[i]}</td><td class="gk">${EIMI8.impf.forms[i]}${EIMI8.impf.alt[i].length?' <span class="sub">('+EIMI8.impf.alt[i].join(', ')+')</span>':''}</td></tr>`).join('')}</table></div>`;""")

# ---- which table fits the question on screen (Learn mode only: in a test the chart opens as before) ----
R("""const CHART_TABS=[""","""const PARA_K={art:['art','art'],pron:['art','pron'],w:['verbs','w'],fut:['verbs','w'],impf_w:['verbs','w'],aor:['verbs','w'],ew:['verbs','ew'],impf_ew:['verbs','ew'],
  eimi:['verbs','eimi'],om_w:['verbs','om'],om_ew:['verbs','om_ew'],dep:['verbs','dep'],dep_fut:['verbs','dep'],dep_impf:['verbs','dep'],dep_aor:['verbs','dep'],om_dep:['verbs','om_dep'],
  eimi_fut:['verbs','eimi8'],eimi_impf:['verbs','eimi8'],adj_eta:['adj','adj_ἀγαθος'],adj_alpha:['adj','adj_ἁγιος'],adj_polus:['adj','adj_πολυς'],adj_megas:['adj','adj_μεγας']};
const DECL_COL={o_m:'λογος',o_n:'ἐργον',eta:'ἀρχη',alpha:'ἡμερα',mixed:'δοξα',ma_eta:'προφητης',o_f:'ὁδος',ma_alpha:'Ἰουδας',ma_ou:'Ἠλιας',iesous:'Ἰησους'};
function chartFocus(){
  if(!SES||SES.mode!=='learn'||!SES.curQ)return null;
  const q=SES.curQ,w=String((q.words||[])[0]||''),key=q.key||'',g=SES.game;
  if(w.startsWith('p:')){const P=PARAS.find(p=>p.id===w.slice(2));if(!P)return null;
    if(PARA_K[P.id])return {tab:PARA_K[P.id][0],k:PARA_K[P.id][1]};if(P.d)return {tab:'nouns',k:'nouns',col:DECL_COL[P.d]};return null}
  if(g==='article'||g==='partner'||key.startsWith('Sentences')||key.startsWith('Reading'))return {tab:'art',k:'art'};
  if(w.startsWith('αὐτος:'))return {tab:'art',k:'pron'};
  if(key.startsWith('Adjectives')&&hasCh(5)){const a=(q.words||[]).map(x=>ABY[x]).find(Boolean);if(a)return {tab:'adj',k:'adj_'+(a.lex==='πολυς'||a.lex==='μεγας'?a.lex:a.fd==='alpha'?'ἁγιος':'ἀγαθος')}}
  if(w==='εἰμι'){const f=String((q.forms||[])[0]||'').replace('eimi:','');return {tab:'verbs',k:EIMI8.fut.forms.includes(f)||EIMI8.impf.forms.includes(f)?'eimi8':'eimi'}}
  const v=VBY[w];
  if(v){if(key.startsWith('Moods')||['moodspot','whileafter','negq'].includes(g))return {tab:'verbs',k:isDep(v)?'om_dep':v.type==='ew'?'om_ew':'om'};
    return {tab:'verbs',k:isDep(v)?'dep':v.type==='ew'||v.type==='em'&&!hasCh(8)?'ew':'w'}}
  const n=NBY[w];if(n){const col=DECL_COL[n.d];return {tab:'nouns',k:['Ἰησους','Ἰουδας','Ἠλιας'].includes(col)?'names':'nouns',col}}
  const a=ABY[w];if(a&&hasCh(5))return {tab:'adj',k:'adj_'+(a.lex==='πολυς'||a.lex==='μεγας'?a.lex:a.fd==='alpha'?'ἁγιος':'ἀγαθος')};
  return null;
}
const CHART_TABS=[""")
R("""function openChart(tab){
  document.querySelectorAll('.modal').forEach(m=>m.remove());
  const T=CHART_TABS.filter(x=>!x.ch||hasCh(x.ch));
  const cur=T.find(x=>x.id===tab)||T[0];""","""function openChart(tab,focus){
  document.querySelectorAll('.modal').forEach(m=>m.remove());
  const T=CHART_TABS.filter(x=>!x.ch||hasCh(x.ch));
  if(focus&&!tab)tab=focus.tab;
  const cur=T.find(x=>x.id===tab)||T[0];""")
R("""  sh.querySelector('.cprint').onclick=()=>{document.body.classList.add('printing');window.print();setTimeout(()=>document.body.classList.remove('printing'),500)};
}""","""  sh.querySelector('.cprint').onclick=()=>{document.body.classList.add('printing');window.print();setTimeout(()=>document.body.classList.remove('printing'),500)};
  // Learn mode: jump to the table for the question on screen and mark it
  const el=focus&&sh.querySelector(`.cpanel.on [data-k="${focus.k}"]`);
  if(el){el.classList.add('cfocus');el.insertAdjacentHTML('beforeend',' <span class="chip cfchip">📍 this question</span>');
    if(focus.col)sh.querySelectorAll(`.cpanel.on [data-col="${focus.col}"]`).forEach(x=>x.classList.add('ccol'));
    requestAnimationFrame(()=>{const tabs=sh.querySelector('.ctabs');sh.scrollTop+=el.getBoundingClientRect().top-sh.getBoundingClientRect().top-(tabs?tabs.offsetHeight:0)-16;
      if(focus.col){const c=sh.querySelector(`.cpanel.on th[data-col="${focus.col}"]`),sx=c&&c.closest('.scrollx');if(sx)sx.scrollLeft=Math.max(0,c.offsetLeft-sx.clientWidth/2+c.offsetWidth/2)}})}
}""")
R("""    <button data-m="chart">📋 Paradigm chart</button>""","""    <button data-m="chart">📋 Paradigm chart${learn&&chartFocus()?'<small style="margin-left:auto;padding-left:8px;font-weight:400;opacity:.75;white-space:nowrap">📍 at this question</small>':''}</button>""")
R("""else if(m==='chart')openChart();""","""else if(m==='chart')openChart(null,chartFocus());""")
# styles
R("""/* paradigm chart */""","""/* paradigm chart */
.cfocus{background:color-mix(in srgb,var(--gold) 16%,transparent);border-left:4px solid var(--gold);padding:4px 8px;border-radius:6px}
.cfchip{font-size:.72rem;vertical-align:middle}
.chartt td.ccol,.chartt th.ccol,.pt td.ccol,.pt th.ccol{background:color-mix(in srgb,var(--gold) 20%,transparent)}""")

open(OUT,'w',encoding='utf-8').write(s)
print('chart focus ok')
