# 35. Help pages (the ? in each game): a page for Which Article?, and chapter notes shown only once that chapter is chosen
s=open(OUT,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('s35 COUNT %d (want %d): %s'%(c,n,a[:90]))
    s=s.replace(a,b)

R("""function helpHtml(id){const h=HELP[id]||HELP.home;return `<h3>❓ ${h.t}</h3><div class="help">${h.b}</div>`""",
  """// extra help for later chapters: [chapter, html] — shown only when that chapter's grammar has been chosen
const HELP_X={
  verbs:[[8,`<p><b>Chapter 8 — deponent verbs</b> have their own endings but mean the same as normal verbs:</p><table class="pt"><tr><td class="gk">-ομαι</td><td>I</td><td class="gk">-ομεθα</td><td>we</td></tr><tr><td class="gk">-ῃ</td><td>you (sg)</td><td class="gk">-εσθε</td><td>you (pl)</td></tr><tr><td class="gk">-εται</td><td>he / she / it</td><td class="gk">-ονται</td><td>they</td></tr></table><p class="sub">Imperfect -ομην, -ου, -ετο… · aorist -αμην, -ω, -ατο… · εἰμι also appears in the future (ἐσομαι) and imperfect (ἠμην).</p>`]],
  dials:[[6,`<p>From Chapter 6 verbs also have a <b>Tense</b> row: look for ἐ at the front and σ after the stem.</p>`],
    [8,`<p><b>Chapter 8:</b> verbs get a <b>Voice</b> row. Normal endings (-ω, -ον, -α) → <b>Active</b>; deponent endings (-ομαι, -ομην, -αμην) → <b>Middle (deponent)</b>.</p>`],
    [9,`<p><b>Chapter 9:</b> some forms are from <span class="gk">οὑτος</span> (this) or <span class="gk">ἐκεινος</span> (that). Parse them like nouns. Watch the forms without τ: οὑτος, αὑτη, οὑτοι, αὑται — and αὑτη (this) is not αὐτη (she).</p>`]],
  paradigm:[[8,`<p><b>Chapter 8:</b> tables for deponent verbs (like ῥυομαι), εἰμι’s future and imperfect (whole words), προφητης and ὁδος.</p>`],
    [9,`<p><b>Chapter 9:</b> the οὑτος, ἐγω and συ tables are built from whole words. Where Duff gives two forms (ἐμου or μου), either is right. ἑαυτον has no nominative row — “himself” can’t be the subject.</p>`]],
  attrpred:[[9,`<p><b>Chapter 9 — what the position means.</b> οὑτος, ἐκεινος and ὁλος stand outside the article but just mean this, that, whole: <span class="gk">οὑτος ὁ λογος</span> = this word. Only αὐτος changes with its position: <span class="gk">ὁ αὐτος λογος</span> = the same word; <span class="gk">αὐτος ὁ λογος</span> = the word itself.</p>`]],
  gender:[[8,`<p><b>Chapter 8 — watch out:</b> προφητης, μαθητης, Ἰουδας are masculine; ὁδος, ἐρημος, Αἰγυπτος are feminine.</p>`]],
  tense:[[8,`<p><b>Chapter 8:</b> deponent verbs use the same ἐ and σ: ῥυομαι · ῥυσομαι · ἐρυομην · ἐρυσαμην.</p>`]],
  tmachine:[[8,`<p><b>Chapter 8:</b> deponent verbs work the same way with their own endings: ῥυομαι → ῥυσομαι, ἐρυομην, ἐρυσαμην.</p>`]],
  moodspot:[[8,`<p><b>Chapter 8 — deponents:</b> <span class="gk">-ου, -εσθε, -σαι, -σασθε</span> → imperative · <span class="gk">-εσθαι, -σασθαι</span> → infinitive · <span class="gk">-ομενος, -σαμενος</span> → participle. For a deponent, <span class="gk">-σαι</span> is a command, not “to …”.</p>`]],
  sorter:[[8,`<p><b>Chapter 8:</b> προφητης-type nouns have -ης, -ην, -ου, -ῃ in the singular; Ἰουδας-type -ας, -αν, -α, -ᾳ.</p>`]],
  vocab:[[9,`<p><b>Chapter 9:</b> many new words are “timid” conjunctions (γαρ, δε, οὐν, μεν, τε…): they never come first in their clause.</p>`]]
};
const helpExtra=id=>(HELP_X[id]||[]).filter(([c])=>hasCh(c)).map(([,x])=>x).join('');
function helpHtml(id){const h=HELP[id]||HELP.home;return `<h3>❓ ${h.t}</h3><div class="help">${h.b}${HELP[id]?helpExtra(id):''}</div>`""")
R("""  attrpred:{t:'Attributive or Predicative?',""","""  article:{t:'Which Article?',b:`<p>A noun form appears with its article missing. Tap the article that goes with it.</p><ul><li>First decide the noun’s <b>gender</b> — from the word you learnt, not from the look of the ending.</li><li>Then the <b>case</b> and <b>number</b> from the ending.</li></ul>
    <p>Watch the Chapter 8 nouns: <span class="gk">ὁ προφητης</span> looks feminine but is masculine (<span class="gk">τον προφητην</span>); <span class="gk">ἡ ὁδος</span> looks masculine but is feminine (<span class="gk">της ὁδου</span>).</p><p class="sub">Some forms fit two articles (ἡμερας: της or τας). Either one counts.</p>`},
  attrpred:{t:'Attributive or Predicative?',""")

open(OUT,'w',encoding='utf-8').write(s)
print('help ok')
