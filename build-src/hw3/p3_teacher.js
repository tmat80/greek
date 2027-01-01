
/* ================= TEACHER SCREEN (computer) =================
   Homework · Results · Class and batches · Settings, with Backup and Lock on the left strip. */
const TI={
  hw:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/></svg>',
  res:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
  cls:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.4-5.5 6.5-5.5s5.7 2 6.5 5.5"/><circle cx="17.5" cy="9" r="2.5"/><path d="M17 14.5c2.3.2 4 1.8 4.5 4.5"/></svg>',
  set:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>',
  bk:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M4 19h16"/></svg>',
  lock:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
  clock:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
  pen:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/></svg>',
  phone:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18h2"/></svg>',
  globe:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>',
  note:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h10l4 4v14H5z"/><path d="M9 11h6M9 15h4"/></svg>'
};
const TU={sec:null,mode:'view',hwSel:null,b:null,confirmDel:false,copied:false,bk:false,rsel:null,rview:'table',paste:false,check:null,msg:'',undo:null,
  cf:'all',cq:'',csort:'name',side:null,stu:null,switchOpen:false,renaming:false,editList:false,danger:null,student:null};
const tIcon=(k,col,tip,txt)=>`<span class="t3mk ${col}" title="${esc(tip)}">${k==='txt'?`<b>${esc(txt)}</b>`:TI[k]}</span>`;
const tBand=v=>{const S=tSet();return v===null||v===undefined?'none':v>=S.green?'good':v>=S.red?'mid':'low'};
const tAvg=a=>{const v=a.filter(x=>x!==null&&x!==undefined);return v.length?Math.round(v.reduce((p,c)=>p+c,0)/v.length):null};
const tToday=()=>{const d=new Date();return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
const tIn7=()=>{const d=new Date(Date.now()+7*864e5);return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`};
const tBkDays=()=>{const T=tData();return T.backupAt?Math.floor((Date.now()-T.backupAt)/864e5):null};

function teacherView(){
  hideTabbar();
  if(!teacherOK()){document.body.classList.remove('tview');ST.tab='practise';save('gk-settings',ST);return home()}
  if(innerWidth<900&&!ST.tWide){
    document.body.classList.remove('tview');
    app.innerHTML=`<div class="topbar"><button class="link back" id="back" aria-label="Back">←</button><div class="ttl">🧑‍🏫 Teacher screen</div><div></div></div>
      <div class="panel" style="padding:16px"><b>The teacher screen is made for a computer.</b><p class="sub">Open the app on your laptop or desktop and turn it on there with the same password.</p>
      <button class="btn wide" id="anyway">Show it here anyway</button></div>`;
    $('#back').onclick=()=>{ST.tab='practise';save('gk-settings',ST);home()};$('#anyway').onclick=()=>{ST.tWide=1;teacherView()};return;
  }
  document.body.classList.add('tview');
  TU.sec=TU.sec||ST.tsec||'hw';
  tRender();
}
function tRender(){
  const T=tData(),B=tBatch(),sec=TU.sec,bd=tBkDays();
  const rail=[['hw','Homework'],['res','Results'],['cls','Class and batches']].map(([k,l])=>`<button class="${k===sec?'on':''}" data-a="tsec" data-s="${k}" aria-label="${l}" data-tip="${l}">${TI[k]}</button>`).join('');
  app.innerHTML=`<div class="t3" id="t3">
    <header class="t3h"><span class="t3logo">ΑΩ</span><b>Teacher screen</b><span class="t3sub">· ${esc(B.name)}</span>
      ${(bd===null||bd>7)&&!TU.bkLater&&tHasData(T)?`<span class="t3bkwarn">💾 ${bd===null?'No backup yet':`No backup for ${bd} days`}<button class="btn primary" data-a="tbkdl">⬇ Download backup</button><button class="link" data-a="tbklater">Later</button></span>`:''}
      <button class="t3btn" data-a="thelp" style="margin-left:auto" aria-expanded="${TU.help?'true':'false'}">? Help</button>
      <button class="t3btn" data-a="tback">← Back to the student app</button></header>
    <div class="t3b">
      <nav class="t3rail" aria-label="Teacher sections">${rail}
        <button class="${sec==='set'?'on':''}" data-a="tsec" data-s="set" aria-label="Settings" data-tip="Settings" style="margin-top:auto">${TI.set}</button>
        <button data-a="tbk" aria-label="Backup and restore" data-tip="Backup and restore">${TI.bk}${bd===null||bd>7?'<span class="t3dot"></span>':''}</button>
        <button data-a="tlock" aria-label="Lock the teacher screen" data-tip="Lock the teacher screen">${TI.lock}</button></nav>
      <div class="t3m" id="t3m"></div>
    </div>
    ${TU.bk?`<div class="t3pop t3bk" role="dialog" aria-label="Backup and restore"><div class="t3row"><b style="flex:1;font-size:1.05rem">Backup and restore</b><button class="t3x" data-a="tbk" aria-label="Close">✕</button></div>
      <p class="sub">Everything in the teacher screen (all batches, homework, results, notes, settings) lives only in this browser. Save a backup now and then, for example to Google Drive.</p>
      <p style="font-weight:600;color:${bd===null||bd>7?'var(--terra)':'var(--green)'}">${bd===null?'No backup yet.':bd===0?'Backup saved today ✓':`Last backup: ${bd} day${bd>1?'s':''} ago`}</p>
      <div class="t3row"><button class="btn primary" data-a="tbkdl" style="flex:1">⬇ Download backup</button><label class="btn" style="flex:1;text-align:center">⬆ Restore…<input type="file" data-c="tbkup" accept=".json,application/json" hidden></label></div></div>`:''}
    ${TU.help?tHelpHtml():''}
    ${TU.vid!=null?`<div class="t3ov t3vov"><div class="t3vbox"><div class="t3row" style="padding:8px 12px"><b style="flex:1">▶ Teacher screen guide</b><a class="t3btn" href="teacher-guide.html${TU.vid>1?'?s='+TU.vid:''}" target="_blank" rel="noopener">Open in a new tab ↗</a><button class="btn primary" data-a="tvidx">✕ Close</button></div>
      <iframe title="Teacher screen guide video" src="teacher-guide.html${TU.vid>1?'?s='+TU.vid:''}" allow="fullscreen"></iframe></div></div>`:''}
    ${TU.student?`<div class="t3ov" data-a="tstudentx"><div class="t3phone" onclick="event.stopPropagation()"><iframe title="What students see" src="${esc(TU.student)}"></iframe></div>
      <div class="t3ovside" onclick="event.stopPropagation()"><b>What students see</b><p>This is the real homework screen. You can press Start and play it; nothing is saved and no result is sent.</p><button class="btn primary" data-a="tstudentx">Close</button></div></div>`:''}
  </div>`;
  const root=$('#t3'),M=$('#t3m');
  root.addEventListener('click',tClick);root.addEventListener('change',tChange);root.addEventListener('input',tInput);
  if(sec==='hw')t3Homework(M);else if(sec==='res')t3Results(M);else if(sec==='cls')t3Class(M);else t3Settings(M);
}
function tClick(e){const el=e.target.closest('[data-a]');if(!el)return;const f=TA[el.dataset.a];if(f){e.preventDefault();f(el,e)}}
function tChange(e){const el=e.target.closest('[data-c]');if(!el)return;const f=TC[el.dataset.c];if(f)f(el,e)}
function tInput(e){const el=e.target.closest('[data-i]');if(!el)return;const f=TN[el.dataset.i];if(f)f(el,e)}
const TA={},TC={},TN={};
TA.tsec=el=>{TU.sec=el.dataset.s;ST.tsec=TU.sec;save('gk-settings',ST);TU.rsel=null;TU.side=null;TU.bk=false;TU.mode='view';tRender()};
TA.tback=()=>{document.body.classList.remove('tview');ST.tab='practise';save('gk-settings',ST);home()};
TA.tbk=()=>{TU.bk=!TU.bk;tRender()};
TA.tbkdl=()=>{const T=tData();T.backupAt=Date.now();tSave();tDownload(`Greek teacher backup ${tToday()}.json`,JSON.stringify(T,null,1),'application/json');tRender()};
TC.tbkup=el=>{const f=el.files[0];if(!f)return;const rd=new FileReader();rd.onload=()=>{try{const x=JSON.parse(rd.result);if(!x||!x.batches)throw 0;
  if(!confirm('Replace everything in the teacher screen on this computer with this backup file?'))return;localStorage.setItem('gk-teacher',JSON.stringify(x));TD=null;tData();tSave();TU.bk=false;TU.mode='view';tRender()}catch(err){alert('That doesn’t look like a backup file from this app.')}};rd.readAsText(f)};
TA.tlock=()=>{if(!confirm('Lock the teacher screen on this computer? You will need the password to open it again. Your homework and results stay saved here.'))return;
  teacherLock();document.body.classList.remove('tview');ST.tab='me';save('gk-settings',ST);home()};
TA.tstudentx=()=>{TU.student=null;tRender()};
function tDownload(name,data,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type}));a.download=name.replace(/[^\p{L}\p{N} ._-]/gu,'');document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},2000)}
const tDemoHw=h=>`${appBase()}?demo=hw&h=${hwLinkCode(h)}`;

/* ================= HOMEWORK ================= */
const hwMinsAll=h=>h.p.reduce((a,p)=>a+hwMins(p,h.ch),0);
function tMsgLines(h){const d=hwDue(h.d);
  return [['📝 Greek homework: '+h.t],d.txt?['📅 Due: '+d.txt,1]:null,...h.p.map((p,i)=>[`${i+1}. ${GAMES[p.g].title} · ${hwPartDetail(p,h.ch)}`]),
    ['⏱ About '+hwMinsAll(h)+' minutes'],['▶ Start here: '+hwLink(h)],['When you finish, tap 📤 Send result and post it here.']].filter(Boolean)}
const tMsgText=h=>tMsgLines(h).map(([t,b])=>b?`*${t}*`:t).join('\n');
function t3Homework(M){
  const B=tBatch();
  if(TU.mode==='new'&&TU.b)return t3Builder(M);
  const list=tHwList(B).reverse();
  if(!TU.hwSel||!B.hw.some(h=>h.id===TU.hwSel))TU.hwSel=list.length?list[0].id:null;
  const h=B.hw.find(x=>x.id===TU.hwSel),N=B.students.length;
  const items=list.map(x=>{const n=tHwCount(B,x.id),d=hwDue(x.d);return `<button class="t3item${x.id===TU.hwSel?' on':''}" data-a="hsel" data-id="${x.id}"><b>${esc(x.t)}</b><small>${d.txt?`Due ${esc(d.txt)} · `:''}${n}${N?` of ${N}`:''} in</small></button>`}).join('');
  let main='';
  if(!h)main=`<div class="t3empty"><h2>No homework yet</h2><p>Make your first one: pick the chapter you just taught, choose a game or two, and copy the message into the class WhatsApp group.</p><button class="btn primary" data-a="hnew">＋ New homework</button></div>`;
  else{
    const n=tHwCount(B,h.id),d=hwDue(h.d),late=B.results.filter(r=>r.kind==='hw'&&r.hw===h.id&&r.ok&&r.late&&r.att===1).length;
    main=`<div class="t3row" style="align-items:flex-start;flex-wrap:wrap">
        <div style="display:flex;flex-direction:column;gap:4px"><span class="t3lbl">${n?`OPEN · ${n}${N?` OF ${N}`:''} IN`:'NO RESULTS YET'}</span><h1 class="t3h1">${esc(h.t)}</h1>
          <span class="t3due">${d.txt?`📅 Due ${esc(d.txt)} · `:''}${h.ch>2?'Chapters 2–'+h.ch:'Chapter 2'} · about ${hwMinsAll(h)} min</span></div>
        <div class="t3row" style="margin-left:auto;flex-wrap:wrap">
          <button class="t3btn" data-a="hstudent">👁 What students see</button>
          <button class="t3btn${n?' dis':''}" data-a="hedit" title="${n?'Results have come in. Use Duplicate to make a changed copy.':'Change this homework'}">Edit</button>
          <button class="t3btn" data-a="hdup">Duplicate</button>
          <button class="t3btn red" data-a="hdel">Delete</button></div></div>
      ${n?'<p class="sub">Results have come in, so this homework can’t be edited. Use <b>Duplicate</b> to make a changed copy.</p>':''}
      ${TU.confirmDel?`<div class="t3danger"><span>Delete “${esc(h.t)}”? Students who have the link can still open it. Results already received stay in Results.</span><button class="btn t3red" data-a="hdelyes">Delete homework</button><button class="btn" data-a="hdelno">Keep it</button></div>`:''}
      <div class="t3cols"><div style="display:flex;flex-direction:column;gap:10px">
          <b>What students do</b>
          <div class="t3parts">${h.p.map((p,i)=>`<div class="t3card"><span class="t3big">${GAMES[p.g].icon}</span><div><span class="t3lbl">PART ${i+1}</span><b style="display:block">${esc(GAMES[p.g].title)}</b><span class="sub">${esc(hwPartDetail(p,h.ch))} · about ${hwMins(p,h.ch)} min</span><p class="sub" style="margin:4px 0 0">${esc(HWCAT[p.g][3])}</p></div></div>`).join('')}</div>
          <div class="t3card t3row"><b>${n}${N?` of ${N}`:''} student${n===1?' has':'s have'} sent a result</b><span class="sub">${late?late+' late':'none late'}</span><button class="link" data-a="tsec" data-s="res" style="margin-left:auto">See results →</button></div></div>
        <div style="display:flex;flex-direction:column;gap:10px"><b>Message for WhatsApp <span class="sub" style="font-weight:400">(as it will look)</span></b>
          <div class="t3wa">${tMsgLines(h).map(([t,b])=>`<div style="${b?'font-weight:700':''}">${esc(t)}</div>`).join('')}</div>
          <button class="btn primary" data-a="hcopy">${TU.copied?'✓ Copied — paste it into the WhatsApp group':'📋 Copy message'}</button><div id="hcopybox"></div></div></div>`;
  }
  M.innerHTML=`<div class="t3hw"><section class="t3list"><button class="btn primary" data-a="hnew">＋ New homework</button>${list.length?'<div class="t3lbl" style="margin:10px 4px 2px">THIS BATCH’S HOMEWORK</div>':''}${items}</section><main class="t3main">${main}</main></div>`;
}
TA.hsel=el=>{TU.hwSel=el.dataset.id;TU.confirmDel=false;TU.copied=false;tRender()};
TA.hnew=()=>{const B=tBatch(),last=tHwList(B).slice(-1)[0];TU.b={id:null,edit:false,ch:last?last.ch:Math.max(2,Math.min(7,ST.chs==='all'?7:Math.max(...ST.chs))),parts:[],draft:{},focus:'vocab',title:'',due:tIn7(),set:tSet().set};TU.mode='new';tRender()};
TA.hedit=()=>{const B=tBatch(),h=B.hw.find(x=>x.id===TU.hwSel);if(!h||tHwCount(B,h.id))return;
  TU.b={id:h.id,edit:true,ch:h.ch,parts:h.p.map(p=>Object.assign({},p,{v:(p.v||[]).slice()})),draft:{},focus:h.p[0].g,title:h.t,due:h.d||'',set:tSet().set};TU.mode='new';tRender()};
TA.hdup=()=>{const B=tBatch(),h=B.hw.find(x=>x.id===TU.hwSel);if(!h)return;
  TU.b={id:null,edit:false,ch:h.ch,parts:h.p.map(p=>Object.assign({},p,{v:(p.v||[]).slice()})),draft:{},focus:h.p[0].g,title:h.t+' (copy)',due:tIn7(),set:tSet().set};TU.mode='new';tRender()};
TA.hdel=()=>{TU.confirmDel=true;tRender()};TA.hdelno=()=>{TU.confirmDel=false;tRender()};
TA.hdelyes=()=>{const B=tBatch();B.hw=B.hw.filter(x=>x.id!==TU.hwSel);tSave();TU.hwSel=null;TU.confirmDel=false;tRender()};
TA.hstudent=()=>{const h=tBatch().hw.find(x=>x.id===TU.hwSel);if(h){TU.student=tDemoHw(h);tRender()}};
TA.hcopy=async()=>{const h=tBatch().hw.find(x=>x.id===TU.hwSel);if(!h)return;const t=tMsgText(h);
  try{await navigator.clipboard.writeText(t);TU.copied=true;tRender()}catch(e){$('#hcopybox').innerHTML=`<p class="sub">Copy this:</p><textarea readonly rows="8" style="width:100%">${esc(t)}</textarea>`}};

/* ---- New / Edit homework: games on the left, the chosen game in the middle, this homework on the right ---- */
const bShown=(b,g)=>HWCAT[g][2]<=b.ch&&(b.set==='all'||tSet().core.includes(g)||b.parts.some(p=>p.g===g));
function bCfg(b,g){const i=b.parts.findIndex(p=>p.g===g);if(i>=0)return {i,p:b.parts[i]};
  return {i:-1,p:b.draft[g]||{g,v:hwVers(g,b.ch).map(q=>q.o[0][0]),n:HWCAT[g][6]}}}
const bTitle=b=>b.title.trim()||(b.parts.length===1?`Ch ${b.ch} · ${GAMES[b.parts[0].g].title}`:`Ch ${b.ch} homework`);
const bDef=b=>({v:3,id:b.id||'PV00',t:bTitle(b),d:b.due||null,ch:b.ch,p:b.parts.map(p=>({g:p.g,v:p.v,n:p.n,sec:hwTimed(p,b.ch)?hwSecOf(p):undefined}))});
function t3Builder(M){
  const b=TU.b;
  M.innerHTML=`<div class="t3bld">
    <div class="t3btop"><h1 class="t3h1" style="font-size:1.35rem;margin-right:6px">${b.edit?'Edit homework':'New homework'}</h1>
      <label class="t3f">TITLE<input data-c="btitle" value="${esc(b.title)}" placeholder="${esc(bTitle(b))}" maxlength="60" style="width:280px"></label>
      <label class="t3f">DUE<input type="date" data-c="bdue" value="${esc(b.due)}"></label>
      <div class="t3f">UP TO CHAPTER<div class="t3row" id="bchs"></div></div>
      <div class="t3row" style="margin-left:auto"><button class="btn" data-a="bcancel">Cancel</button><button class="btn primary" data-a="bsave" id="bsave">Save homework</button></div></div>
    <div class="t3bbody">
      <section class="t3glist" id="blist" aria-label="Games"></section>
      <main class="t3bmid"><div class="t3prev" id="bprev"><iframe title="A question as students see it" tabindex="-1"></iframe><div class="t3prevcap">A real question, live</div></div><div class="t3binfo" id="binfo"></div></main>
      <aside class="t3bside" id="bside" aria-label="This homework"></aside>
    </div></div>`;
  bRender();
}
function bRender(){
  const b=TU.b,S=tSet();
  if(!HWCAT[b.focus]||HWCAT[b.focus][2]>b.ch)b.focus=b.parts[0]?b.parts[0].g:'vocab';
  $('#bchs').innerHTML=CHAPTERS.map(n=>`<button class="t3ch${n===b.ch?' on':''}" data-a="bch" data-n="${n}" aria-pressed="${n===b.ch}">${n}</button>`).join('');
  const has=g=>b.parts.some(p=>p.g===g),fit=Object.keys(HWCAT).filter(g=>HWCAT[g][2]<=b.ch),shown=fit.filter(g=>bShown(b,g));
  $('#blist').innerHTML=`<div class="t3row" style="gap:6px;padding:0 4px 6px">${[['core','Core set'],['all','All games']].map(([v,l])=>`<button class="t3pill${b.set===v?' on':''}" data-a="bset" data-v="${v}" style="flex:1">${l}</button>`).join('')}</div>
    <span class="sub" style="padding:0 8px 4px;display:block">${b.set==='all'?`${fit.length} games fit Chapters 2–${b.ch}`:`${shown.length} core games fit · ${fit.length-shown.length} more under All games`}</span>
    ${HW_GROUPS.map(([k,n])=>{const L=shown.filter(g=>HWCAT[g][1]===k);return L.length?`<div class="t3lbl" style="padding:6px 8px 2px">${n.toUpperCase()}</div>${L.map(g=>{const nv=HWCAT[g][5];
      return `<div class="t3grow${b.focus===g?' on':''}"><button class="t3gname" data-a="bfocus" data-g="${g}"><span>${GAMES[g].icon}</span><span class="t3gt">${esc(GAMES[g].title)}</span><span class="t3nv" title="${nv}">${nv==='nouns + verbs'?'N+V':nv==='nouns'?'N':'V'}</span>${HWCAT[g][2]===b.ch&&b.ch>2?'<span class="t3new">new</span>':''}</button>
        <button class="t3tog${has(g)?' on':''}" data-a="btog" data-g="${g}" aria-label="${has(g)?'Remove':'Add'} ${esc(GAMES[g].title)}" title="${has(g)?'Remove from':'Add to'} this homework">${has(g)?'✓':'+'}</button></div>`}).join('')}`:''}).join('')}`;
  const g=b.focus,C=HWCAT[g],cf=bCfg(b,g),p=cf.p,V=hwVers(g,b.ch),timed=hwTimed(p,b.ch),[lo,hi,step]=HW_STEP[C[7]];
  $('#binfo').innerHTML=`<span class="t3lbl">${cf.i>=0?`PART ${cf.i+1} OF THIS HOMEWORK`:b.parts.length>=S.parts?`THIS HOMEWORK IS FULL (${S.parts} PARTS)`:'NOT ADDED YET'}</span>
    <h2 class="t3h2">${GAMES[g].icon} ${esc(GAMES[g].title)}</h2>
    <p class="t3what">${esc(C[3])}</p>
    <p class="sub" style="margin:0">${g==='rain'?'Mark: drops sorted right out of all drops (a drop that lands counts as wrong). Their level shows beside the mark.':timed?'Mark: answers right out of all questions; running out of time counts as wrong.':'Mark: answers right out of all questions.'}</p>
    <p style="margin:0;color:var(--muted)"><b>Practises:</b> ${esc(C[4])} · <b>${C[5]}</b></p>
    <div class="t3box">${V.map((q,j)=>`<label class="t3set"><span>${q.q}</span><select data-c="bver" data-j="${j}">${q.o.map(o=>`<option value="${o[0]}" ${String((p.v||[])[j]??q.o[0][0])===o[0]?'selected':''}>${esc(o[1])}</option>`).join('')}</select></label>`).join('')}
      <div class="t3set"><span>How many</span><button class="t3step" data-a="bn" data-d="-1" aria-label="Fewer">−</button><b class="t3num">${p.n}</b><button class="t3step" data-a="bn" data-d="1" aria-label="More">+</button></div><p class="sub t3setnote">${C[7]} · about ${hwMins(p,b.ch)} min</p>
      ${timed?`<div class="t3set"><span>Seconds each</span><button class="t3step" data-a="bsec" data-d="-1" aria-label="Less time">−</button><b class="t3num">${hwSecOf(p)}</b><button class="t3step" data-a="bsec" data-d="1" aria-label="More time">+</button></div><p class="sub t3setnote">Running out of time counts as wrong.</p>`:''}</div>
    <div><button class="btn ${cf.i>=0?'t3redline':'primary'}" data-a="btog" data-g="${g}" ${cf.i<0&&b.parts.length>=S.parts?'disabled':''}>${cf.i>=0?'Remove from homework':'＋ Add to homework'}</button></div>`;
  const tot=b.parts.reduce((a,x)=>a+hwMins(x,b.ch),0);
  $('#bside').innerHTML=`<div class="t3row"><b style="flex:1;font-size:1.05rem">This homework</b><span class="sub">⏱ about ${tot} min</span></div>
    ${b.parts.length?'':`<div class="t3hintbox">Pick a game on the left, check it in the middle, then add it. One game makes a single test; up to ${S.parts} make parts.</div>`}
    ${b.parts.map((x,i)=>`<div class="t3prow${b.focus===x.g?' on':''}"><b class="t3pn">${i+1}</b><button class="t3pname" data-a="bfocus" data-g="${x.g}"><b>${GAMES[x.g].icon} ${esc(GAMES[x.g].title)}</b><small>${esc(hwPartDetail(x,b.ch))} · ${hwMins(x,b.ch)} min</small></button>
      <button class="t3icon" data-a="bup" data-i="${i}" ${i?'':'disabled'} aria-label="Move up" title="Move up">↑</button><button class="t3icon" data-a="brm" data-i="${i}" aria-label="Remove" title="Remove">✕</button></div>`).join('')}
    ${tot>S.long?`<div class="t3warn">About ${tot} minutes is long for homework. Short sets get done: try fewer questions or one part less.</div>`:''}
    <span class="sub">Always a test: no hints. Questions differ for each student and each attempt.</span>
    <button class="btn" data-a="bstudent" style="margin-top:auto" ${b.parts.length?'':'disabled'}>👁 What students see</button>`;
  $('#bsave').disabled=!b.parts.length;
  const f=$('#bprev iframe'),url=`${appBase()}?demo=g&ch=${b.ch}&p=${encodeURIComponent(JSON.stringify(Object.assign({},p,{sec:timed?hwSecOf(p):undefined})))}`;
  if(f.dataset.src!==url){f.dataset.src=url;f.src=url}
  const t=$('[data-c="btitle"]');if(t)t.placeholder=bTitle(Object.assign({},b,{title:''}));
}
function bPut(np){const b=TU.b,cf=bCfg(b,np.g);if(cf.i>=0)b.parts[cf.i]=np;else b.draft[np.g]=np;bRender()}
TA.bfocus=el=>{TU.b.focus=el.dataset.g;bRender()};
TA.btog=el=>{const b=TU.b,g=el.dataset.g,i=b.parts.findIndex(p=>p.g===g);
  if(i>=0)b.parts.splice(i,1);else{if(b.parts.length>=tSet().parts)return;b.parts.push(Object.assign({},bCfg(b,g).p,{g}));b.focus=g}bRender()};
TA.bset=el=>{TU.b.set=el.dataset.v;bRender()};
TA.bch=el=>{const b=TU.b,n=+el.dataset.n;b.ch=n;b.draft={};
  b.parts=b.parts.filter(p=>HWCAT[p.g][2]<=n).map(p=>p.g==='paradigm'?Object.assign({},p,{v:[hwVers('paradigm',n)[0].o[0][0]]}):p.g==='rain'?Object.assign({},p,{v:['0']}):p);bRender()};
TA.bn=el=>{const b=TU.b,cf=bCfg(b,b.focus),[lo,hi,st]=HW_STEP[HWCAT[b.focus][7]];bPut(Object.assign({},cf.p,{g:b.focus,n:Math.max(lo,Math.min(hi,cf.p.n+st*(+el.dataset.d)))}))};
TA.bsec=el=>{const b=TU.b,cf=bCfg(b,b.focus),s=hwSecOf(cf.p),d=+el.dataset.d,step=(d>0?s>=10:s>10)?5:1;bPut(Object.assign({},cf.p,{g:b.focus,sec:Math.max(2,Math.min(60,s+d*step))}))};
TC.bver=el=>{const b=TU.b,cf=bCfg(b,b.focus),v=(cf.p.v||[]).slice();v[+el.dataset.j]=el.value;bPut(Object.assign({},cf.p,{g:b.focus,v}))};
TA.bup=el=>{const b=TU.b,i=+el.dataset.i;if(!i)return;[b.parts[i-1],b.parts[i]]=[b.parts[i],b.parts[i-1]];bRender()};
TA.brm=el=>{TU.b.parts.splice(+el.dataset.i,1);bRender()};
TC.btitle=el=>{TU.b.title=el.value};TC.bdue=el=>{TU.b.due=el.value};
TA.bcancel=()=>{TU.mode='view';TU.b=null;tRender()};
TA.bstudent=()=>{const t=$('[data-c="btitle"]');if(t)TU.b.title=t.value;if(!TU.b.parts.length)return;
  const o=document.createElement('div');o.className='t3ov';o.innerHTML=`<div class="t3phone"><iframe title="What students see" src="${esc(tDemoHw(bDef(TU.b)))}"></iframe></div><div class="t3ovside"><b>What students see</b><p>This is the real homework screen. You can press Start and play it; nothing is saved and no result is sent.</p><button class="btn primary">Close</button></div>`;
  o.onclick=e=>{if(e.target===o||e.target.closest('.btn'))o.remove()};$('#t3').append(o)};
TA.bsave=()=>{const b=TU.b,B=tBatch();const t=$('[data-c="btitle"]');if(t)b.title=t.value;const dd=$('[data-c="bdue"]');if(dd)b.due=dd.value;
  if(!b.parts.length)return;
  const def=bDef(b);def.id=b.edit?b.id:hwId4(Date.now()+'|'+Math.random());
  const i=B.hw.findIndex(x=>x.id===def.id);def.created=i>=0?B.hw[i].created:Date.now();if(i>=0)B.hw[i]=def;else B.hw.push(def);
  tSave();TU.mode='view';TU.b=null;TU.hwSel=def.id;TU.copied=false;tRender()};

/* ================= RESULTS ================= */
function t3Results(M){
  const B=tBatch(),S=tSet(),U=tUsual(B),hws=tHwList(B),rows=tRows(B);
  for(const r of B.results)if(r.kind==='hw'&&r.hw&&!hws.some(h=>h.id===r.hw))hws.push({id:r.hw,t:r.title||r.hw,ch:7,p:[]});
  const un=tUnmatched(B),last=TU.lastImport;
  const cell=(n,h)=>tCell(B,n,h.id,U);
  const table=rows.map((n,ri)=>{const cs=hws.map(h=>cell(n,h));return {n,ri,cs,avg:tAvg(cs.map(c=>c.val))}});
  const sel=TU.rsel;
  let drawer='';
  if(!sel)drawer=`<div class="t3hintbox">Click a mark to see every attempt and correct it: change the mark, excuse a late submission, remove an entry, or add a mark by hand.<br><br>Click a name to keep a note about that student, for example whose phone they use.</div>`;
  else if(sel.type==='cell'){const h=hws.find(x=>x.id===sel.hw)||{t:sel.hw},c=tCell(B,sel.name,sel.hw,U);
    drawer=`<div class="t3row"><div style="flex:1"><span class="t3lbl">${esc(h.t).toUpperCase()}</span><h3 class="t3h2" style="margin:2px 0">${esc(sel.name)}</h3></div><button class="t3x" data-a="rclose" aria-label="Close">✕</button></div>
      ${!c.all.length&&!c.man?`<div class="t3card t3col"><b>No result received</b><span class="sub">Did the student do it on paper or show you in class? Add the mark yourself.</span>
        <label class="t3set"><span>Mark</span><input id="rmanv" inputmode="numeric" style="width:80px"> %</label><label class="t3set"><span>Note</span><input id="rmann" value="on paper"></label>
        <button class="btn primary" data-a="rmanadd">Add mark by hand</button></div>`:''}
      ${c.man&&!c.pick?`<div class="t3card t3col"><b>${c.man.pct}% · added by you</b><span class="sub">${esc(c.man.note||'')}</span><button class="btn" data-a="rmanundo">Remove this mark</button></div>`:''}
      ${c.all.map(r=>`<div class="t3card t3col${r.ok?'':' bad'}"><b>Attempt ${r.att} · ${r.pct}% · ${lateStr(r.late)}</b><span class="sub">${(r.parts||[]).map(p=>`${esc(p.label)}: ${p.pts}/${p.poss}`).join(' · ')}</span>
        ${r.slips&&r.slips.length?`<span class="sub" style="color:var(--terra)">Slips: ${r.slips.map(([id,k])=>esc(slipName(id))+' ×'+k).join(' · ')}</span>`:''}
        <small class="sub">${esc(r.when)} · ${r.app?'app':'browser'} · phone ${esc(r.dev||'?')} · ${r.ok?'✓ genuine':'✗ changed after the app made it'}</small>
        ${r.to||tViaAlias(B,r)?`<div class="t3via"><span>Sent as “${esc(r.name)}”. You matched it to this student.</span><button class="btn" data-a="runmatch" data-k="${esc(rKey(r))}">Wrong student? Send it back to “need a name”</button></div>`:''}</div>`).join('')}
      ${c.removed?`<div class="t3card t3col"><b>You removed this entry.</b><button class="btn" data-a="rrestore">Bring it back</button></div>`:''}
      ${c.pick&&!c.removed?`<div class="t3card t3col"><b>Correct the mark</b><span class="sub">Counts now: <b>${c.val}%</b>${c.ov?` (was ${c.pick.pct}%)`:''}</span>
          <label class="t3set"><span>New mark</span><input id="rovv" inputmode="numeric" style="width:80px"> %</label><label class="t3set"><span>Reason</span><input id="rovr" placeholder="shown on hover in the table"></label>
          <div class="t3row"><button class="btn primary" data-a="rovsave" style="flex:1">Save mark</button>${c.ov?'<button class="btn" data-a="rovundo" style="flex:1">Undo correction</button>':''}</div></div>
        ${c.late?`<label class="t3card t3row"><input type="checkbox" data-c="rexc" ${B.exc[c.k]?'checked':''} style="width:20px;height:20px"> Excuse the late submission</label>`:''}
        <button class="btn t3redline" data-a="rremove">Remove this entry</button>
        <span class="sub">The original result is always kept: corrections show beside it, and Undo brings it back.</span>`:''}`}
  else if(sel.type==='name'){const n=sel.name,fl=[];hws.forEach(h=>tCell(B,n,h.id,U).marks.forEach(m=>{if(m[0]==='phone'||m[0]==='globe')fl.push(m[2].split(' · ')[0])}));
    drawer=`<div class="t3row"><div style="flex:1"><span class="t3lbl">NOTE</span><h3 class="t3h2" style="margin:2px 0">${esc(n)}</h3></div><button class="t3x" data-a="rclose" aria-label="Close">✕</button></div>
      <span class="sub">${fl.length?'Flags: '+[...new Set(fl)].join(' · '):'No phone flags for this student.'}</span>
      <textarea id="rnote" rows="3" placeholder="e.g. uses Joel’s phone · iPhone, browser is fine">${esc(B.notes[n]||'')}</textarea>
      <label class="t3row"><input type="checkbox" data-c="rknown" ${B.known[n]?'checked':''} style="width:20px;height:20px"> Phone flags for this student are known (stop highlighting them)</label>
      <button class="btn primary" data-a="rnotesave">Save note</button>`}
  else if(sel.type==='old'){drawer=`<div class="t3row"><b style="flex:1">Older picture-only score card</b><button class="t3x" data-a="rclose">✕</button></div><p class="sub">Cards from before the short check code have a 16- or 20-character code. Type the name and the code from the picture.</p><div id="rold"></div>`}
  const resRows=B.results.slice().sort((a,b)=>(b.at||0)-(a.at||0));
  M.innerHTML=`<div class="t3res"><main class="t3main">
    <div class="t3row" style="flex-wrap:wrap"><h1 class="t3h1" style="margin-right:8px">Results</h1>
      <label class="btn primary">📂 Open WhatsApp export<input type="file" data-c="rfile" accept=".txt,text/plain" hidden></label>
      <button class="btn${TU.paste?' on':''}" data-a="rpaste">📋 Paste messages</button>
      ${last?`<span class="sub" style="margin-left:auto">Last added: ${last.found} found · ${last.added} new${last.dup?` · ${last.dup} already here`:''}${last.bad?` · <span style="color:var(--red)">${last.bad} changed</span>`:''}${last.coach?` · ${last.coach} coach report${last.coach>1?'s':''}`:''}</span>`:''}</div>
    ${TU.paste?`<div class="t3card t3col"><b>Paste messages</b><span class="sub">Paste one result, several, a whole chat, coach reports or test score cards. <b>Add to results</b> keeps them; <b>Just check</b> tells you if they’re genuine without saving.</span>
      <textarea id="rpt" rows="6" placeholder="📝 Greek homework · … or a whole WhatsApp chat"></textarea>
      <div class="t3row"><button class="btn primary" data-a="rpadd">Add to results</button><button class="btn" data-a="rpcheck">Just check (don’t save)</button><button class="link" data-a="rold" style="margin-left:auto">Older picture-only score card? Check its code</button></div>
      ${TU.check?`<div class="t3col">${TU.check.length?TU.check.map(r=>`<div class="t3card t3col${r.ok?'':' bad'}"><b>${r.ok?'✓ Genuine':'✗ Changed after the app made it'}: ${esc(r.name)}</b><span class="sub">${r.kind==='coach'?'Coach report · '+r.items.map(([id,k])=>esc(slipName(id))+' ×'+k).join(' · '):esc(r.title||'')}${r.pct!=null?` · ${r.pct}% (${r.pts}/${r.poss})`:''}${r.kind==='hw'?` · attempt ${r.att} · ${lateStr(r.late)}`:''}</span><small class="sub">${esc(r.when||'')}${r.dev?` · ${r.app?'app':'browser'} · phone ${esc(r.dev)}`:''}</small></div>`).join(''):'<p class="sub">No result found. Make sure the text includes the line with “Check:”.</p>'}</div>`:''}</div>`:''}
    ${TU.msg?`<div class="t3msg"><span>${TU.msg}</span>${TU.undo?'<button class="btn" data-a="rundo">Undo</button>':''}</div>`:''}
    ${un.length?`<div class="t3tray"><b>${un.length} result${un.length>1?'s':''} need${un.length>1?'':'s'} a name</b><span class="sub">These names don’t exactly match anyone on the class list, so they were not put in the table. Choose who sent each one.${S.remember?' Your choice is remembered for that name on that phone.':''}</span>
      ${un.map(r=>{const sg=tSuggest(B,r,U),owner=Object.keys(U).find(n=>U[n]===r.dev),k=esc(rKey(r));
        return `<div class="t3unrow"><span style="min-width:240px">“<b>${esc(r.name)}</b>” · ${esc(r.title||'')} · ${r.pct}%<br><small class="sub">${owner?'Sent from the phone '+esc(owner)+' usually uses':'Sent from a phone not seen before'}</small></span>
          ${sg.map((g,j)=>`<button class="t3pill${j===0&&g.sc>=100?' on':''}" data-a="rassign" data-k="${k}" data-n="${esc(g.n)}" title="${esc(g.why)}">${esc(g.n)}</button>`).join('')}
          <select data-c="rassignsel" data-k="${k}"><option value="">Someone else…</option>${B.students.map(n=>`<option>${esc(n)}</option>`).join('')}</select>
          <button class="link" data-a="rignore" data-k="${k}" style="margin-left:auto">Not from this class</button></div>`}).join('')}</div>`:''}
    <div class="t3row"><div class="t3row" style="gap:6px">${[['table','Homework table'],['all','All results']].map(([v,l])=>`<button class="t3pill${TU.rview===v?' on':''}" data-a="rview" data-v="${v}">${l}</button>`).join('')}</div>
      <span class="sub" style="margin-left:auto">${S.count==='best'?'Each cell is the best attempt':'Each cell is the first attempt'}, or your corrected mark. Hover over an icon for details.</span></div>
    ${!B.results.length&&!B.coach.length?`<div class="t3card t3col"><b>No results yet.</b><span class="sub">In WhatsApp, open the class group → ⋮ → More → Export chat → <b>Without media</b>, and open the .txt file here. On iPhone the export is a .zip: open it first and choose the .txt inside. Or copy messages and use <b>Paste messages</b>.</span></div>`
    :TU.rview==='table'?`<div class="t3tablew"><table class="t3t"><thead><tr><th style="width:220px">Student</th>${hws.map(h=>`<th>${esc(h.t)}</th>`).join('')}<th style="width:90px">Average</th></tr></thead><tbody>
      ${table.map(t=>`<tr><td><button class="t3cell${sel&&sel.type==='name'&&sel.name===t.n?' on':''}" data-a="rname" data-n="${t.ri}"><b>${esc(t.n)}</b>${B.notes[t.n]?tIcon('note','grey','Note: '+B.notes[t.n]):''}</button></td>
        ${t.cs.map((c,ci)=>`<td><button class="t3cell${sel&&sel.type==='cell'&&sel.name===t.n&&sel.hw===hws[ci].id?' on':''}" data-a="rcell" data-n="${t.ri}" data-h="${hws[ci].id}" title="${esc(c.marks.map(m=>m[2]).join(' · ')||(c.val===null?'No result yet. Click to add a mark by hand.':'First attempt, on time'))}">
          <b class="t3v ${c.val===null?'none':''}">${c.val===null?(c.bad.length?'✗':'—'):c.val+'%'}</b>${c.marks.map(m=>tIcon(m[0],m[1],m[2],m[3])).join('')}</button></td>`).join('')}
        <td><b>${t.avg===null?'':t.avg+'%'}</b></td></tr>`).join('')}</tbody></table></div>
      <div class="t3row" style="flex-wrap:wrap"><button class="btn primary" data-a="rcopy">📋 Copy for Excel / Sheets</button><button class="btn" data-a="rcsv">⬇ Download CSV</button><span class="sub" id="rcmsg"></span></div>
      <div class="t3legend">${tIcon('clock','terra','late')} late ${tIcon('pen','blue','corrected')} mark corrected or added by you <span class="t3mk blue"><b>×2</b></span> number of tries ${tIcon('phone','red','phone')} sent from another student’s phone ${tIcon('globe','red','browser')} browser, not the app <span class="t3mk red"><b>✗</b></span> text changed after the app made it · grey icons: excused or noted</div>`
    :`<div class="t3tablew"><table class="t3t"><thead><tr><th>Name sent</th><th>Counts for</th><th>What</th><th>Mark</th><th>When</th><th>Phone</th><th>Check</th></tr></thead><tbody>
      ${B.coach.map(r=>`<tr><td>${esc(r.name)}</td><td>${esc(tWho(B,r)||'—')}</td><td>🧭 Coach report: ${r.items.map(([id,k])=>esc(slipName(id))+' ×'+k).join(' · ')||'no repeated slips'}</td><td></td><td>${esc(r.when)}</td><td>${esc(r.dev||'')}</td><td>${r.ok?'✓':'<span style="color:var(--red)">✗ changed</span>'}</td></tr>`).join('')}
      ${resRows.map(r=>`<tr><td>${esc(r.name)}</td><td>${esc(tWho(B,r)||'—')}</td><td>${r.kind==='hw'?'📝 '+esc(r.title)+' · attempt '+r.att:(r.practice?'📖 ':'📊 ')+esc(r.title||'')}</td><td>${r.pct!=null?`<b>${r.pct}%</b> (${r.pts}/${r.poss})`:esc(r.score||'')}${r.late?' · '+lateStr(r.late):''}</td><td>${esc(r.when||'')}</td><td>${esc(r.dev||'')}${r.app===false?' · browser':''}</td><td>${r.ok?'✓':'<span style="color:var(--red)">✗ changed</span>'}</td></tr>`).join('')}</tbody></table></div>`}
    </main><aside class="t3drawer">${drawer}</aside></div>`;
  if(sel&&sel.type==='old'&&$('#rold'))checkCardUI($('#rold'));
  TU._rows=rows;TU._table=table;TU._hws=hws;
}
const rFind=k=>tBatch().results.find(r=>rKey(r)===k);
function rRun(text){const s=tImport(text);TU.lastImport=s;TU.check=null;TU.msg=`Added ${s.added} of ${s.found} found${s.dup?` · ${s.dup} were already here`:''}${s.bad?` · ${s.bad} changed after the app made them (marked ✗)`:''}.`;TU.undo=null;tRender()}
TC.rfile=el=>{const f=el.files[0];if(!f)return;if(/\.zip$/i.test(f.name)){alert('That is a .zip file. Open it first and choose the .txt file inside.');return}const rd=new FileReader();rd.onload=()=>rRun(rd.result);rd.readAsText(f)};
TA.rpaste=()=>{TU.paste=!TU.paste;TU.check=null;tRender();if(TU.paste&&$('#rpt'))$('#rpt').focus()};
TA.rpadd=()=>{const v=$('#rpt').value;if(!v.trim())return;TU.paste=false;rRun(v)};
TA.rpcheck=()=>{const v=$('#rpt').value;TU.check=parseResults(v);tRender();$('#rpt').value=v};
TA.rold=()=>{TU.rsel={type:'old'};tRender()};
TA.rview=el=>{TU.rview=el.dataset.v;tRender()};
TA.rclose=()=>{TU.rsel=null;tRender()};
TA.rcell=el=>{TU.rsel={type:'cell',name:TU._rows[+el.dataset.n],hw:el.dataset.h};tRender()};
TA.rname=el=>{TU.rsel={type:'name',name:TU._rows[+el.dataset.n]};tRender()};
const rK=()=>tCellKey(TU.rsel.name,TU.rsel.hw);
TA.rovsave=()=>{const v=parseInt($('#rovv').value,10);if(isNaN(v))return $('#rovv').focus();tBatch().ov[rK()]={pct:Math.max(0,Math.min(100,v)),reason:$('#rovr').value.trim()};tSave();tRender()};
TA.rovundo=()=>{delete tBatch().ov[rK()];tSave();tRender()};
TC.rexc=el=>{const B=tBatch();if(el.checked)B.exc[rK()]=1;else delete B.exc[rK()];tSave();tRender()};
TA.rremove=()=>{tBatch().removed[rK()]=1;tSave();tRender()};
TA.rrestore=()=>{delete tBatch().removed[rK()];tSave();tRender()};
TA.rmanadd=()=>{const v=parseInt($('#rmanv').value,10);if(isNaN(v))return $('#rmanv').focus();tBatch().man[rK()]={pct:Math.max(0,Math.min(100,v)),note:$('#rmann').value.trim()||'by hand'};tSave();tRender()};
TA.rmanundo=()=>{delete tBatch().man[rK()];tSave();tRender()};
TA.rnotesave=()=>{const B=tBatch(),n=TU.rsel.name,v=$('#rnote').value.trim();if(v)B.notes[n]=v;else delete B.notes[n];tSave();tRender()};
TC.rknown=el=>{const B=tBatch(),n=TU.rsel.name;if(el.checked)B.known[n]=1;else delete B.known[n];tSave();tRender()};
function rAssign(k,name){const B=tBatch(),r=rFind(k);if(!r||!name)return;const ak=normName(r.name)+'|'+(r.dev||'');
  const prevA=B.alias[ak],prevTo=r.to;
  if(tSet().remember&&r.dev)B.alias[ak]=name;else r.to=name;tSave();
  TU.msg=`✓ “${esc(r.name)}” added to ${esc(name)}.${tSet().remember&&r.dev?` Next time “${esc(r.name)}” from the same phone goes to ${esc(name)} by itself; from any other phone it will ask again.`:''}`;
  TU.undo=()=>{if(prevA===undefined)delete B.alias[ak];else B.alias[ak]=prevA;if(prevTo===undefined)delete r.to;else r.to=prevTo;tSave();TU.msg=`↩ “${esc(r.name)}” is back in “need a name”.`;TU.undo=null};tRender()}
TA.rassign=el=>rAssign(el.dataset.k,el.dataset.n);
TC.rassignsel=el=>rAssign(el.dataset.k,el.value);
TA.rignore=el=>{const B=tBatch(),k=el.dataset.k,r=rFind(k);B.ignored.push(k);tSave();TU.msg=`Ignored “${esc(r?r.name:'')}”.`;TU.undo=()=>{B.ignored=B.ignored.filter(x=>x!==k);tSave();TU.msg='';TU.undo=null};tRender()};
TA.runmatch=el=>{const B=tBatch(),r=rFind(el.dataset.k);if(!r)return;delete B.alias[normName(r.name)+'|'+(r.dev||'')];delete r.to;tSave();TU.rsel=null;TU.msg=`↩ “${esc(r.name)}” is back in “need a name”.`;TU.undo=null;tRender()};
TA.rundo=()=>{if(TU.undo)TU.undo();tRender()};
const rTable=()=>{const t=TU._table,h=TU._hws;return [['Student',...h.map(x=>x.t),'Average'],...t.map(r=>[r.n,...r.cs.map(c=>c.val===null?(c.bad.length?'changed':''):c.val+'%'),r.avg===null?'':r.avg+'%'])]};
TA.rcopy=async()=>{const tsv=rTable().map(r=>r.join('\t')).join('\n');try{await navigator.clipboard.writeText(tsv);$('#rcmsg').textContent='Copied ✓ — paste into Excel or Google Sheets.'}catch(e){$('#rcmsg').textContent='Could not copy here; use Download CSV.'}};
TA.rcsv=()=>{const csv=rTable().map(r=>r.map(v=>`"${String(v).replace(/"/g,'""')}"`).join(',')).join('\n');tDownload(`Results ${tBatch().name}.csv`,'\ufeff'+csv,'text/csv')};

