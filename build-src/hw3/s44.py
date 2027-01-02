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
const APP_VER='1.5.1';
// one short line (about 40 characters) per 1.x version, newest first; small 1.x.y fixes get no line
const APP_CHANGES=[
  ['1.5','Ch 8–10, new games, try-outs, tidier UI'],
  ['1.0–1.4','Ch 2–7, homework, coach, teacher screen']
];
function versionSheet(){
  openHint(`<h3>Version ${APP_VER}</h3><table class="pt" style="text-align:left">${APP_CHANGES.map(([v,t])=>`<tr><th style="white-space:nowrap">${v}</th><td>${t}</td></tr>`).join('')}</table>`);
}
document.addEventListener('click',e=>{if(e.target.closest('#verBtn')){e.stopPropagation();versionSheet()}},true);

/* ---- hidden teacher settings (tap the faint dot left of © Thomas Mathew) ---- */""")
R("""<button class="secret" id="secret" aria-label="Teacher settings">·</button>© Thomas Mathew</footer>`;""",
  """<button class="secret" id="secret" aria-label="Teacher settings">·</button>© Thomas Mathew · <button class="link" id="verBtn" style="font-size:inherit;padding:0" aria-label="Version ${APP_VER}: what changed">v${APP_VER}</button></footer>`;""")
open(OUT,'w',encoding='utf-8').write(s)
print('version ok')
