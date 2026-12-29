import sys, math, subprocess, numpy as np
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko'); sys.path.insert(0,S+'kiko4')
import render as R
import render3 as B
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30; D=S+'kiko12/'; Z=S+'kiko6/zip/'; K7=S+'kiko7/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0); RED=(255,70,90)
def sq(p):
    im=Image.open(p).convert('RGB'); s=min(im.size); return im.crop((0,0,s,s))
P2=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.14 (1).jpeg'); P3=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.15.jpeg')
_p1=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.14.jpeg').convert('RGB').crop((40,260,1130,1000))
P1=Image.new('RGB',(1090,1090),(255,255,255)); P1.paste(_p1,(0,(1090-740)//2))
THUMB=P2.resize((112,112),Image.LANCZOS)
SEG=[(0,3.2,'G',42.0),(3.2,6.2,'v1b',1.0),(6.2,8.8,'P',3),(8.8,11.4,'P',2),(11.4,13.8,'G',12.0),(13.8,18.5,'END',0)]
DUR=18.5; NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
import os
FG=S+'kiko10/fg/'; NFG=len(os.listdir(FG))
def gf(t): return np.asarray(Image.open(FG+'%04d.jpg'%min(NFG,max(1,int(t*FPS)+1))).convert('RGB'))
g=np.zeros((H,W,4),np.uint8); g[...,:3]=NAVY
top=np.clip(1-np.arange(H)/640,0,1); bot=np.clip((np.arange(H)-1300)/260,0,1)
g[...,3]=(np.maximum(top,bot)[:,None]*225).astype(np.uint8); GRAD=Image.fromarray(g,'RGBA')
def chip(frame,t,y=1352):
    p=R.ease(t/0.4); pulse=1+0.04*max(0,math.sin((t%4.0)/4.0*math.pi*2))
    f1=R.BEBAS(54); f2=R.POPB(30); w=int(780*pulse); h=int(136*pulse); x=int(W/2-w/2+(1-p)*-W)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=(8,15,32,235),outline=CYAN,width=4)
    lay.paste(THUMB,(x+12,y+12)); d.rounded_rectangle((x+12,y+12,x+124,y+124),14,outline=YEL,width=3)
    d.text((x+146,y+16),"SARUNG JEMPOL AP KING",font=f1,fill=WHITE)
    d.text((x+148,y+82),"Cek keranjang kuning",font=f2,fill=YEL)
    ax=x+148+f2.getlength("Cek keranjang kuning")+18; ay=y+90+int(5*math.sin(t*7))
    d.polygon([(ax,ay),(ax+30,ay),(ax+15,ay+24)],fill=YEL); frame.alpha_composite(lay)
def badge(frame,n,tl,col):
    p=R.ease(tl/0.25); 
    if p<=0: return
    r=int(78*(1+0.4*(1-p))); cx,cy=W-150,1000
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col+(int(240*p),),outline=WHITE+(int(255*p),),width=6)
    d.text((cx,cy+6),str(n),font=R.BEBAS(int(r*1.6)),fill=NAVY+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
def ailabel(frame):
    d=ImageDraw.Draw(frame); f=R.POPB(22); txt="VISUAL AI · ILUSTRASI"; tw=f.getlength(txt)
    d.rounded_rectangle((48,224,48+tw+28,258),17,fill=YEL+(230,)); d.text((62,228),txt,font=f,fill=NAVY)
def flash(frame,k):
    a=np.array(frame); return Image.fromarray(np.clip(a.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')

def render(fi):
    t=fi/FPS
    a,b,clip,s0=[s for s in SEG if s[0]<=t<s[1]][0]; tl=t-a
    if clip=='G':
        frame=B.bg(t); z=1.0+(0.10*(1-tl/0.3) if (tl<0.3 and a>0) else 0)
        B.place(frame,gf(s0+tl),z)
        if a==0:
            R.kicker(frame,"POV: LO MAIN MM",y=290)
            R.headline(frame,tl-0.1,[[("TEAMFIGHT ",WHITE),("PENENTU",YEL)]],y0=362,size=112)
            p=R.ease((tl-0.8)/0.3)
            if p>0:
                lay,pos=R.text_layer([("jempol mulai ",WHITE),("keringetan...",CYAN)],R.POPB(44),W/2,500,alpha=p); frame.alpha_composite(lay,pos)
        else:
            R.headline(frame,tl,[[("PERNAH ",WHITE),("NGALAMIN?",YEL)]],y0=300,size=110)
            p=R.ease((tl-0.4)/0.3)
            if p>0:
                lay,pos=R.text_layer([("KOMEN ",WHITE),("\"PERNAH\"",CYAN)],R.BEBAS(88),W/2,420,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
        chip(frame,t)
    elif clip in('v1','v1b'):
        i=min(300,int((s0+tl)*FPS)+1); frame=Image.open(K7+f'{clip[:2]}/%04d.jpg'%i).convert('RGBA')
        z=1.0+0.05*tl/(b-a); w2,h2=int(W*z),int(H*z)
        frame=frame.resize((w2,h2)).crop(((w2-W)//2,(h2-H)//2,(w2-W)//2+W,(h2-H)//2+H)); frame.alpha_composite(GRAD)
        R.headline(frame,tl,[[("TANGAN BASAH,",WHITE)],[("SKILL ",WHITE),("MELESET?",RED)]],y0=330,size=120)
        ailabel(frame); chip(frame,t,y=1640)
    elif clip=='P':
        frame=B.bg(t)
        R.product(frame,{3:P3,2:P2}[s0],tl,b-a,box=(170,400,740),z0=1.0,z1=1.08)
        if tl<0.2: frame=flash(frame,1-tl/0.2)
        if s0==3:
            R.headline(frame,tl,[[("UDAH SIAPIN ",WHITE),("INI",CYAN),(" BELUM?",WHITE)]],y0=260,size=96)
            lay,pos=R.text_layer([("Sarung Jempol ",WHITE),("AP King",CYAN)],R.POPB(42),W/2,1200,alpha=R.ease((tl-0.4)/0.3)); frame.alpha_composite(lay,pos)
        else:
            R.headline(frame,tl,[[("2 SARUNG + ",WHITE),("POUCH CARBON",CYAN)]],y0=260,size=96)
            lay,pos=R.text_layer([("simpen di pouch, ",WHITE),("gak gampang ilang",YEL)],R.POPB(40),W/2,1200,alpha=R.ease((tl-0.4)/0.3)); frame.alpha_composite(lay,pos)
        chip(frame,t,y=1352)
    else:
        frame=B.bg(t)
        R.headline(frame,tl,[[("SIAPIN JEMPOL",WHITE)],[("SEBELUM ",WHITE),("WAR",CYAN)]],y0=200,size=100)
        lay,pos=R.text_layer([("pernah ngalamin? komen ",WHITE),("\"PERNAH\"",YEL)],R.RAJ(46),W/2,420,alpha=R.ease((tl-0.4)/0.3)); frame.alpha_composite(lay,pos)
        if tl>0.2:
            box=(225,560,630)
            if tl<1.7: R.product(frame,P2,tl,1.7,box=box,z0=1.0,z1=1.08)
            elif tl<3.1: R.product(frame,P1,tl-1.7,1.4,box=box,z0=1.0,z1=1.08)
            else: R.product(frame,P3,tl-3.1,1.9,box=box,z0=1.0,z1=1.06)
            for c in (1.7,3.1):
                if c<=tl<c+0.25: frame=flash(frame,1-(tl-c)/0.25)
        p=R.ease((tl-0.6)/0.35)
        if p>0:
            f1=R.BEBAS(84); txt="SARUNG JEMPOL AP KING"; tw=f1.getlength(txt)+70
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay); x=W/2-tw/2+(1-p)*-300; y=1252
            ld.rounded_rectangle((x,y,x+tw,y+108),22,fill=(36,85,255,int(240*p)),outline=CYAN+(int(255*p),),width=5)
            ld.text((x+tw/2,y+57),txt,font=f1,fill=WHITE+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
        p=R.ease((tl-1.0)/0.3)
        if p>0:
            lay,pos=R.text_layer([("+ Bonus ",WHITE),("pouch carbon",CYAN)],R.POPB(40),W/2,1366,alpha=p); frame.alpha_composite(lay,pos)
        p=R.ease((tl-1.4)/0.3)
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