/* ================= CLASS AND BATCHES ================= */
function t3Class(M){
  const T=tData(),B=tBatch(),S=tSet(),U=tUsual(B),hws=tHwList(B),rows=tRows(B),today=tToday();
  const closed=h=>h.d&&h.d<today;
  const all=rows.map(n=>{const cs=hws.map(h=>tCell(B,n,h.id,U));const m=cs.map(c=>c.val);const missClosed=hws.some((h,j)=>closed(h)&&m[j]===null);
    return {n,cs,m,a:tAvg(m),missClosed,miss:m.some(x=>x===null),late:cs.filter(c=>c.late&&!B.exc[c.k]).length,sl:tSlips(B,n)}});
  const N=all.length,cells=N*hws.length,handed=all.reduce((p,r)=>p+r.m.filter(x=>x!==null).length,0),lateN=all.reduce((p,r)=>p+r.late,0);
  const classAvg=tAvg(all.map(r=>r.a)),behind=all.filter(r=>r.missClosed||(r.a!==null&&r.a<S.nudge));
  const slipC={};all.forEach(r=>r.sl.list.forEach(([id])=>{slipC[id]=(slipC[id]||0)+1}));
  const slips=Object.entries(slipC).sort((a,b)=>b[1]-a[1]).slice(0,6);
  let L=all.filter(r=>TU.cf==='all'||(TU.cf.startsWith('slip:')?r.sl.list.some(([id])=>id===TU.cf.slice(5)):TU.cf==='nudge'?behind.includes(r):r.miss));
  if(TU.cq)L=L.filter(r=>normName(r.n).includes(normName(TU.cq)));
  if(TU.csort==='avg')L=L.slice().sort((a,b)=>(a.a===null?-1:a.a)-(b.a===null?-1:b.a));
  if(TU.csort==='miss')L=L.slice().sort((a,b)=>b.m.filter(x=>x===null).length-a.m.filter(x=>x===null).length);
  const tile=(l,v,s,col,tip)=>`<div class="t3tile" title="${esc(tip||'')}"><span class="t3lbl">${l}</span><b style="color:${col||'inherit'}">${v}</b><small>${s}</small></div>`;
  const cur=TU.side==='stu'?all.find(r=>r.n===TU.stu):null;
  const listLines=(TU.listVal||'').split('\n').map(x=>x.trim()).filter(Boolean);
  const dup=listLines.filter((x,i)=>listLines.findIndex(y=>normName(y)===normName(x))!==i),single=listLines.filter(x=>!/\s/.test(x));
  let side='';
  if(cur){const aliases=Object.entries(B.alias).filter(([,v])=>v===cur.n);
    side=`<div class="t3row"><div style="flex:1"><span class="t3lbl">STUDENT</span><h3 class="t3h2" style="margin:2px 0">${esc(cur.n)}</h3><span class="sub">${cur.a===null?'No marks yet':'Average '+cur.a+'%'} · ${cur.m.filter(x=>x!==null).length} of ${hws.length} handed in${cur.late?' · '+cur.late+' late':''}</span></div><button class="t3x" data-a="cclose" aria-label="Close">✕</button></div>
      ${hws.map((h,j)=>{const c=cur.cs[j],d=hwDue(h.d);return `<div class="t3card t3row"><span style="flex:1;display:flex;flex-direction:column"><b>${esc(h.t)}</b><small class="sub">${d.txt?'Due '+esc(d.txt):''}${c.late?' · '+lateStr(c.late):''}</small></span><b class="t3v ${tBand(c.val)}">${c.val===null?(closed(h)?'missing':'not yet'):c.val+'%'}</b></div>`}).join('')}
      <button class="link" data-a="tsec" data-s="res">Correct a mark in Results →</button>
      <div class="t3sect"><span class="t3lbl">WEAK SPOTS</span>${cur.sl.list.length?cur.sl.list.map(([id,x])=>`<div class="t3weak"><b>${esc(MBY[id]?MBY[id].t:slipName(id))}</b><small>${x.n}× · ${x.hw&&x.coach?'in homework and in their coach report':x.hw?'in homework mistakes':'from the coach report they sent'}${MBY[id]&&MBY[id].games[0]&&GAMES[MBY[id].games[0]]?' · practise with '+esc(GAMES[MBY[id].games[0]].title):''}</small></div>`).join(''):'<span class="sub">No repeated slips so far.</span>'}
        <small class="sub">${cur.sl.rep?'Last coach report: '+esc(cur.sl.rep.when):'No coach report sent yet. Students send one from Me → My coach.'}</small></div>
      <div class="t3sect"><span class="t3lbl">NOTE</span><textarea id="cnote" rows="2" placeholder="e.g. uses Joel’s phone · iPhone, browser is fine">${esc(B.notes[cur.n]||'')}</textarea><button class="btn primary" data-a="cnotesave" style="align-self:flex-start">${TU.noteSaved?'✓ Saved':'Save note'}</button></div>
      <div class="t3sect"><span class="t3lbl">ALSO SENDS AS</span>${aliases.length?aliases.map(([k])=>{const [raw,dev]=k.split('|');return `<div class="t3row"><span style="flex:1">“${esc(raw)}” from phone ${esc(dev)}</span><button class="link" data-a="cforget" data-k="${esc(k)}" style="color:var(--red)">Forget</button></div>`}).join(''):'<span class="sub">Only their exact name so far.</span>'}</div>
      <div class="t3sect"><button class="btn t3redline" data-a="cremove" data-n="${esc(cur.n)}">Remove ${esc(cur.n)} from this batch</button>
        <span class="sub">Their results stop counting here. Undo brings everything back.</span></div>`}
  else if(TU.side==='manage'){
    side=`<div class="t3row"><b style="flex:1;font-size:1.15rem">Manage ${esc(B.name)}</b><button class="t3x" data-a="cclose" aria-label="Close">✕</button></div>
      <button class="t3card" data-a="crename" style="text-align:left;font-weight:600">✎ Rename batch</button>
      ${TU.editList?`<div class="t3col"><span class="sub">One full name per line, as on the register. Students must type the same name in the app.${TU.listFromRes?' <b>No class list yet: these are the names from the results so far.</b> Delete or correct lines, then Save list.':''}</span>
        <textarea id="clist" data-i="clist" rows="14">${esc(TU.listVal)}</textarea><span class="sub" id="clistwarn" style="color:var(--terra)">${dup.length?'Listed twice: '+esc([...new Set(dup)].join(', ')):single.length?'Only one name: '+esc(single.join(', '))+'. A surname makes similar names easy to tell apart.':''}</span>
        <div class="t3row"><button class="btn primary" data-a="clistsave" style="flex:1">Save list</button><button class="btn" data-a="clistno" style="flex:1">Cancel</button></div></div>`
      :`<button class="t3card" data-a="clist" style="text-align:left;font-weight:600">👥 Edit the class list (${B.students.length} names)</button>`}
      <div class="t3sect"><span class="t3lbl">CAREFUL</span>${TU.danger?`<div class="t3danger" style="flex-direction:column;align-items:stretch"><span>${TU.danger==='clear'?`Remove every result in ${esc(B.name)}? The class list and homework stay. Download a backup first if you might need them.`:`Delete ${esc(B.name)} with its class list, homework and results? This can’t be undone without a backup.`}</span>
          <div class="t3row"><button class="btn t3red" data-a="cdangeryes" style="flex:1">${TU.danger==='clear'?'Clear all results':'Delete batch'}</button><button class="btn" data-a="cdangerno" style="flex:1">Keep it</button></div></div>`
        :`<div class="t3row"><button class="btn t3redline" data-a="cdanger" data-v="clear" style="flex:1">Clear results…</button><button class="btn t3redline" data-a="cdanger" data-v="delete" style="flex:1" ${Object.keys(T.batches).length<2?'disabled title="This is the only batch"':''}>Delete batch…</button></div>`}</div>`}
  M.innerHTML=`<div class="t3cls"><main class="t3main">
    <div class="t3row" style="flex-wrap:wrap">
      ${TU.renaming?`<input id="cren" value="${esc(B.name)}" class="t3renin"><button class="btn primary" data-a="crensave">Save</button><button class="btn" data-a="crenno">Cancel</button>`
      :`<div style="position:relative"><button class="t3switch" data-a="cswitch" aria-expanded="${TU.switchOpen}"><h1 class="t3h1">${esc(B.name)}</h1><span class="t3pill">${Object.keys(T.batches).length>1?Object.keys(T.batches).length+' batches':'Batches'} ▾</span></button>
        ${TU.switchOpen?`<div class="t3pop t3sw">${Object.entries(T.batches).map(([id,x])=>`<button class="t3item${id===T.cur?' on':''}" data-a="cpick" data-id="${id}"><b>${esc(x.name)}</b><small>${x.students.length} students · ${x.hw.length} homework</small></button>`).join('')}
          <div class="t3row" style="margin-top:6px"><input id="cnew" placeholder="New batch, e.g. BTh 2027–28" style="flex:1"><button class="btn primary" data-a="cadd">Add</button></div></div>`:''}</div>`}
      <button class="t3btn" data-a="cmanage" style="margin-left:auto">⚙ Manage batch</button></div>
    ${TU.msg&&TU.sec==='cls'?`<div class="t3msg"><span>${TU.msg}</span>${TU.undo?'<button class="btn" data-a="rundo">Undo</button>':''}</div>`:''}
    <div class="t3tiles">${tile('STUDENTS',N,B.students.length?'on the class list':'names from results (no class list yet)')}
      ${tile('HANDED IN',cells?Math.round(handed/cells*100)+'%':'–',`${handed} of ${cells} homework results`,'','Counts homework still open too')}
      ${tile('ON TIME',handed?Math.round((handed-lateN)/handed*100)+'%':'–',`${lateN} late`)}
      ${tile('CLASS AVERAGE',classAvg===null?'–':classAvg+'%',S.count==='best'?'best attempts, your corrections included':'first attempts, your corrections included','var(--blue)')}
      ${tile('NEEDS A NUDGE',behind.length,`missed a closed homework, or under ${S.nudge}%`,behind.length?'var(--red)':'var(--green)')}</div>
    <div class="t3row"><b style="flex:1">Homework in this batch</b><button class="link" data-a="cnewhw">＋ New homework</button></div>
    <div class="t3hwcards">${hws.length?hws.slice().reverse().map(h=>{const got=all.filter(r=>r.m[hws.indexOf(h)]!==null).length,av=tAvg(all.map(r=>r.m[hws.indexOf(h)])),d=hwDue(h.d);
      return `<button class="t3card t3col" data-a="cgohw" data-id="${h.id}" style="text-align:left"><span class="t3row"><b style="flex:1">${esc(h.t)}</b><small style="font-weight:700;color:${closed(h)?'var(--muted)':'var(--terra)'}">${closed(h)?'CLOSED '+esc(d.txt):d.txt?'OPEN · due '+esc(d.txt):'OPEN'}</small></span>
        <span class="t3bar"><i style="width:${N?Math.round(got/N*100):0}%"></i></span><span class="t3row sub"><span style="flex:1">${got} of ${N} handed in</span><span>average <b>${av===null?'–':av+'%'}</b></span></span></button>`}).join(''):'<span class="sub">No homework yet.</span>'}</div>
    <div class="t3card t3col"><div class="t3row"><b>What the class keeps getting wrong</b><span class="sub">from homework mistakes and coach reports students sent · click one to see who</span></div>
      ${slips.length?`<div class="t3slips">${slips.map(([id,n])=>`<button class="t3slip${TU.cf==='slip:'+id?' on':''}" data-a="cslip" data-id="${id}"><span style="flex:1">${esc(MBY[id]?MBY[id].t:slipName(id))}<br><small class="sub">Ch ${MBY[id]?MBY[id].ch:'?'}${MBY[id]&&MBY[id].games[0]&&GAMES[MBY[id].games[0]]?' · practise with '+esc(GAMES[MBY[id].games[0]].title):''}</small></span><b style="color:var(--red);white-space:nowrap">${n} student${n>1?'s':''}</b></button>`).join('')}</div>`:'<span class="sub">Nothing repeated yet. Slips come from homework results (sent from this version on) and coach reports.</span>'}${tSlipFix()}</div>
    <div class="t3card t3col" style="padding:0">
      <div class="t3row" style="padding:10px 12px;border-bottom:1.5px solid var(--line);flex-wrap:wrap"><b style="margin-right:8px">Students</b>
        ${[['all','All'],['nudge',`Needs a nudge (${behind.length})`],['miss','Anything missing']].map(([v,l])=>`<button class="t3pill${TU.cf===v?' on':''}" data-a="cfilt" data-v="${v}">${l}</button>`).join('')}
        <input id="cq" data-i="cq" value="${esc(TU.cq)}" placeholder="Find a student" style="margin-left:auto;width:200px">
        <label class="sub t3row" style="gap:6px">Sort<select data-c="csort">${[['name','Name'],['avg','Average, low first'],['miss','Missing work first']].map(([v,l])=>`<option value="${v}" ${TU.csort===v?'selected':''}>${l}</option>`).join('')}</select></label></div>
      <table class="t3t t3roster"><thead><tr><th style="width:32%">Name</th><th>Homework</th><th style="width:90px">Done</th><th style="width:90px">Average</th><th style="width:70px">Late</th></tr></thead><tbody>
        ${L.map(r=>`<tr class="${TU.stu===r.n&&TU.side==='stu'?'on':''}" data-a="cstu" data-n="${esc(r.n)}"><td><b>${esc(r.n)}</b>${B.notes[r.n]?tIcon('note','grey','Note: '+B.notes[r.n]):''}</td>
          <td><span class="t3dots">${r.m.map((m,j)=>`<span class="t3d ${tBand(m)}${r.cs[j].late&&!B.exc[r.cs[j].k]?' late':''}" title="${esc(hws[j].t)}: ${m===null?(closed(hws[j])?'not handed in':'not yet'):m+'%'}${r.cs[j].late?' · '+lateStr(r.cs[j].late):''}">${m===null?'–':m}</span>`).join('')}</span></td>
          <td style="color:${r.missClosed?'var(--red)':'inherit'};font-weight:600">${r.m.filter(x=>x!==null).length} / ${hws.length}</td><td><b class="t3v ${tBand(r.a)}" style="background:none">${r.a===null?'–':r.a+'%'}</b></td><td class="sub">${r.late||''}</td></tr>`).join('')}</tbody></table>
      <div class="sub" style="padding:8px 12px">Boxes: one per homework, oldest first, showing the mark. Dashed = not handed in. Orange edge = late. Showing ${L.length} of ${N}.</div></div>
    </main>${side?`<aside class="t3over">${side}</aside>`:''}</div>`;
}
TA.cswitch=()=>{TU.switchOpen=!TU.switchOpen;tRender()};
TA.cpick=el=>{const T=tData();T.cur=el.dataset.id;tSave();Object.assign(TU,{switchOpen:false,side:null,stu:null,rsel:null,hwSel:null,cf:'all',danger:null,editList:false});tRender()};
TA.cadd=()=>{const n=$('#cnew').value.trim();if(!n)return $('#cnew').focus();const T=tData(),id='b'+Date.now().toString(36);T.batches[id]=tBatchFix({name:n});T.cur=id;tSave();
  Object.assign(TU,{switchOpen:false,side:'manage',editList:true,listVal:'',stu:null,hwSel:null});tRender()};
