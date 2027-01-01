import asyncio,json
from playwright.async_api import async_playwright
# independently typed (standard NT / Duff p.91-95)
EXP={
 'ῥυομαι':{'pres':'ῥυομαι ῥυῃ ῥυεται ῥυομεθα ῥυεσθε ῥυονται','fut':'ῥυσομαι ῥυσῃ ῥυσεται ῥυσομεθα ῥυσεσθε ῥυσονται','impf':'ἐρυομην ἐρυου ἐρυετο ἐρυομεθα ἐρυεσθε ἐρυοντο','aor':'ἐρυσαμην ἐρυσω ἐρυσατο ἐρυσαμεθα ἐρυσασθε ἐρυσαντο',
   'om':'ῥυου ῥυεσθε ῥυεσθαι ῥυομενος ῥυομενοι ῥυσαι ῥυσασθε ῥυσασθαι ῥυσαμενος ῥυσαμενοι'},
 'ἀρνεομαι':{'pres':'ἀρνουμαι ἀρνῃ ἀρνειται ἀρνουμεθα ἀρνεισθε ἀρνουνται','fut':'ἀρνησομαι ἀρνησῃ ἀρνησεται ἀρνησομεθα ἀρνησεσθε ἀρνησονται','impf':'ἠρνουμην ἠρνου ἠρνειτο ἠρνουμεθα ἠρνεισθε ἠρνουντο','aor':'ἠρνησαμην ἠρνησω ἠρνησατο ἠρνησαμεθα ἠρνησασθε ἠρνησαντο',
   'om':'ἀρνου ἀρνεισθε ἀρνεισθαι ἀρνουμενος ἀρνουμενοι ἀρνησαι ἀρνησασθε ἀρνησασθαι ἀρνησαμενος ἀρνησαμενοι'},
 'ἐρχομαι':{'pres':'ἐρχομαι ἐρχῃ ἐρχεται ἐρχομεθα ἐρχεσθε ἐρχονται','impf':'ἠρχομην ἠρχου ἠρχετο ἠρχομεθα ἠρχεσθε ἠρχοντο','om':'ἐρχου ἐρχεσθε ἐρχεσθαι ἐρχομενος ἐρχομενοι'},
 'προσευχομαι':{'fut':'προσευξομαι','impf':'προσηυχομην','aor':'προσηυξαμην'},
 'ἁπτομαι':{'fut':'ἁψομαι','impf':'ἡπτομην','aor':'ἡψαμην'},
 'ἀρχομαι':{'fut':'ἀρξομαι','impf':'ἠρχομην','aor':'ἠρξαμην'},
 'δεχομαι':{'fut':'δεξομαι','impf':'ἐδεχομην','aor':'ἐδεξαμην'},
 'ἀσπαζομαι':{'fut':'ἀσπασομαι','impf':'ἠσπαζομην','aor':'ἠσπασαμην'},
 'ἐργαζομαι':{'fut':'ἐργασομαι','impf':'ἠργαζομην','aor':'ἠργασαμην'},
 'εὐαγγελιζομαι':{'fut':'εὐαγγελισομαι','impf':'εὐηγγελιζομην','aor':'εὐηγγελισαμην'},
 'λογιζομαι':{'fut':'λογισομαι','impf':'ἐλογιζομην','aor':'ἐλογισαμην'},
 'προσκαλεομαι':{'pres':'προσκαλουμαι','fut':'προσκαλεσομαι','impf':'προσεκαλουμην','aor':'προσεκαλεσαμην'},
 'ἀπερχομαι':{'impf':'ἀπηρχομην'},'διερχομαι':{'impf':'διηρχομην'},'εἰσερχομαι':{'impf':'εἰσηρχομην'},'ἐξερχομαι':{'impf':'ἐξηρχομην'},
 'παρερχομαι':{'impf':'παρηρχομην'},'προσερχομαι':{'impf':'προσηρχομην'},'συνερχομαι':{'impf':'συνηρχομην'},
}
NOUN={'προφητης':'προφητης προφητην προφητου προφητῃ προφηται προφητας προφητων προφηταις','Ἰουδας':'Ἰουδας Ἰουδαν Ἰουδα Ἰουδᾳ','Ἠλιας':'Ἠλιας Ἠλιαν Ἠλιου Ἠλιᾳ',
      'ὁδος':'ὁδος ὁδον ὁδου ὁδῳ ὁδοι ὁδους ὁδων ὁδοις','Ἰωαννης':'Ἰωαννης Ἰωαννην Ἰωαννου Ἰωαννῃ'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto('file:///home/claude/app-ad-test.html'); await pg.wait_for_timeout(300)
        got=await pg.evaluate("""(()=>{ST.chs=[8];const o={};for(const v of VERBS.filter(isDep)){o[v.lex]={};for(const t of ['pres','fut','impf','aor'])if(t==='pres'||v[t])o[v.lex][t]=[0,1,2,3,4,5].map(i=>verbForm(v,i,t)).join(' ');
          const F=moodForms(v),g=(m,t,n)=>{const f=F.find(x=>x.mood===m&&x.tid===t&&x.n===n);return f?f.form:null};
          o[v.lex].om=[g('impv','pres',0),g('impv','pres',1),g('inf','pres',null),g('ptc','pres',0),g('ptc','pres',1),g('impv','aor',0),g('impv','aor',1),g('inf','aor',null),g('ptc','aor',0),g('ptc','aor',1)].filter(Boolean).join(' ');
          o[v.lex].tenses=tensesOf(v).map(t=>t.label).join(' | ');o[v.lex].parse=fullVerbParse(tensesOf(v)[0],2)}
          const n={};for(const l of ['προφητης','Ἰουδας','Ἠλιας','ὁδος','Ἰωαννης']){const x=NBY[l];n[l]=nums(x).flatMap(num=>[0,3,1,2].map(c=>nform(x,c,num))).join(' ')+' | '+x.g}
          return {o,n,eimi:EIMI8}})()""")
        bad=0
        for lex,e in EXP.items():
            for t,forms in e.items():
                g=got['o'][lex].get(t,'')
                ok=g==forms if len(forms.split())>1 else g.split()[0]==forms if g else False
                if not ok: bad+=1; print('MISMATCH',lex,t,'\n  app :',g,'\n  want:',forms)
        for l,f in NOUN.items():
            g=got['n'][l].split(' | ')[0]
            if g!=f: bad+=1; print('NOUN MISMATCH',l,g,'want',f)
        # ἐρχομαι group must have no future/aorist
        for lex in ['ἐρχομαι','ἀπερχομαι','εἰσερχομαι']:
            if 'fut' in got['o'][lex] or 'aor' in got['o'][lex]: bad+=1; print('HAS FUT/AOR',lex)
        print('labels:',got['o']['ῥυομαι']['tenses']); print('parse:',got['o']['ῥυομαι']['parse'])
        print('genders:',{l:got['n'][l].split(' | ')[1] for l in NOUN})
        print('εἰμι:',got['eimi']['fut']['forms'],got['eimi']['impf']['forms'])
        print('MISMATCHES:',bad); await b.close()
asyncio.run(main())
