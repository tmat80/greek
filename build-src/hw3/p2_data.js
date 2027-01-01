
/* ================= TEACHER DATA (this browser only) =================
   gk-teacher = {v:3, cur, batches:{id:{name, students[], hw[], results[], coach[], notes{}, known{}, alias{}, ignored[], ov{}, exc{}, removed{}, man{}}}, settings, backupAt} */
const TSET_DEF={green:85,red:65,nudge:60,long:15,parts:4,count:'first',set:'core',remember:true,core:HW_CORE_DEF.slice()};
function tBatchFix(b){
  for(const k of ['students','hw','results','coach','ignored'])if(!Array.isArray(b[k]))b[k]=[];
  for(const k of ['notes','known','alias','ov','exc','removed','man'])if(!b[k]||typeof b[k]!=='object')b[k]={};
  b.hw=b.hw.map(h=>{if(h.v===3)return h;   // homework saved by the earlier teacher tab
    const ch=Math.max(2,...h.p.flatMap(p=>[].concat(p.c==='all'?[7]:p.c)));
    return {v:3,id:h.id,t:h.t,d:h.d||null,ch:Math.min(7,ch),created:h.created||Date.now(),p:h.p.filter(p=>HWCAT[p.g]).map(p=>({g:p.g,v:[],n:p.n||HWCAT[p.g][6]}))}}).filter(h=>h.p.length);
  return b;
}
function tLoad(){let T=null;try{T=JSON.parse(localStorage.getItem('gk-teacher')||'null')}catch(e){}
  if(!T||!T.batches||!Object.keys(T.batches).length)T={v:3,cur:'b1',batches:{b1:{name:'My class'}},backupAt:0};
  for(const id in T.batches)tBatchFix(T.batches[id]);
  T.settings=Object.assign({},TSET_DEF,T.settings||{});if(!Array.isArray(T.settings.core))T.settings.core=HW_CORE_DEF.slice();
  if(!T.batches[T.cur])T.cur=Object.keys(T.batches)[0];T.v=3;return T}
let TD=null;const tData=()=>TD||(TD=tLoad());
const tSave=()=>{try{localStorage.setItem('gk-teacher',JSON.stringify(TD))}catch(e){alert('Could not save — the browser storage is full.')}};
const tBatch=()=>tData().batches[tData().cur];
const tSet=()=>tData().settings;