TA.cmanage=()=>{TU.side='manage';TU.stu=null;TU.danger=null;tRender()};
TA.cclose=()=>{TU.side=null;TU.stu=null;TU.editList=false;TU.danger=null;tRender()};
TA.cstu=el=>{TU.side='stu';TU.stu=el.dataset.n;TU.noteSaved=false;tRender()};
TA.cfilt=el=>{TU.cf=el.dataset.v;tRender()};
TA.cslip=el=>{const v='slip:'+el.dataset.id;TU.cf=TU.cf===v?'all':v;tRender()};
TN.cq=el=>{TU.cq=el.value;const p=el.selectionStart;tRender();const q=$('#cq');if(q){q.focus();q.setSelectionRange(p,p)}};
TC.csort=el=>{TU.csort=el.value;tRender()};
TA.cgohw=el=>{TU.sec='hw';TU.hwSel=el.dataset.id;TU.mode='view';tRender()};
TA.cnewhw=()=>{TU.sec='hw';TA.hnew()};
TA.cnotesave=()=>{const B=tBatch(),v=$('#cnote').value.trim();if(v)B.notes[TU.stu]=v;else delete B.notes[TU.stu];tSave();TU.noteSaved=true;tRender()};
TA.cforget=el=>{delete tBatch().alias[el.dataset.k];tSave();tRender()};
TA.crename=()=>{TU.renaming=true;TU.side=null;tRender();const i=$('#cren');if(i){i.focus();i.select()}};
TA.crensave=()=>{const n=$('#cren').value.trim();if(n){tBatch().name=n;tSave()}TU.renaming=false;tRender()};
TA.crenno=()=>{TU.renaming=false;tRender()};
TA.clist=()=>{const B=tBatch();TU.editList=true;TU.listFromRes=!B.students.length;TU.listVal=(B.students.length?B.students:tRows(B)).join('\n');tRender()};
TN.clist=el=>{TU.listVal=el.value;const L=el.value.split('\n').map(x=>x.trim()).filter(Boolean),d=L.filter((x,i)=>L.findIndex(y=>normName(y)===normName(x))!==i),s=L.filter(x=>!/\s/.test(x));
  $('#clistwarn').textContent=d.length?'Listed twice: '+[...new Set(d)].join(', '):s.length?'Only one name: '+s.join(', ')+'. A surname makes similar names easy to tell apart.':''};
