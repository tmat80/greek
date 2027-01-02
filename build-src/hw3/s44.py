# 44. Version number in Me (after © Thomas Mathew). Tap it for a short list of what changed.
#     Numbering A.b.c: very small fix +0.0.1 · normal change +0.1 · major change → next whole number.
#     At each release: raise APP_VER and put a new entry at the top of APP_CHANGES.
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s44 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)
R("""/* ---- hidden teacher settings (tap the faint dot left of © Thomas Mathew) ---- */""",
  """/* ---- version (shown in Me after © Thomas Mathew; tap for what changed) ---- */
const APP_VER='1.5.0';
const APP_CHANGES=[
  {v:'1.5.0',d:'2 Jan 2027',x:['Chapters 8, 9, 10: deponents, pronouns, relatives','New games: Gender Traps, Relative Pronoun','🎲 Try the games: samples, nothing saved','“New” label on newly unlocked games','Clearer game names','Newest chapter first: Paradigm Builder, notes','Answers name the verb','Chart opens at the question’s table','Me: Homework section · shorter score cards','Teacher: copy missing names · counts fixed']},
  {v:'1.0–1.4',d:'2026',x:['Chapters 2–7 · homework links · coach · teacher screen']}
];
function versionSheet(){
  openHint(`<h3>Version ${APP_VER}</h3>`+APP_CHANGES.map(c=>`<h4 style="margin:12px 0 4px">${c.v} <span class="sub" style="font-weight:400">· ${c.d}</span></h4><ul class="tips" style="margin:0">${c.x.map(t=>`<li>${t}</li>`).join('')}</ul>`).join(''));
}
document.addEventListener('click',e=>{if(e.target.closest('#verBtn')){e.stopPropagation();versionSheet()}},true);

/* ---- hidden teacher settings (tap the faint dot left of © Thomas Mathew) ---- */""")
R("""<button class="secret" id="secret" aria-label="Teacher settings">·</button>© Thomas Mathew</footer>`;""",
  """<button class="secret" id="secret" aria-label="Teacher settings">·</button>© Thomas Mathew · <button class="link" id="verBtn" style="font-size:inherit;padding:0" aria-label="Version ${APP_VER}: what changed">v${APP_VER}</button></footer>`;""")
open(OUT,'w',encoding='utf-8').write(s)
print('version ok')
