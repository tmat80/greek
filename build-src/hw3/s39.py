# 39. Clearer names (nine games), newest chapter first (Paradigm Builder tables, revision notes),
#     the verb named in every answer, and a fixed first column in tables that scroll sideways.
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s39 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

# ---------- names ----------
NAMES=[("sorter:{title:'Ending Sorter'","sorter:{title:'Noun Endings'"),("sorter:{t:'Ending Sorter'","sorter:{t:'Noun Endings'"),
  ('verbs:{title:"Who\'s Doing It?"','verbs:{title:"Verb Endings"'),('verbs:{t:"Who\'s Doing It?"','verbs:{t:"Verb Endings"'),
  ("partner:{title:'Find the Partner'","partner:{title:'Article Match'"),("partner:{t:'Find the Partner'","partner:{t:'Article Match'"),
  ("article:{title:'Which Article?'","article:{title:'Gender Traps'"),("article:{t:'Which Article?'","article:{t:'Gender Traps'"),
  ("subjobj:{title:'Subject or Object?'","subjobj:{title:'Neuter Subjects'"),("subjobj:{t:'Subject or Object?'","subjobj:{t:'Neuter Subjects'"),
  ("chain:{title:'Genitive Chain Builder'","chain:{title:'Genitive Chains'"),("chain:{t:'Genitive Chain Builder'","chain:{t:'Genitive Chains'"),
  ("why:{title:'Why Is It That?'","why:{title:'Why This Form?'"),("why:{t:'Why Is It That?'","why:{t:'Why This Form?'"),
  ("tmean:{title:'What Does It Mean?'","tmean:{title:'Tense Meanings'"),("tmean:{t:'What Does It Mean?'","tmean:{t:'Tense Meanings'"),
  ("relative:{title:'Who, Which, What?'","relative:{title:'Relative Pronoun'"),("relative:{t:'Who, Which, What?'","relative:{t:'Relative Pronoun'")]
for a,b in NAMES: R(a,b)
# the settings comments at the top of the file, so they match
for a,b in [("🙋 Who's Doing It?","🙋 Verb Endings"),("🗂️ Ending Sorter","🗂️ Noun Endings"),("🤝 Find the Partner","🤝 Article Match"),("(Find the Partner counts","(Article Match counts"),
  ("🔗 Genitive Chain Builder","🔗 Genitive Chains"),("⚖️ Subject or Object? (neuters)","⚖️ Neuter Subjects"),("🔍 Why Is It That?","🔍 Why This Form?"),("💬 What Does It Mean? (Ch 6)","💬 Tense Meanings (Ch 6)")]:
    R(a,b)
# in-game text that names a game
R("""newest=top>=10?['relative','Who, which, what?']""","""newest=top>=10?['relative','The relative pronoun']""")

# ---------- newest chapter first: Paradigm Builder tables, grouped by chapter ----------
R("""    choices:()=>ST.mode==='test'?null:[...paraPool().map(p=>({label:p.label,sub:p.sub,opt:{pid:p.id},gk:true})),{label:'🎲 Surprise me',sub:'A different table each time',opt:{pid:'rand'}}]},""",
  """    choices:()=>ST.mode==='test'?null:[{label:'🎲 Surprise me',sub:'A different table each time',opt:{pid:'rand'}},
      ...paraPool().map((p,i)=>({label:p.label,sub:p.sub,opt:{pid:p.id},gk:true,grp:p.ch,i})).sort((a,b)=>b.grp-a.grp||a.i-b.i)]},""")
R("""      ${ch?`<p class="prompt">${game==='paradigm'?'Which table?':'How do you want to play?'}</p><div class="tilesb">${ch.map((c,i)=>`<button class="tileb opt" data-i="${i}"><span class="tt"><b>${c.label}</b><small class="${c.gk?'gk':''}">${c.sub}</small></span><span class="chevr">▶</span></button>`).join('')}</div>`""",
  """      ${ch?`<p class="prompt">${game==='paradigm'?'Which table?':'How do you want to play?'}</p>${optTiles(ch)}`""")
R("""function chooser(game){return launch(game)}""","""function chooser(game){return launch(game)}
// option tiles; options with a chapter (grp) are grouped under chapter headings, newest first: the newest open, earlier ones folded
function optTiles(ch){
  const tile=(c,i)=>`<button class="tileb opt" data-i="${i}"><span class="tt"><b>${c.label}</b><small class="${c.gk?'gk':''}">${c.sub}</small></span><span class="chevr">▶</span></button>`;
  const idx=ch.map((c,i)=>[c,i]),loose=idx.filter(([c])=>c.grp==null),grps=uniq(idx.filter(([c])=>c.grp!=null).map(([c])=>c.grp));
  if(!grps.length)return `<div class="tilesb">${idx.map(([c,i])=>tile(c,i)).join('')}</div>`;
  return `<div class="tilesb">${loose.map(([c,i])=>tile(c,i)).join('')}</div>`+grps.map((g,k)=>{const L=idx.filter(([c])=>c.grp===g);
    return `<details class="chgrp"${k===0?' open':''}><summary>Chapter ${g} <small>· ${L.length} table${L.length===1?'':'s'}</small></summary><div class="tilesb">${L.map(([c,i])=>tile(c,i)).join('')}</div></details>`}).join('');
}""")
# revision notes: newest chapter first
R("""    const L=notesOn(),chs=uniq(L.map(n=>n.ch));""","""    const L=notesOn(),chs=uniq(L.map(n=>n.ch)).sort((a,b)=>b-a);""")

# ---------- every answer names the verb (Learn mode) ----------
R("""  fb.innerHTML=`<div class="fb-title">${ok?'✓ Correct!':'✗ Not quite'}</div>`+(SES.mode==='learn'?longHtml:(ok?'':shortHtml));""",
  """  // say which verb it is, if the explanation doesn't already (Time Machine, slanted questions, sentences…)
  const vq=SES&&SES.curQ&&(SES.curQ.words||[]).map(w=>VBY[w]).find(Boolean);
  if(vq&&SES.mode==='learn'&&!String(longHtml).includes(vq.lex))longHtml+=`<p class="sub">Verb: <span class="gk">${vq.lex}</span> — ${esc(GL[vq.lex]||'I '+vq.en[0])}</p>`;
  fb.innerHTML=`<div class="fb-title">${ok?'✓ Correct!':'✗ Not quite'}</div>`+(SES.mode==='learn'?longHtml:(ok?'':shortHtml));""")

# ---------- styles: chapter groups, and the first column stays in view when a table scrolls sideways ----------
R("""/* try the games */""","""/* chapter groups in option lists */
.chgrp{margin-top:10px;border-radius:12px}.chgrp>summary{cursor:pointer;font-weight:700;padding:8px 4px;list-style:none;color:var(--ink)}
.chgrp>summary::-webkit-details-marker{display:none}.chgrp>summary::before{content:'▸ ';color:var(--muted)}.chgrp[open]>summary::before{content:'▾ '}
.chgrp>summary small{font-weight:400;color:var(--muted)}
/* sideways-scrolling tables keep their first column (the case or person) in view */
.scrollx table tr>:first-child{position:sticky;left:0;z-index:1;background:var(--card);box-shadow:2px 0 3px -2px rgba(0,0,0,.18)}
/* try the games */""")

open(OUT,'w',encoding='utf-8').write(s)
print('names, chapters, verbs ok')
