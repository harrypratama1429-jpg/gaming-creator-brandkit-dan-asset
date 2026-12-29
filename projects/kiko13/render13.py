import sys, math, subprocess, numpy as np, os
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko'); sys.path.insert(0,S+'kiko4')
import render as R
import render3 as B
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS=1080,1920,30; D=S+'kiko13/'; Z=S+'kiko6/zip/'
CYAN,WHITE,NAVY,BLUE=R.CYAN,R.WHITE,R.NAVY,R.BLUE; YEL=(255,214,0); RED=(255,70,90); ORG=(255,150,30); GRN=(40,220,120)
def sq(p):
    im=Image.open(p).convert('RGB'); s=min(im.size); return im.crop((0,0,s,s))
THUMB=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.14 (1).jpeg').resize((112,112),Image.LANCZOS)
FG=S+'kiko10/fg/'; NFG=len(os.listdir(FG))
def gf(t): return np.asarray(Image.open(FG+'%04d.jpg'%min(NFG,max(1,int(t*FPS)+1))).convert('RGB'))
SEG=[(0,3,'HOOK',54.0),(3,7,'TR',0),(7,10.3,'F',1),(10.3,13.4,'F',2),(13.4,16.5,'F',3),(16.5,21,'CTA',16.0)]
DUR=21.0; NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
FACTS={1:("01","HAMPIR ",("7 TAHUN",YEL)," DI ONIC","gabung ONIC sejak Januari 2020"),
       2:("02","SEMPAT ",("BANTAH",RED)," RUMOR","katanya cuma mau istirahat dari ONIC"),
       3:("03","RRQ ",("ROMBAK",ORG)," ROSTER","3 season gagal playoff (S16-S18)")}
def lay(): 
    l=Image.new('RGBA',(W,H),(0,0,0,0)); return l,ImageDraw.Draw(l)
def wm(frame,ad=False):
    d=ImageDraw.Draw(frame); d.text((48,120),"KIKO SATORU.",font=R.RAJ(40),fill=WHITE)
    if ad:
        d.rounded_rectangle((48,172,300,214),10,fill=(255,255,255,40),outline=CYAN,width=2); d.text((62,176),"IKLAN · AFFILIATE",font=R.POPB(24),fill=CYAN)
    else:
        d.rounded_rectangle((48,172,262,214),10,fill=(8,15,32,230),outline=YEL,width=2); d.text((62,176),"MLBB NEWS",font=R.POPB(24),fill=YEL)
def tag(frame,t):
    # live 'BREAKING' tag with blinking dot
    l,d=lay(); f=R.RAJ(40); txt="TRANSFER UPDATE · MPL ID S19"; tw=f.getlength(txt)
    x=W/2-tw/2-30; y=292
    d.rounded_rectangle((x-20,y-8,x+tw+50,y+52),12,fill=(200,30,50,235))
    if int(t*3)%2==0: d.ellipse((x-4,y+14,x+18,y+36),fill=WHITE)
    d.text((x+30,y-4),txt,font=f,fill=WHITE); frame.alpha_composite(l)
def stamp(frame,tl,txt,col,cx,cy,size=150,rot=-8):
    p=R.ease(tl/0.18)
    if p<=0: return
    f=R.BEBAS(size); tw=f.getlength(txt)
    l=Image.new('RGBA',(int(tw+80),size+40),(0,0,0,0)); d=ImageDraw.Draw(l)
    d.rounded_rectangle((6,6,tw+74,size+34),16,outline=col,width=10)
    d.text((40,18),txt,font=f,fill=col)
    sc=1+1.2*(1-p); l=l.resize((int(l.width*sc),int(l.height*sc))).rotate(rot,expand=True,resample=Image.BICUBIC)
    a=np.array(l); a[...,3]=(a[...,3]*p).astype(np.uint8); l=Image.fromarray(a)
    frame.alpha_composite(l,(int(cx-l.width/2),int(cy-l.height/2)))
def teambox(d,x,y,w,h,name,col,p):
    d.rounded_rectangle((x,y,x+w,y+h),28,fill=(8,15,32,int(235*p)),outline=col+(int(255*p),),width=6)
    f=R.BEBAS(110 if len(name)<5 else 84); d.text((x+w/2,y+h/2+6),name,font=f,fill=col+(int(255*p),),anchor='mm')
def chip(frame,t,y=1600):
    p=R.ease(t/0.4); f1=R.BEBAS(54); f2=R.POPB(30); w,h=780,136; x=int(W/2-w/2+(1-p)*-W)
    l,d=lay()
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=(8,15,32,235),outline=CYAN,width=4)
    l.paste(THUMB,(x+12,y+12)); d.rounded_rectangle((x+12,y+12,x+124,y+124),14,outline=YEL,width=3)
    d.text((x+146,y+16),"SARUNG JEMPOL AP KING",font=f1,fill=WHITE); d.text((x+148,y+82),"Cek keranjang kuning",font=f2,fill=YEL)
    ax=x+148+f2.getlength("Cek keranjang kuning")+18; ay=y+90+int(5*math.sin(t*7))
    d.polygon([(ax,ay),(ax+30,ay),(ax+15,ay+24)],fill=YEL); frame.alpha_composite(l)