TA.clistsave=()=>{const B=tBatch(),L=$('#clist').value.split('\n').map(x=>x.trim()).filter(Boolean),seen=new Set();B.students=L.filter(x=>{const k=normName(x);if(seen.has(k))return false;seen.add(k);return true});tSave();TU.editList=false;tRender()};
TA.clistno=()=>{TU.editList=false;tRender()};
TA.cdanger=el=>{TU.danger=el.dataset.v;tRender()};TA.cdangerno=()=>{TU.danger=null;tRender()};
TA.cdangeryes=()=>{const T=tData(),B=tBatch();
  if(TU.danger==='clear'){Object.assign(B,{results:[],coach:[],ov:{},exc:{},removed:{},man:{},ignored:[]});TU.lastImport=null}
  else{if(Object.keys(T.batches).length<2)return;delete T.batches[T.cur];T.cur=Object.keys(T.batches)[0];TU.side=null}
  tSave();TU.danger=null;tRender()};

/* ================= SETTINGS ================= */
function t3Settings(M){
  const S=tSet();
  const num=(k,label,help,step,lo,hi,unit)=>`<div class="t3set wide"><span style="flex:1">${label}<br><small class="sub">${help}</small></span><button class="t3step" data-a="sstep" data-k="${k}" data-d="${-step}" data-lo="${lo}" data-hi="${hi}" aria-label="Lower">−</button><b class="t3num" style="min-width:60px">${S[k]}${unit}</b><button class="t3step" data-a="sstep" data-k="${k}" data-d="${step}" data-lo="${lo}" data-hi="${hi}" aria-label="Higher">+</button></div>`;
  const pills=(k,opts)=>opts.map(([v,l])=>`<button class="t3pill${S[k]===v?' on':''}" data-a="spill" data-k="${k}" data-v="${v}">${l}</button>`).join('');
  M.innerHTML=`<div class="t3main" style="max-width:1300px">
    <div class="t3row"><h1 class="t3h1">Settings</h1><span class="sub" style="color:var(--green);font-weight:600">${TU.sSaved?'✓ Saved':'Changes save as you make them'}</span><button class="btn" data-a="sreset" style="margin-left:auto">Back to the usual settings</button></div>
    <div class="t3cols" style="align-items:start"><div class="t3col" style="gap:18px">
      <section class="t3card t3col"><b class="t3h3">Marks and colours</b>${num('green','Green from','Good marks',5,50,100,'%')}${num('red','Red below','Marks to worry about; blue is in between',5,30,95,'%')}${num('nudge','“Needs a nudge” below','Average under this, or a closed homework missed',5,30,90,'%')}
        <div class="t3row sub">Looks like: ${[95,85,70,60,40].map(m=>`<span class="t3d ${tBand(m)}">${m}</span>`).join('')}</div></section>
      <section class="t3card t3col"><b class="t3h3">Homework</b>${num('long','Warn when homework is longer than','A gentle note in New homework; you can still save',5,5,60,' min')}${num('parts','Most parts in one homework','',1,1,6,'')}
        <div class="t3set wide"><span style="flex:1">Mark that counts in the table<br><small class="sub">Retakes are always allowed and always shown.</small></span>${pills('count',[['first','First attempt'],['best','Best attempt']])}</div>
        <span class="sub">Due dates count the whole day: anything sent that day is on time.</span></section>
      <section class="t3card t3col"><b class="t3h3">Names</b><label class="t3row"><input type="checkbox" data-c="sremember" ${S.remember?'checked':''} style="width:20px;height:20px"> Remember my name matches (per phone)</label>
        <span class="sub">Only an exact match to the class list goes in by itself. Anything else always asks you.</span></section></div>
      <section class="t3card t3col"><b class="t3h3">Games for homework</b>
        <div class="t3set wide"><span style="flex:1">The New homework list shows first</span>${pills('set',[['core','Core set'],['all','All games']])}</div>
        <span class="sub">One core set for every chapter: New homework shows only the ticked games that fit the chapter you pick, and marks the ones new in that chapter. ${S.core.length} ticked; the rest are one click away under “All games”.</span>
        ${(()=>{const app=APP_CORE.filter(g=>HWCAT[g]),plus=S.core.filter(g=>!app.includes(g)),minus=app.filter(g=>!S.core.includes(g));
          return `<div class="t3box" style="gap:6px"><b>Students’ main games</b><span class="sub">${plus.length||minus.length?`Students’ phones still show the old list. Different: ${plus.map(g=>'+ '+esc(GAMES[g].title)).concat(minus.map(g=>'− '+esc(GAMES[g].title))).join(', ')}.`:'Students’ phones show the same games as this core set.'} The students’ list is built into the app, so changing it means a new version: copy the list and paste it to Claude.</span>
            <div class="t3row"><button class="btn primary" data-a="scopy">📋 Copy the core list for Claude</button><span class="sub" id="scmsg"></span></div><div id="scbox"></div></div>`})()}
        ${HW_GROUPS.map(([k,n])=>`<div class="t3lbl" style="margin-top:6px">${n.toUpperCase()}</div><div class="t3grid2">${Object.keys(HWCAT).filter(g=>HWCAT[g][1]===k).map(g=>`<label class="t3row" style="min-height:32px"><input type="checkbox" data-c="score" data-g="${g}" ${S.core.includes(g)?'checked':''} style="width:18px;height:18px"> ${GAMES[g].icon} ${esc(GAMES[g].title)} <small class="sub">Ch ${HWCAT[g][2]}</small></label>`).join('')}</div>`).join('')}</section></div></div>`;
}
TA.sstep=el=>{const S=tSet(),k=el.dataset.k;S[k]=Math.max(+el.dataset.lo,Math.min(+el.dataset.hi,S[k]+(+el.dataset.d)));tSave();TU.sSaved=true;tRender()};
TA.spill=el=>{tSet()[el.dataset.k]=el.dataset.v;tSave();TU.sSaved=true;tRender()};
TC.sremember=el=>{tSet().remember=el.checked;tSave();TU.sSaved=true;tRender()};
TC.score=el=>{const S=tSet(),g=el.dataset.g;S.core=el.checked?[...new Set(S.core.concat(g))]:S.core.filter(x=>x!==g);tSave();TU.sSaved=true;tRender()};
const sCoreText=()=>{const S=tSet(),app=APP_CORE.filter(g=>HWCAT[g]),plus=S.core.filter(g=>!app.includes(g)),minus=app.filter(g=>!S.core.includes(g));
  return ['Greek Paradigm Games: please make this the students’ main games list (APP_CORE in index.html). Flashcards stays visible as it is.',
    'Core set ('+S.core.length+' games, from Teacher screen → Settings, '+tToday()+'):',
    ...HW_GROUPS.flatMap(([k,n])=>{const L=S.core.filter(g=>HWCAT[g]&&HWCAT[g][1]===k);return L.length?[n+': '+L.map(g=>`${GAMES[g].title} [${g}]`).join(', ')]:[]}),
    plus.length||minus.length?'Change from the current app: '+plus.map(g=>'add '+GAMES[g].title+' ['+g+']').concat(minus.map(g=>'remove '+GAMES[g].title+' ['+g+']')).join('; ')+'.':'No change from the current app.',
    'Also use this as the default core set in the teacher screen.'].join('\n')};
