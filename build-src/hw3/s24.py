# 24. Closing a video goes back to the screen it was opened from (the homework screen), not always to home
s=open(OUT,encoding='utf-8').read()
def repB(a,b):
    global s
    if a not in s: raise SystemExit('NOT FOUND: '+a[:100])
    s=s.replace(a,b,1)
repB("function home(){\n","let ON_HW=false,VID_BACK=null;\nfunction home(){\n  ON_HW=false;\n")
repB("function homeworkScreen(){\n","function homeworkScreen(){\n  ON_HW=true;\n")
repB("function hwFinalCard(){\n","function hwFinalCard(){\n  ON_HW=false;\n")
repB("function hwPartDone(){","function hwPartDone(){ON_HW=false;")
repB("  closeVideo(true);\n  const theme=","  closeVideo(true);VID_BACK=ON_HW&&ST.hw?homeworkScreen:null;\n  const theme=")
repB("  if(!SES&&!quiet)home();\n}","  if(!SES&&!quiet)(VID_BACK||home)();\n}")
repB("closeVideo(true),(!SES&&home())","closeVideo(true),(!SES&&(VID_BACK||home)())")
open(OUT,'w',encoding='utf-8').write(s)
print('video back ok')
