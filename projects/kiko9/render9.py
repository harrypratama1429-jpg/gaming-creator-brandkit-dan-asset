import sys, math, subprocess, numpy as np, os
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko'); sys.path.insert(0,S+'kiko4')
import render as R
import render3 as B
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30; D=S+'kiko9/'; Z=S+'kiko6/zip/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0); GRN=(40,220,120)
def sq(p):
    im=Image.open(p).convert('RGB'); s=min(im.size); return im.crop((0,0,s,s))
P2=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.14 (1).jpeg'); P3=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.15.jpeg')
_p1=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.14.jpeg').convert('RGB').crop((40,260,1130,1000))
P1=Image.new('RGB',(1090,1090),(255,255,255)); P1.paste(_p1,(0,(1090-740)//2))
THUMB=P2.resize((112,112),Image.LANCZOS)
NF3=len(os.listdir(D+'f3'))
def g3(t): return np.asarray(Image.open(D+'f3/%04d.jpg'%min(NF3,max(1,int(t*FPS)+1))).convert('RGB'))
# c3 offset: f3 starts at c3 28s
SEG=[(0,3,'G',10.0),(3,5.6,'P',1),(5.6,8.2,'P',2),(8.2,10.8,'P',3),(10.8,14,'G',3.0),(14,18,'END',0)]
DUR=18.0; NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
ITEMS=["SARUNG JEMPOL","POUCH BIAR GAK ILANG","LOGO CROWN AP"]
def check(d,x,y,s,on,col):
    d.rounded_rectangle((x,y,x+s,y+s),10,outline=col,width=5,fill=(8,15,32,200))
    if on: d.line([(x+s*0.2,y+s*0.52),(x+s*0.42,y+s*0.75),(x+s*0.82,y+s*0.25)],fill=GRN,width=9)
def checklist(frame,n,tl):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); f=R.BEBAS(62)
    for i,txt in enumerate(ITEMS):
        y=1150+i*90; on=i<n or (i==n-1)
        cur=(i==n-1); col=YEL if cur else (CYAN if i<n else (120,130,150))
        a=255 if i<n else 110
        check(d,250,y,62,i<n and not (cur and tl<0.35),col)
        d.text((340,y+4),txt,font=f,fill=(WHITE if i<n else (150,160,180))+(a,))
    frame.alpha_composite(lay)
def chip(frame,t,y=1640):
    p=R.ease(t/0.4); f1=R.BEBAS(54); f2=R.POPB(30); w,h=780,136; x=int(W/2-w/2+(1-p)*-W)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=(8,15,32,235),outline=CYAN,width=4)
    lay.paste(THUMB,(x+12,y+12)); d.rounded_rectangle((x+12,y+12,x+124,y+124),14,outline=YEL,width=3)
    d.text((x+146,y+16),"SARUNG JEMPOL AP KING",font=f1,fill=WHITE); d.text((x+148,y+82),"Cek keranjang kuning",font=f2,fill=YEL)
    ax=x+148+f2.getlength("Cek keranjang kuning")+18; ay=y+90+int(5*math.sin(t*7))
    d.polygon([(ax,ay),(ax+30,ay),(ax+15,ay+24)],fill=YEL); frame.alpha_composite(lay)
def flash(frame,k):
    a=np.array(frame); return Image.fromarray(np.clip(a.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')
def render(fi):
    t=fi/FPS; frame=B.bg(t)
    a,b,k,s0=[s for s in SEG if s[0]<=t<s[1]][0]; tl=t-a
    if k=='G':
        z=1.0+(0.10*(1-tl/0.3) if (tl<0.3 and a>0) else 0)
        B.place(frame,g3(s0+tl),z)
        if a==0:
            R.kicker(frame,"SEBELUM PUSH RANK",y=300)
            R.headline(frame,tl-0.1,[[("GEAR ",WHITE),("CHECK",CYAN)]],y0=372,size=150)
        else:
            R.headline(frame,tl,[[("SIAP ",WHITE),("PUSH RANK",CYAN)]],y0=300,size=120)
            p=R.ease((tl-0.5)/0.3)
            if p>0:
                lay,pos=R.text_layer([("RATE GEAR GUE ",WHITE),("1-10",YEL),("?",WHITE)],R.BEBAS(84),W/2,420,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
        chip(frame,t,y=1352)
    elif k=='P':
        img={1:P2,2:P3,3:P1}[s0]
        R.product(frame,img,tl,b-a,box=(170,330,740),z0=1.0,z1=1.08)
        if tl<0.2: frame=flash(frame,1-tl/0.2)
        R.headline(frame,tl,[[(f"0{s0}/03",YEL)]],y0=230,size=80)
        checklist(frame,s0,tl)
        if s0==3:
            lay,pos=R.text_layer([("2 sarung + ",WHITE),("pouch carbon",CYAN)],R.POPB(36),W/2,1440,alpha=R.ease((tl-0.4)/0.3)); frame.alpha_composite(lay,pos)
    else:
        R.headline(frame,tl,[[("RATE 1-10",YEL)],[("DI ",WHITE),("KOMEN",CYAN)]],y0=230,size=110)
        if tl>0.2:
            box=(225,560,630)
            if tl<2.0: R.product(frame,P2,tl,2.0,box=box,z0=1.0,z1=1.08)
            else: R.product(frame,P1,tl-2.0,2.0,box=box,z0=1.0,z1=1.06)
            if 2.0<=tl<2.25: frame=flash(frame,1-(tl-2.0)/0.25)
        p=R.ease((tl-0.5)/0.35)
        if p>0:
            f1=R.BEBAS(84); txt="SARUNG JEMPOL AP KING"; tw=f1.getlength(txt)+70
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay); x=W/2-tw/2+(1-p)*-300; y=1252
            ld.rounded_rectangle((x,y,x+tw,y+108),22,fill=(36,85,255,int(240*p)),outline=CYAN+(int(255*p),),width=5)
            ld.text((x+tw/2,y+57),txt,font=f1,fill=WHITE+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
        p=R.ease((tl-0.9)/0.3)
        if p>0:
            lay,pos=R.text_layer([("+ Bonus ",WHITE),("pouch carbon",CYAN)],R.POPB(40),W/2,1366,alpha=p); frame.alpha_composite(lay,pos)
        p=R.ease((tl-1.3)/0.3)
        if p>0:
            lay,pos=R.text_layer([("CEK ",WHITE),("KERANJANG KUNING",YEL)],R.BEBAS(84),W/2,1425,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
            bob=int(10*math.sin(tl*7)); cx=W/2+395; y=1443+bob
            ImageDraw.Draw(frame).polygon([(cx-30,y),(cx+30,y),(cx,y+40)],fill=YEL+(int(255*p),))
    R.chrome(frame,t)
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