TA.scopy=async()=>{const t=sCoreText();try{await navigator.clipboard.writeText(t);$('#scmsg').textContent='Copied ✓ — paste it into your chat with Claude.'}catch(e){$('#scbox').innerHTML=`<textarea readonly rows="8">${esc(t)}</textarea>`}};
TA.sreset=()=>{tData().settings=JSON.parse(JSON.stringify(TSET_DEF));tSave();TU.sSaved=true;tRender()};

/* ================= PREVIEW INSIDE THE TEACHER SCREEN (?demo=…) =================
   A copy of the app in a frame shows a real question, or the student's homework screen. Nothing is saved. */
function demoBoot(){
  const q=new URLSearchParams(location.search);document.body.classList.add('demo');
  ST.name=ST.name&&ST.name.trim()?ST.name:'Student';ST.mode='test';
  if(DEMO==='hw'){const h=hwFromLink(q.get('h')||'');if(!h){app.innerHTML='<p class="sub">Preview not available.</p>';return}hwSet(h);ST.hwPreviewDemo=1;return homeworkScreen()}
  let p=null;try{p=JSON.parse(q.get('p')||'null')}catch(e){}
  const ch=+q.get('ch')||2;if(!p||!GAMES[p.g]){app.innerHTML='';return}
  const x=hwGameOpt(p,ch);ST.chs=x.c;
  start(p.g,Object.assign({},x.o,{hw:1,forceTest:1,hwN:p.n}));
}

