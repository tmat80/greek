from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
BG='#f4eee2';FG='#1d1a16';RED='#b0502a'
def icon(size,scale=0.74,shift=0):
    S=size*4; im=Image.new('RGBA',(S,S),BG); d=ImageDraw.Draw(im); txt='ΑΩ'; fs=int(S*.5)
    f=ImageFont.truetype(F,fs)
    while d.textbbox((0,0),txt,font=f)[2]-d.textbbox((0,0),txt,font=f)[0]>S*scale: fs-=8; f=ImageFont.truetype(F,fs)
    b=d.textbbox((0,0),txt,font=f); w,h=b[2]-b[0],b[3]-b[1]
    gap=S*.07; lh=S*.035; total=h+gap+lh
    x=(S-w)/2-b[0]; y=(S-total)/2-b[1]+shift*S
    sh=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(sh).text((x+S*.012,y+S*.018),txt,font=f,fill=(0,0,0,90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(S*.012)))
    ImageDraw.Draw(im).text((x,y),txt,font=f,fill=FG)
    ly=y+b[3]+gap; lw=w*.42
    ImageDraw.Draw(im).rounded_rectangle(((S-lw)/2,ly,(S+lw)/2,ly+lh),radius=lh/2,fill=RED)
    return im.resize((size,size),Image.LANCZOS).convert('RGB')
icon(512).save('icon-512.png'); icon(192).save('icon-192.png'); icon(180).save('apple-touch-icon.png')
icon(512,scale=0.56).save('icon-maskable-512.png')   # maskable: keep inside the safe circle
cur=Image.open('/home/claude/greek/icon-512.png').convert('RGB')
sheet=Image.new('RGB',(960,420),'#e9e9ee'); d=ImageDraw.Draw(sheet)
L=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
for i,(lab,img,r) in enumerate([('Now',cur,50),('New',Image.open('icon-512.png'),50),('New, round phones',Image.open('icon-maskable-512.png'),110)]):
    t=img.resize((220,220),Image.LANCZOS); m=Image.new('L',(220,220),0); ImageDraw.Draw(m).rounded_rectangle((0,0,219,219),radius=r,fill=255)
    X=40+i*300; sheet.paste(t,(X+20,60),m); d.text((X+130,330),lab,font=L,fill='#222',anchor='mm')
sheet.save('icon-B-line.png')
