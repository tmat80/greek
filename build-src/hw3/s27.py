# 27. Workflow continuity: leaving or finishing homework practice leads back to the homework, front card retake/resend
s=open(OUT,encoding='utf-8').read()
def repE(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
repE("let ON_HW=false,VID_BACK=null;","""let ON_HW=false,VID_BACK=null;
/* a session that belongs to the homework (a part, or practice started from the homework result) leads back to it */
const fromHw=()=>!!(SES&&SES.opt&&(SES.opt.hw||SES.opt.fromHw)&&ST.hw&&!ST.hwPreviewDemo);
function leaveSession(){const back=fromHw();home();if(back)homeworkScreen()}""")
repE("$('#back').onclick=()=>{if(SES.mode==='test'&&!SES.sprint)askConfirm('Leave the test?','Your score so far will be lost.','Leave test','Keep going',home);else home()};",
     "$('#back').onclick=()=>{if(SES.mode==='test'&&!SES.sprint)askConfirm('Leave the test?',SES.opt&&SES.opt.hw?'Your score for this part so far will be lost. You can start the part again from your homework.':'Your score so far will be lost.','Leave test','Keep going',leaveSession);else leaveSession()};")
repE("start('retry',{forceLearn:1,list:HW_MISSQ.map(m=>m.q)}),","start('retry',{forceLearn:1,fromHw:1,list:HW_MISSQ.map(m=>m.q)}),")
repE("  ${modeTip(pct)}","  ${fromHw()?'<button class=\"btn primary wide\" id=\"hwback\" style=\"margin-bottom:10px\">📝 Back to my homework</button>':''}\n  ${modeTip(pct)}")
repE("  if($('#retry'))$('#retry').onclick=()=>retryMistakes(mq);","  if($('#retry'))$('#retry').onclick=()=>retryMistakes(mq);\n  if($('#hwback'))$('#hwback').onclick=()=>{home();homeworkScreen()};")
repE("  if($('#hwresend'))$('#hwresend').onclick=()=>shareText(ST.hwP.last.text,$('#hwbmsg'));\n  if($('#hwagain'))$('#hwagain').onclick=hwRetake;",
     "  if($('#hwresend'))$('#hwresend').onclick=()=>{ST.hwP.last.sent=1;save('gk-settings',ST);shareText(ST.hwP.last.text,$('#hwbmsg'))};\n  if($('#hwagain'))$('#hwagain').onclick=()=>hwSendFirst(hwRetake,'retake');")
open(OUT,'w',encoding='utf-8').write(s)
print('continuity ok')
s=open(OUT,encoding='utf-8').read()
repE("function retryMistakes(list){start('retry',{forceLearn:1,list:list.map(m=>m.q)})}","function retryMistakes(list){start('retry',{forceLearn:1,fromHw:fromHw()?1:undefined,list:list.map(m=>m.q)})}")
open(OUT,'w',encoding='utf-8').write(s)