/* the selected class mistake: what it looks like and how to fix it, ready for reteaching */
function tSlipFix(){
  const id=(TU.cf||'').startsWith('slip:')?TU.cf.slice(5):null,m=id&&MBY[id];if(!m)return '';
  const nb=m.notes&&m.notes.length&&typeof NBYID!=='undefined'?m.notes.map(n=>NBYID[n]).filter(Boolean):[];
  return `<div class="t3fix"><b>${esc(m.t)}</b>
    <div class="t3fixrow"><span class="t3bad">✗ <span class="gk">${m.bad}</span></span><span class="t3good">✓ <span class="gk">${m.good}</span></span></div>
    <p>${m.fix}</p>${nb.length?`<small class="sub">Revision notes: ${nb.map(n=>esc(n.t||n.title||'')).join(' · ')}</small>`:''}</div>`;
}

/* remove one student from this batch: off the class list (a list is made from the names so far if there is none),
   and their results are set aside so they do not come back under “need a name”. Undo restores both. */
TA.cremove=el=>{const B=tBatch(),n=el.dataset.n,prevS=B.students.slice(),prevI=B.ignored.slice();
  const mine=B.results.concat(B.coach).filter(r=>tWho(B,r)===n||normName(r.name)===normName(n)).map(rKey);
  B.students=(B.students.length?B.students:tRows(B)).filter(x=>normName(x)!==normName(n));
  B.ignored=[...new Set(B.ignored.concat(mine))];tSave();
  TU.side=null;TU.stu=null;TU.msg=`Removed “${esc(n)}” from this batch.`;
  TU.undo=()=>{B.students=prevS;B.ignored=prevI;tSave();TU.msg='';TU.undo=null};tRender()};

