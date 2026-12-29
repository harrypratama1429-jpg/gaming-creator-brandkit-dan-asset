import sys, math, subprocess, numpy as np
sys.path.insert(0,'/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko')
sys.path.insert(0,'/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko4')
import render as R
import render3 as B
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30
D='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko4/'
Z='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko6/zip/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0)
def sq(p):
    im=Image.open(p).convert('RGB'); s=min(im.size); return im.crop((0,0,s,s))
P2=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.14 (1).jpeg'); P3=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.15.jpeg')
_p1=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.14.jpeg').convert('RGB').crop((40,260,1130,1000))
P1=Image.new('RGB',(1090,1090),(255,255,255)); P1.paste(_p1,(0,(1090-740)//2))
THUMB=P2.resize((112,112),Image.LANCZOS)
SEG=[(0.0,3.0,'f1',1.0,1.0),
     (3.0,7.0,'f1',10.5,1.0),
     (7.0,9.5,'PROD',0,0),
     (9.5,12.5,'f1',15.0,1.5),
     (12.5,15.5,'f1',34.5,1.85),
     (15.5,18.0,'f2',1.5,1.0),
     (18.0,22.0,'f2',4.5,1.0)]
GEND=22.0; DUR=29.0; NF=int(DUR*FPS)
CUTS=[3.0,7.0,9.5,12.5,15.5,18.0,22.0]
def chip(frame,t):
    p=R.ease(t/0.4); pulse=1+0.04*max(0,math.sin((t%4.0)/4.0*math.pi*2))
    f1=R.BEBAS(54); f2=R.POPB(30)
    w=int(780*pulse); h=int(136*pulse); x=int(W/2-w/2+(1-p)*-W); y=1352
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=(8,15,32,235),outline=CYAN,width=4)
    lay.paste(THUMB,(x+12,y+12))
    d.rounded_rectangle((x+12,y+12,x+124,y+124),14,outline=YEL,width=3)
    d.text((x+146,y+16),"SARUNG JEMPOL AP KING",font=f1,fill=WHITE)
    d.text((x+148,y+82),"Cek keranjang kuning",font=f2,fill=YEL)
    ax=x+148+f2.getlength("Cek keranjang kuning")+18; ay=y+90+int(5*math.sin(t*7))
    d.polygon([(ax,ay),(ax+30,ay),(ax+15,ay+24)],fill=YEL)
    frame.alpha_composite(lay)
def render(fi):
    t=fi/FPS
    frame=B.bg(t)
    seg=[s for s in SEG if s[0]<=t<s[1]]
    if seg:
        a,b,clip,s0,sp=seg[0]; tl=t-a
        if clip=='PROD':
            img=P2 if tl<1.4 else P3
            R.product(frame,img,tl if tl<1.4 else tl-1.4,1.4,box=(165,560,750),z0=1.0,z1=1.1)
            if 1.4<=tl<1.6:
                k=1-(tl-1.4)/0.2; a_=np.array(frame); frame=Image.fromarray(np.clip(a_.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')
            R.headline(frame,tl,[[("JEMPOL ",WHITE),("LICIN?",CYAN)]],y0=330,size=130)
            R.sub(frame,tl-0.3,"skill meleset pas war",y=470,size=40)
        else:
            z=1.0
            if a==3.0 and 2.9<=tl<3.25: z=1+0.10*(1-(tl-2.9)/0.35)
            if a==15.5 and tl<0.35: z=1+0.12*(1-tl/0.35)
            B.place(frame,B.src(clip,s0+tl*sp),z)
            if a==0.0:
                R.kicker(frame,"RANKED CHAOS",y=300)
                R.headline(frame,tl-0.1,[[("GUE ",WHITE),("MATI",CYAN)],[("DULUAN...",WHITE)]],y0=372,size=120)
            elif a==3.0:
                R.headline(frame,tl,[[("TIM GUE:",WHITE)]],y0=320,size=110)
                if tl>2.8: R.headline(frame,tl-2.8,[[("TRIPLE KILL",CYAN)]],y0=430,size=120)
            elif a==9.5:
                R.headline(frame,tl,[[("IKUT ",WHITE),("LORD",CYAN)],[("GAS PUSH",WHITE)]],y0=320,size=120)
            elif a==12.5:
                R.headline(frame,tl,[[("BASE ",WHITE),("RUNTUH",CYAN)]],y0=380,size=130)
            elif a==15.5:
                R.headline(frame,tl-0.2,[[("G",WHITE),("G!",CYAN)]],y0=360,size=150)
            elif a==18.0:
                R.headline(frame,tl,[[("GAYA ",WHITE),("DULU",CYAN)]],y0=320,size=120)
                R.sub(frame,tl-0.4,"abis menang ranked",y=460,size=40)
            chip(frame,t)
    else:
        tl=t-GEND
        R.headline(frame,tl,[[("JANGAN SAMPE",WHITE)],[("JEMPOL LO ",WHITE),("YANG",CYAN)],[("KALAH DULUAN",YEL)]],y0=228,size=92)
        if tl>2.4:
            lay,pos=R.text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],R.RAJ(40),W/2,522,alpha=R.ease((tl-2.4)/0.3)); frame.alpha_composite(lay,pos)
        if tl>0.25:
            box=(225,590,630)
            if tl<2.6: R.product(frame,P2,tl,2.6,box=box,z0=1.0,z1=1.1,pan=(0.2,0))
            elif tl<4.8: R.product(frame,P3,tl-2.6,2.2,box=box,z0=1.0,z1=1.08)
            else: R.product(frame,P1,tl-4.8,2.2,box=box,z0=1.0,z1=1.06)
            for c in (2.6,4.8):
                if c<=tl<c+0.25:
                    k=1-(tl-c)/0.25; a_=np.array(frame); frame=Image.fromarray(np.clip(a_.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')
        p=R.ease((tl-0.9)/0.35)
        if p>0:
            f1=R.BEBAS(84); txt="SARUNG JEMPOL AP KING"; tw=f1.getlength(txt)+70
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            x=W/2-tw/2+(1-p)*-300; y=1252
            ld.rounded_rectangle((x,y,x+tw,y+108),22,fill=(36,85,255,int(240*p)),outline=CYAN+(int(255*p),),width=5)
            ld.text((x+tw/2,y+57),txt,font=f1,fill=WHITE+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
        p=R.ease((tl-1.3)/0.3)
        if p>0:
            lay,pos=R.text_layer([("+ Bonus ",WHITE),("pouch carbon",CYAN)],R.POPB(40),W/2,1366,alpha=p); frame.alpha_composite(lay,pos)
        p=R.ease((tl-1.8)/0.3)
        if p>0:
            lay,pos=R.text_layer([("CEK ",WHITE),("KERANJANG KUNING",YEL)],R.BEBAS(84),W/2,1425,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
            bob=int(10*math.sin(tl*7)); cx=W/2+395; y=1443+bob
            ImageDraw.Draw(frame).polygon([(cx-30,y),(cx+30,y),(cx,y+40)],fill=YEL+(int(255*p),))
    R.chrome(frame,t)
    out=np.array(frame.convert('RGB'))
    for s0,dur,amp in [(5.9,0.3,14),(7.0,0.3,12),(15.5,0.35,16),(GEND,0.3,14)]:
        if s0<=t<s0+dur:
            k=1-(t-s0)/dur; out=np.roll(out,(int(R.rng.integers(-amp,amp+1)*k),int(R.rng.integers(-amp,amp+1)*k)),(0,1))
    for s0 in CUTS:
        dt=t-s0
        if -0.08<=dt<0.1: out=R.glitch(out,1-abs(dt)/0.1,fi)
        if 0<=dt<0.06: out=np.clip(out.astype(int)+int(100*(1-dt/0.06)),0,255).astype(np.uint8)
    if t>DUR-0.6: out=(out*max(0,(DUR-t)/0.6)).astype(np.uint8)
    return out
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[2:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact6.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'videoA_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
