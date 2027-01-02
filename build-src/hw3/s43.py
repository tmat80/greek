# 43. More above the fold: quieter video link and lighter “Not now” on the homework screen, tighter score cards
#     (same look, less height; the WhatsApp picture is drawn separately and does not change), slimmer “Homework done” banner.
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s43 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)
# ---- homework screen
R("""      :`<p class="sub asname">Doing it as <b>${esc(ST.name)}</b> · <button class="link" id="chname">change</button></p>`)}
    <p class="sub">${h.p.some(p=>p.c==='all')?'All chapters are':`Chapter${hwChs.length>1?'s':''} ${hwChs.join(', ')} ${hwChs.length>1?'are':'is'}`} used for this homework. Your own chapter choice comes back afterwards.</p>
    ${!P.done?`<button class="${(ST.seen||{}).homework?'link':'btn wide'}" data-vid="homework" style="margin:4px 0 8px">▶ Watch how homework works (2 min)</button>`:''}""",
  """      :`<p class="sub asname">Doing it as <b>${esc(ST.name)}</b> · <button class="link" id="chname">change</button></p>`)}
    <p class="sub" style="margin-top:2px">${h.p.some(p=>p.c==='all')?'All chapters':`Chapter${hwChs.length>1?'s':''} ${hwChs.join(', ')}`} for this homework · your own choice comes back afterwards.</p>""")
R("""    <button class="btn ghost wide" id="hwlater" style="margin-top:8px">Not now</button>`;""",
  """    <button class="link" id="hwlater" style="display:block;margin:12px auto 0">Not now</button>
    ${!P.done?`<p class="center sub" style="margin:14px 0 0"><button class="link" data-vid="homework">${(ST.seen||{}).homework?'▶ How homework works (2 min)':'New to homework? ▶ Watch how it works (2 min)'}</button></p>`:''}`;""")
# ---- score cards and the banner
R("""/* chapter groups in option lists */""","""/* compact score cards (same look, less height) */
.scorecard{padding:12px 14px}
.sc-head{font-size:.7rem}
.sc-name{font-size:1.25rem;margin:4px 0 0}
.sc-game{font-size:.9rem}
.sc-score{font-size:2.5rem;line-height:1.1;margin:6px 0 0}
.sc-pct{font-size:1.05rem;display:inline-block}
.sc-pct+.sc-msg{display:inline-block;margin:0 0 6px 4px}.sc-pct+.sc-msg::before{content:'· ';color:var(--muted)}
.sc-msg{margin:2px 0 6px;font-size:1rem}
.sc-meta{font-size:.78rem}
.scorecard .sc-code{margin-top:8px;padding:6px 10px}.scorecard .sc-code span{display:inline;margin-right:8px;font-size:.62rem}.scorecard .sc-code b{font-size:1rem}
.hwlines{margin:6px 0 2px;font-size:.88rem}.hwlines div{padding-top:3px;margin-top:3px}
/* slimmer “Homework done” banner */
.hwdone{padding:9px 12px}.hwd-t{margin-bottom:6px}.hwd-t b{display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}
.hwdone .btn{padding-top:9px;padding-bottom:9px}
/* chapter groups in option lists */""")
open(OUT,'w',encoding='utf-8').write(s)
print('fold ok')
