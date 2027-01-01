# Builds the release index.html: puts the explainer pages into the app (VIDS).
import json,sys
src,out=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
v={k:open(f'/home/claude/explainer/{f}',encoding='utf-8').read() for k,f in [('setup','setup.html'),('tour','how-to-use.html'),('homework','homework.html')]}
js=json.dumps(v,ensure_ascii=False).replace('<','\\u003c')
assert s.count('/*@VIDS@*/{}')==1
open(out,'w',encoding='utf-8').write(s.replace('/*@VIDS@*/{}',js))
print('built',out,len(js)//1024,'KB of video pages')