def render(fi):
    t=fi/FPS; frame=B.bg(t)
    a,b,k,s0=[s for s in SEG if s[0]<=t<s[1]][0]; tl=t-a; ad=False
    if k=='HOOK':
        B.place(frame,gf(s0+tl),1.0+0.04*tl/3)
        tag(frame,t)
        R.headline(frame,tl-0.05,[[("KIBOY ",WHITE),("KE RRQ?!",ORG)]],y0=372,size=150)
        stamp(frame,tl-1.2,"RESMI",GRN,W/2,1440,size=170)
    elif k=='TR':
        R.headline(frame,tl,[[("ROAMER ",WHITE),("PINDAH TIM",CYAN)]],y0=420,size=110)
        l,d=lay(); p1=R.ease((tl-0.2)/0.3); p2=R.ease((tl-0.9)/0.3)
        if p1>0: teambox(d,90-int(200*(1-p1)),760,380,240,"ONIC",YEL,p1)
        if p2>0: teambox(d,610+int(200*(1-p2)),760,380,240,"RRQ HOSHI",ORG,p2)
        pa=R.ease((tl-0.6)/0.4)
        if pa>0:
            x0=480; x1=480+int(120*pa); yy=880
            d.line((x0,yy,x1,yy),fill=WHITE,width=14); d.polygon([(x1,yy-28),(x1+34,yy),(x1,yy+28)],fill=WHITE)
        frame.alpha_composite(l)
        p=R.ease((tl-1.4)/0.3)
        if p>0:
            lay2,pos=R.text_layer([("KIBOY",WHITE)],R.BEBAS(190),W/2,1080,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay2,pos)
        R.sub(frame,tl-1.9,"Diumumkan Rabu malam, 16 Des 2026",y=1340,size=42)
        p=R.ease((tl-2.4)/0.3)
        if p>0:
            lay2,pos=R.text_layer([("roster pertama RRQ buat ",WHITE),("MPL ID S19",CYAN)],R.POPB(40),W/2,1450,alpha=p); frame.alpha_composite(lay2,pos)
    elif k=='F':
        n,a1,b1,c1,sub=FACTS[s0]
        B.place(frame,gf({1:7.0,2:18.0,3:25.0}[s0]+tl),1.0+0.04*tl/3)
        p=R.ease(tl/0.25)
        lay2,pos=R.text_layer([(n,YEL)],R.BEBAS(220),W/2,330,alpha=p); frame.alpha_composite(lay2,pos)
        R.headline(frame,tl-0.15,[[(a1,WHITE),b1,(c1,WHITE)]],y0=1345,size=118)
        R.sub(frame,tl-0.5,sub,y=1515,size=42)
        # progress dots
        d=ImageDraw.Draw(frame)
        for i in range(3):
            cx=W/2+(i-1)*60; on=i<s0
            d.ellipse((cx-14,1665-14,cx+14,1665+14),fill=(YEL if on else (90,100,130)))
    else:
        B.place(frame,gf(s0+tl),1.0)
        R.headline(frame,tl,[[("RRQ LOLOS",WHITE)],[("PLAYOFF ",WHITE),("S19?",ORG)]],y0=240,size=118)
        p=R.ease((tl-0.4)/0.3)
        if p>0:
            lay2,pos=R.text_layer([("KOMEN ",WHITE),("YA",GRN),(" / ",WHITE),("NGGAK",RED)],R.BEBAS(110),W/2,1410,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay2,pos)
        if tl>1.6:
            ad=True; chip(frame,tl-1.6,y=1560)
        d=ImageDraw.Draw(frame)
        d.text((W/2,1760),"Sumber: IG Team RRQ · Tribunnews · Harian Terbit",font=R.POP(24),fill=(170,180,200),anchor='mm')
    wm(frame,ad)
    out=np.array(frame.convert('RGB'))
    for s in CUTS:
        dt=t-s
        if -0.08<=dt<0.1: out=R.glitch(out,1-abs(dt)/0.1,fi)
        if 0<=dt<0.06: out=np.clip(out.astype(int)+int(100*(1-dt/0.06)),0,255).astype(np.uint8)
        if 0<=dt<0.3:
            k_=1-dt/0.3; out=np.roll(out,(int(R.rng.integers(-12,13)*k_),int(R.rng.integers(-12,13)*k_)),(0,1))
    return out
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[2:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