/* the backup reminder: only when there is something to lose (results, homework or a class list) */
function tHasData(T){return Object.values(T.batches||{}).some(b=>(b.results||[]).length||(b.hw||[]).length||(b.students||[]).length)}
TA.tbklater=()=>{TU.bkLater=true;tRender()};

/* ---- ? Help: the guide video and quick answers ---- */
const T_HELP=[
 ['Make and share homework','<b>Homework → ＋ New homework</b>: pick a game, check it in the middle, <b>Add to homework</b>, then <b>Save homework</b>. On its page, <b>📋 Copy message</b> and paste it into your class WhatsApp group.',6],
 ['Bring results in','In WhatsApp, open the group → <b>⋮ → More → Export chat → Without media</b>, and send the file to this computer. Then <b>Results → 📂 Open WhatsApp export</b>. For one or two results: <b>📋 Paste messages</b>.',12],
 ['A name doesn’t match','Results in <b>“need a name”</b> wait for you: click the right student (the app remembers it), or <b>Not from this class</b>.',13],
 ['Correct, remove or add a mark','<b>Results</b> → click the mark → <b>Correct the mark</b> or <b>Remove this entry</b>. Click an empty box to add a mark by hand, for work on paper.',16],
 ['Add or remove students','<b>Class → ⚙ Manage batch → 👥 Edit the class list</b>: one full name per line. To remove one student: click their name → <b>Remove … from this batch</b>.',5],
 ['A new class or year','<b>Class → Batches ▾</b>: type the new batch name and press <b>Add</b>. Each batch keeps its own list, homework and results.',4],
 ['See who needs help','<b>Class</b>: <b>Needs a nudge</b>, and <b>What the class keeps getting wrong</b> (click one to see the fix and the students).',19],
 ['Keep everything safe','Everything lives only in this browser. <b>💾 Download backup</b> every week (the header reminds you), and <b>🔒 Lock</b> before you lend this device.',22]];
function tHelpHtml(){return `<div class="t3pop t3help" role="dialog" aria-label="Help"><div class="t3row"><b style="flex:1;font-size:1.05rem">Help</b><button class="t3x" data-a="thelp" aria-label="Close">✕</button></div>
  <button class="btn primary wide" data-a="tvid" data-s="1" style="margin:6px 0 4px">▶ Watch the teacher screen guide (10 min)</button>
  <p class="sub" style="margin:0 0 8px">A video tour with a made-up class. Use ☰ Scenes in the video to jump to a topic.</p>
  ${T_HELP.map(([q,a,s])=>`<details class="t3hq"><summary>${q}</summary><p>${a}</p><button class="link" data-a="tvid" data-s="${s}">▶ Show me in the video</button></details>`).join('')}</div>`}
TA.thelp=()=>{TU.help=!TU.help;TU.bk=false;tRender()};
TA.tvid=el=>{TU.vid=+el.dataset.s||1;TU.help=false;tRender()};
TA.tvidx=()=>{TU.vid=null;tRender()};
