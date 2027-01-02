# 37. Try the games: sample questions in a separate copy of the app (nothing is saved or counted), “New” labels on newly unlocked games
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s37 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

# ---- the copy in the frame: ?demo=try&g=…&chs=… starts the game in Learn mode. save() already does nothing when DEMO is set.
R("""  const q=new URLSearchParams(location.search);document.body.classList.add('demo');""",
  """  const q=new URLSearchParams(location.search);document.body.classList.add('demo');
  if(DEMO==='try'){const g=q.get('g'),c=q.get('chs');ST.name=ST.name&&ST.name.trim()?ST.name:'Student';ST.mode='learn';
    if(c)ST.chs=c==='all'?'all':c.split(',').map(Number).filter(Boolean);
    if(!GAMES[g]){app.innerHTML='<p class="sub">Sample not available.</p>';return}
    const top=Math.max(...selChs()),o={forceLearn:1};
    if(g==='flash')o.kind='all';if(g==='rain'){const K=rainKinds(top);o.kind=K[rand(K.length)]}
    return start(g,o)}""")

# ---- the student side
R("""const vidTiles=()=>""","""/* ---- Try the games: a real sample in a frame. The frame's copy of the app saves nothing, so sample answers
   never reach progress, weak spots, the coach or homework. ---- */
const TRY_SKIP=['mixed','practise','retry'];
const tryGames=()=>Object.keys(GAMES).filter(id=>!TRY_SKIP.includes(id)&&gameOn(id));
// “New”: a game unlocked since the student last looked (games from Chapter 8 on count as new the first time)
function knownInit(){if(!Array.isArray(ST.knownG)){ST.knownG=Object.keys(GAMES).filter(id=>gameOn(id)&&!(GAMES[id].ch>=8));save('gk-settings',ST)}}
const isNewG=id=>Array.isArray(ST.knownG)&&!!GAMES[id]&&gameOn(id)&&!TRY_SKIP.includes(id)&&!ST.knownG.includes(id);
function markSeenG(id){if(isNewG(id)){ST.knownG.push(id);save('gk-settings',ST)}}
const newBadge=id=>isNewG(id)?'<span class="newb">New</span>':'';
const tryTile=()=>`<button class="tileb" data-try="1"><span class="ic">🎲</span><span class="tt"><b>Try the games</b><small>See a sample of each game · nothing is counted</small></span><span class="chevr">›</span></button>`;
function tryList(){
  document.querySelectorAll('.modal').forEach(m=>m.remove());
  const L=tryGames(),core=L.filter(shownOn),more=L.filter(id=>!shownOn(id));
  const row=id=>{const g=GAMES[id];return `<button class="tileb" data-tryg="${id}"><span class="ic">${g.icon}</span><span class="tt"><b>${g.title}${newBadge(id)}</b><small>${SHORT[id]||g.desc}</small></span><span class="chevr">›</span></button>`};
  const o=openHint(`<h3>🎲 Try the games</h3><p class="sub">Tap a game to try a few sample questions. Nothing is counted or saved.</p><div class="tilesb">${core.map(row).join('')}</div>${more.length?`<div class="ngrp">More games</div><div class="tilesb">${more.map(row).join('')}</div>`:''}`);
  o.querySelectorAll('[data-tryg]').forEach(b=>b.onclick=()=>tryGame(b.dataset.tryg));
}
function tryGame(id){
  const G=GAMES[id];if(!G)return;
  document.querySelectorAll('.modal').forEach(m=>m.remove());markSeenG(id);
  const chs=ST.chs==='all'?'all':ST.chs.join(','),url=`${appBase()}?demo=try&g=${id}&chs=${chs}`;
  const o=openHint(`<h3>${G.icon} ${G.title}</h3><p class="sub">${SHORT[id]||G.desc}</p>
    <div class="tryframe"><iframe src="${url}" title="Sample questions"></iframe></div>
    <p class="sub center" style="margin:6px 0 8px">Sample questions in Learn mode · nothing is counted or saved</p>
    <div class="row2"><button class="btn" data-a="tagain">↻ Another sample</button><button class="btn primary" data-a="tplay">▶ Play this game</button></div>
    ${HELP[id]?`<details class="tryhow"><summary>How to play</summary><div class="help">${HELP[id].b}${helpExtra(id)}</div></details>`:''}
    <button class="link nall" data-a="tall" style="margin-top:8px">← All the games</button>`);
  const f=o.querySelector('iframe');
  // if this view can't run the sample (some previews block inner pages), say so instead of showing an empty box
  const check=()=>setTimeout(()=>{let ok=false;try{const d=f.contentDocument;ok=!!(d&&d.querySelector('#app')&&d.querySelector('#app').children.length)}catch(e){}
    if(!ok&&f.isConnected&&!f.dataset.fb){f.dataset.fb=1;f.parentNode.insertAdjacentHTML('beforeend','<p class="sub center" style="padding:20px">The sample can’t open in this view. It works in the app itself (tmat80.github.io/greek). You can still tap <b>▶ Play this game</b>.</p>');f.style.display='none'}},2500);
  f.addEventListener('load',check);check();
  o.querySelector('[data-a="tagain"]').onclick=()=>{f.src=url+'&r='+Date.now()};
  o.querySelector('[data-a="tplay"]').onclick=()=>{o.remove();launch(id)};
  o.querySelector('[data-a="tall"]').onclick=tryList;
}
document.addEventListener('click',e=>{const b=e.target.closest('[data-try]');if(!b)return;e.stopPropagation();tryList()},true);
const vidTiles=()=>tryTile()+""")

