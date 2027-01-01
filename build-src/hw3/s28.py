# 28. The phone's Back button: one step back everywhere; on the front page, "press Back again to close"
s=open(OUT,encoding='utf-8').read()
def repF(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
# closing a video with ✕ goes back in history itself: that pop is not a Back press
repF("  if(!quiet&&history.state&&history.state.gkvid){try{history.back()}catch(e){}}","  if(!quiet&&history.state&&history.state.gkvid){IGNORE_POP=true;try{history.back()}catch(e){IGNORE_POP=false}}")
repF("addEventListener('popstate',()=>{if(document.getElementById('vidov'))closeVideo(true),(!SES&&(VID_BACK||home)())});",
"""/* ---- the phone's Back button ----
   One extra history entry (the "guard") is kept under the app, so Back comes here instead of closing the app.
   Back = one step back. On the front page, the first Back shows a note; a second Back within 2 s closes the app. */
let IGNORE_POP=false,BACK_ARMED=false,BACK_T=null;
function backGuard(){if(DEMO)return;try{if(!(history.state&&(history.state.gkg||history.state.gkvid)))history.pushState({gkg:1},'')}catch(e){}}
function onBack(){
  // 1. a video, a pop-up or a help page
  if(document.getElementById('vidov')){closeVideo(true);if(!SES)(VID_BACK||home)();return}
  const ms=[...document.querySelectorAll('.modal')],m=ms[ms.length-1];
  if(m){m.click();if(document.body.contains(m))m.remove();return}
  // 2. the teacher screen
  if(ST.tab==='teacher'&&document.body.classList.contains('tview')){
    if(typeof TU!=='undefined'&&TU.vid!=null){TA.tvidx();return}
    if(typeof TU!=='undefined'&&TU.help){TA.thelp();return}
    if(typeof TU!=='undefined'&&TU.side){TA.cclose();return}
    if(typeof TU!=='undefined'&&TU.rsel){TA.rclose();return}
    TA.tback();return}
  // 3. a game, a score card, the homework, flashcards, game choices… : the screen's own ← (it asks before leaving a test)
  const bk=document.getElementById('back');
  if(SES||bk){if(bk)bk.click();else leaveSession();return}
  // 4. another tab → the Practise tab
  if(ST.tab&&ST.tab!=='practise'){ST.tab='practise';save('gk-settings',ST);home();return}
  // 5. the front page
  return 'front';
}
addEventListener('popstate',()=>{
  if(DEMO)return;
  if(IGNORE_POP){IGNORE_POP=false;return}
  if(BACK_ARMED){return}                       // second Back within 2 s: let the app close
  let r;try{r=onBack()}catch(e){logErr(e,'back');r=null}
  if(r==='front'){
    BACK_ARMED=true;toast('Press Back again to close the app');
    clearTimeout(BACK_T);BACK_T=setTimeout(()=>{BACK_ARMED=false;backGuard()},2000);
    return;                                    // no guard now: the next Back leaves
  }
  backGuard();
});
setTimeout(backGuard,0);
document.addEventListener('click',()=>{if(!BACK_ARMED)backGuard()},true);""")
open(OUT,'w',encoding='utf-8').write(s)
print('back button ok')