/* ---- reading results (pasted text or a WhatsApp export) ---- */
const WA_PREFIX=/^\u200e?\[?\d{1,4}[\/.\-]\d{1,2}[\/.\-]\d{2,4},?\s+\d{1,2}[:.]\d{2}(?:[:.]\d{2})?(?:\s|\u202f)*(?:[ap]\.?\s?m\.?)?\]?\s*(?:-\s*)?([^:]{1,80}):\s?/i;
function parseResults(text){
  const raw=String(text||'').replace(/\r/g,'').replace(/[\u200e\u200f\u202a-\u202e]/g,'').split('\n');
  const L=raw.map(l=>{const m=l.match(WA_PREFIX);return m?{t:l.slice(m[0].length),from:m[1].trim()}:{t:l,from:null}});
  const out=[];
  for(let i=0;i<L.length;i++){
    const t=L[i].t,mk=t.search(/Greek (homework|test|practice|coach report) · /);
    if(mk>=0){
      const block=[t.slice(mk).replace(/^\s+/,'')];let j=i+1,code=null;
      for(;j<L.length&&j<i+18;j++){const m=L[j].t.match(/^\s*Check:\s*([0-9A-Za-z]{3})-?([0-9A-Za-z]{3})\b/);if(m){code=(m[1]+'-'+m[2]).toUpperCase();break}block.push(L[j].t.trim())}
      if(!code)continue;
      const fix=code.replace(/O/g,'0').replace(/[IL]/g,'1').replace(/U/g,'V');
      const r={ok:sigCode(block)===fix,code:fix,from:L[i].from,lines:block};
      const hd=block[0];
      let m=hd.match(/Greek homework · (.*) · #([0-9A-Z]{4})\s*$/);
      if(m){r.kind='hw';r.name=(block[1]||'').trim();r.title=m[1];r.hw=m[2];r.parts=[];r.slips=[];
        for(const l of block.slice(2)){let q;
          if(q=l.match(/^(\d+)\. (.*): (\d+)\/(\d+)$/))r.parts.push({label:q[2],pts:+q[3],poss:+q[4]});
          else if(q=l.match(/^Total (\d+)\/(\d+) \((\d+)%\) · attempt (\d+) · (on time|late by (\d+) days?)/)){r.pts=+q[1];r.poss=+q[2];r.pct=+q[3];r.att=+q[4];r.late=q[6]?+q[6]:0}
          else if(q=l.match(/^Slips: (.*)$/))r.slips=parseSlips(q[1]);
          else if(q=l.match(/^(.*) · (app|browser) · phone ([0-9A-Z]{4})$/)){r.when=q[1];r.app=q[2]==='app';r.dev=q[3]}}
      }else if(m=hd.match(/Greek coach report · (.*)$/)){
        r.kind='coach';r.name=m[1].trim();r.items=[];
        for(const l of block.slice(1)){let q;
          if(q=l.match(/^(\d+)\. (.*) ×(\d+)$/)){const id=SLIP_BY_SHORT[normTxt(q[2])];if(id)r.items.push([id,+q[3]])}
          else if(q=l.match(/^(.*) · last 3 weeks · (\d+) answers$/)){r.when=q[1];r.answers=+q[2]}
          else if(q=l.match(/^(app|browser) · phone ([0-9A-Z]{4})$/)){r.app=q[1]==='app';r.dev=q[2]}}
      }else{
        r.kind='test';r.name=(block[1]||'').trim();r.title=hd.replace(/^\S*\s*Greek (test|practice) · /,'');r.practice=/Greek practice/.test(hd);
        for(const l of block.slice(2)){let q;
          if(q=l.match(/^Score (\d+) \/ (\d+)/)){r.pts=+q[1];r.poss=+q[2];r.pct=r.poss?Math.round(100*r.pts/r.poss):0}
          else if(q=l.match(/^Score (.*)$/))r.score=q[1];
          else if(q=l.match(/^(.*) · (app|browser) · phone ([0-9A-Z]{4})$/)){r.when=q[1].replace(/ · time .*$/,'');r.app=q[2]==='app';r.dev=q[3]}}
      }
      out.push(r);i=j;continue;
    }
    /* older cards: "Check code: XXXX-XXXX-…" with the name on the line after the heading */
    const om=t.match(/Check code:\s*([0-9A-Za-z\- ]{16,30})/);
    if(om){let k=i-1;while(k>=0&&k>i-6&&!/Biblical Greek 1 ·/.test(L[k].t))k--;
      if(k>=0&&/Biblical Greek 1 ·/.test(L[k].t)){const nm=(L[k+1]&&L[k+1].t.split(' — ')[0]||'').trim(),d=readCheckCode(om[1],nm);
        out.push({kind:'old',ok:d.ok,code:om[1].trim(),name:nm,from:L[i].from,title:d.ok?(GAMES[d.game]?GAMES[d.game].title:d.game)+(d.hw?' (homework)':''):'Older score card',pts:d.pts,poss:d.poss,pct:d.ok&&d.poss?Math.round(100*d.pts/d.poss):null,dev:d.dev||null,app:d.inst,when:d.ok?whenStr(d.t):'',lines:[]})}}
  }
  return out;
}
const rKey=r=>r.code+'|'+normName(r.name)+'|'+(r.hw||r.kind);
function tImport(text){
  const B=tBatch(),found=parseResults(text);let added=0,dup=0;
  const have=new Set(B.results.map(rKey).concat(B.coach.map(rKey)));
  for(const r of found){if(have.has(rKey(r))){dup++;continue}have.add(rKey(r));
    if(r.kind==='coach'){B.coach.push({kind:'coach',ok:r.ok,code:r.code,name:r.name,items:r.items,when:r.when||'',answers:r.answers||0,app:r.app,dev:r.dev||null,at:Date.now()});added++;continue}
    B.results.push({kind:r.kind,ok:r.ok,code:r.code,name:r.name,title:r.title,hw:r.hw||null,parts:r.parts||null,slips:r.slips||[],pts:r.pts??null,poss:r.poss??null,pct:r.pct??null,score:r.score||'',practice:!!r.practice,att:r.att||1,late:r.late||0,when:r.when||'',app:r.app,dev:r.dev||null,from:r.from||null,at:Date.now()});added++}
  tSave();
  return {found:found.length,ok:found.filter(r=>r.ok).length,bad:found.filter(r=>!r.ok).length,added,dup,coach:found.filter(r=>r.kind==='coach').length,
    tests:found.filter(r=>r.kind==='test'||r.kind==='old').length};
}

/* ---- who sent it: exact name on the class list, else a remembered match (name + phone), else ask ---- */
function tWho(B,r){
  const k=normName(r.name);
  if(!B.students.length)return r.name.trim()||null;
  const s=B.students.find(x=>normName(x)===k);if(s)return s;
  const a=B.alias[k+'|'+(r.dev||'')];if(a&&B.students.includes(a))return a;
  return null;
}
const tViaAlias=(B,r)=>B.students.length&&!B.students.some(x=>normName(x)===normName(r.name))&&!!B.alias[normName(r.name)+'|'+(r.dev||'')];
function tRows(B){
  if(B.students.length)return B.students.slice();
  const seen=new Map();for(const r of B.results.concat(B.coach)){const n=(r.name||'').trim(),k=normName(n);if(k&&!seen.has(k))seen.set(k,n)}
  return [...seen.values()].sort((a,b)=>a.localeCompare(b));
}
/* each student's usual phone = the one they send from most */
function tUsual(B){const c={};for(const r of B.results){if(!r.ok||!r.dev)continue;const n=tWho(B,r);if(!n)continue;(c[n]=c[n]||{})[r.dev]=(c[n][r.dev]||0)+1}
  const u={};for(const n in c)u[n]=Object.entries(c[n]).sort((a,b)=>b[1]-a[1])[0][0];return u}
const tCellKey=(name,hw)=>normName(name)+'|'+hw;
/* everything about one student × one homework */
function tCell(B,name,hwId,U){
  const k=tCellKey(name,hwId),S=tSet();
  const all=B.results.filter(r=>r.kind==='hw'&&r.hw===hwId&&tWho(B,r)===name).sort((a,b)=>a.att-b.att||a.at-b.at);
  const removed=!!B.removed[k],man=B.man[k],ov=B.ov[k];
  const ok=removed?[]:all.filter(r=>r.ok),bad=removed?[]:all.filter(r=>!r.ok);
  let pick=null;if(ok.length)pick=S.count==='best'?ok.reduce((a,r)=>r.pct>a.pct?r:a,ok[0]):ok[0];
  const val=ov?ov.pct:pick?pick.pct:man?man.pct:null;
  const marks=[];
  if(ov)marks.push(['pen','blue',`Corrected by you from ${pick?pick.pct+'%':'—'} · ${ov.reason||'no reason given'}`]);
  if(!pick&&man)marks.push(['pen','blue',`Added by you · ${man.note||'by hand'}`]);
  if(ok.length>1)marks.push(['txt','blue',`${ok.length} tries · best ${Math.max(...ok.map(r=>r.pct))}%`,'×'+ok.length]);
  const f=pick||ok[0];
  if(f&&f.late)marks.push(['clock',B.exc[k]?'grey':'terra',`Late by ${f.late} day${f.late>1?'s':''}${B.exc[k]?' · excused':''}`]);
  if(f&&f.dev&&U){const own=U[name];if(own&&own!==f.dev){const lender=Object.keys(U).find(n=>n!==name&&U[n]===f.dev);
    if(lender)marks.push(['phone',B.known[name]?'grey':'red',`Sent from ${lender}’s phone${B.known[name]?' · noted: '+(B.notes[name]||''):''}`])}}
  if(f&&f.app===false)marks.push(['globe',B.known[name]?'grey':'red',B.known[name]?'Browser, not the app · noted: '+(B.notes[name]||''):'Sent from a browser tab, not the installed app']);
  if(bad.length)marks.push(['txt','red',`${bad.length} copy${bad.length>1?' was':' was'} changed after the app made it`,'✗']);
  return {k,all,ok,bad,pick,val,man,ov,removed,marks,late:f?f.late:0,empty:val===null&&!bad.length};
}
function tHwList(B){return B.hw.slice().sort((a,b)=>(a.created||0)-(b.created||0))}
function tHwCount(B,id){return new Set(B.results.filter(r=>r.kind==='hw'&&r.hw===id).map(r=>normName(r.name))).size}
/* results that need a name */
function tUnmatched(B){
  if(!B.students.length)return [];
  return B.results.filter(r=>r.kind==='hw'&&!tWho(B,r)&&!B.ignored.includes(rKey(r)));
}
function tSuggest(B,r,U){const toks=normName(r.name)?String(r.name).toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').split(/[^a-z0-9\u0370-\u03ff]+/).filter(Boolean):[];
  return B.students.map(n=>{const nt=n.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').split(/[^a-z0-9\u0370-\u03ff]+/).filter(Boolean);let sc=0,why=[];
    const w=toks.filter(t=>nt.some(x=>x.startsWith(t)||t.startsWith(x))).length;if(w){sc+=w*10;why.push('name starts the same')}
    if(U[n]&&U[n]===r.dev){sc+=100;why.push('usually sends from this phone')}
    return {n,sc,why:why.join(' · ')}}).filter(x=>x.sc>0).sort((a,b)=>b.sc-a.sc).slice(0,3)}
/* weak spots: the latest coach report a student sent (it already includes their homework slips up to then),
   plus slips from homework results made after that report. No report: homework slips only. */
const tWhenT=(w,fb)=>{const m=String(w||'').match(/(\d{1,2}) ([A-Za-z]{3})\w*,? (\d{4}),? (\d{1,2})[:.](\d{2})\s*([ap])\.?m/i);
  if(!m)return fb||0;const M='janfebmaraprmayjunjulaugsepoctnovdec'.indexOf(m[2].toLowerCase())/3;let h=+m[4]%12;if(m[6].toLowerCase()==='p')h+=12;
  return new Date(+m[3],M,+m[1],h,+m[5]).getTime()};
function tSlips(B,name){
  const c={},add=(id,n,src)=>{c[id]=c[id]||{n:0,hw:0,coach:0};c[id].n+=n;c[id][src]+=n};
  const rep=B.coach.filter(r=>r.ok&&tWho(B,r)===name).sort((a,b)=>tWhenT(b.when,b.at)-tWhenT(a.when,a.at))[0];
  const after=rep?tWhenT(rep.when,rep.at):-1;
  if(rep)for(const [id,n] of rep.items)add(id,n,'coach');
  for(const r of B.results)if(r.ok&&r.kind==='hw'&&tWho(B,r)===name&&tWhenT(r.when,r.at)>after)for(const [id,n] of r.slips||[])add(id,n,'hw');
  return {list:Object.entries(c).filter(([,x])=>x.n>=2).sort((a,b)=>b[1].n-a[1].n),rep};
}