# the games page: a “Try the games” tile at the end, and “New” labels
R("""    body=head('Games')+GROUPS_B.map(""","""    knownInit();body=head('Games')+GROUPS_B.map(""")
R("""  }else if(ST.tab==='study'){
    const L=notesOn(),chs=uniq(L.map(n=>n.ch));""","""    if(!DEMO)body+=`<div class="tilesb" style="margin-top:10px">${tryTile()}</div>`;
  }else if(ST.tab==='study'){
    const L=notesOn(),chs=uniq(L.map(n=>n.ch));""")
R("""  return `<button class="tileb" data-item="${x}"><span class="ic">${g.icon}</span><span class="tt"><b>${g.title}</b>""",
  """  const nw=hub?HUBS[x.slice(4)].subs.some(isNewG):isNewG(x);
  return `<button class="tileb" data-item="${x}"><span class="ic">${g.icon}</span><span class="tt"><b>${g.title}${nw?'<span class="newb">New</span>':''}</b>""")
R("""return `<button class="tileb" data-g="${id}"><span class="ic">${g.icon}</span><span class="tt"><b>${g.title}</b>""",
  """return `<button class="tileb" data-g="${id}"><span class="ic">${g.icon}</span><span class="tt"><b>${g.title}${newBadge(id)}</b>""")
# playing a game for real marks it as seen
R("""function start(game,opt){
  document.body.classList.remove('tview');""","""function start(game,opt){
  document.body.classList.remove('tview');if(!DEMO&&opt!==undefined)markSeenG(game);""")
R("""/* paradigm chart */""","""/* try the games */
.tryframe iframe{display:block;width:100%;height:min(60vh,520px);border:1.5px solid rgba(0,0,0,.12);border-radius:12px;background:var(--bg)}
.tryhow{margin-top:10px}.tryhow summary{cursor:pointer;font-weight:600;padding:6px 0}
.newb{display:inline-block;margin-left:6px;padding:1px 7px;border-radius:9px;background:var(--terra);color:#fff;font-size:.62rem;font-weight:700;vertical-align:middle;letter-spacing:.02em}
/* paradigm chart */""")

open(OUT,'w',encoding='utf-8').write(s)
print('try games ok')
