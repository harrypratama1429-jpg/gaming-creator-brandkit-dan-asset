import sys, math, subprocess, glob, numpy as np
sys.path.insert(0,'/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko')
import render as R
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30
D='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko6/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0)
NSRC=len(glob.glob(D+'fr/*.jpg')); GEND=(NSRC-1)/30.0; DUR=GEND+7.0; NF=int(DUR*FPS)
Y0=690; GH=498
Z=D+'zip/'
P2=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.14 (1).jpeg').convert('RGB'); P2=P2.crop((0,0,min(P2.size),min(P2.size)))
P3=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.15.jpeg').convert('RGB'); P3=P3.crop((0,0,min(P3.size),min(P3.size)))
_p1=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.14.jpeg').convert('RGB').crop((40,260,1130,1000))
P1=Image.new('RGB',(1090,1090),(255,255,255)); P1.paste(_p1,(0,(1090-740)//2))
# moments (out-time start, label, game time)
MOM=[(0.0,"01:38"),(3.17,"02:07"),(8.2,"03:42"),(12.9,"06:13"),(19.17,"06:30"),(24.73,"10:55")]
DEATH=23.3; TURRET=25.0
def gframe(t):
    i=min(NSRC,max(1,int(t*30)+1)); return Image.open(f'{D}fr/{i:04d}.jpg').convert('RGBA')
def dots(frame,k,t):
    d=ImageDraw.Draw(frame); n=len(MOM); r=13; gap=46; x0=W/2-(n-1)*gap/2; y=Y0+GH+52
    for i in range(n):
        cx=x0+i*gap; on=i<=k
        d.ellipse((cx-r,y-r,cx+r,y+r),fill=CYAN if on else (40,60,100),outline=CYAN,width=2)
    lay,pos=R.text_layer([("MOMEN ",WHITE),(f"{k+1}/{n}",CYAN)],R.RAJ(40),W/2,y+30); frame.alpha_composite(lay,pos)
def render(fi):
    t=fi/FPS
    frame=Image.fromarray(R.BG.copy()).convert('RGBA'); d=ImageDraw.Draw(frame)
    for (y,ln,spd,wd) in R.lines:
        x=(t*spd+y*7)%(W+ln*2)-ln; d.line((x,y,x+ln,y),fill=CYAN+(60,),width=int(wd))
    if t<GEND:
        k=max(i for i,(s,_) in enumerate(MOM) if t>=s); s0,gt=MOM[k]; tl=t-s0
        g=gframe(t)
        z=1.0
        if k>0 and tl<0.25: z=1+0.08*(1-tl/0.25)
        if DEATH<=t<DEATH+0.35: z=1+0.1*(1-(t-DEATH)/0.35)
        if z!=1.0:
            w,h=int(1080*z),int(GH*z); g=g.resize((w,h),Image.BILINEAR).crop(((w-1080)//2,(h-GH)//2,(w-1080)//2+1080,(h-GH)//2+GH))
        frame.alpha_composite(g,(0,Y0)); d=ImageDraw.Draw(frame)
        d.line((0,Y0-3,W,Y0-3),fill=CYAN,width=4); d.line((0,Y0+GH+2,W,Y0+GH+2),fill=CYAN,width=4)
        if k==0:
            R.kicker(frame,"RANKED CHAOS",y=262)
            R.headline(frame,tl-0.1,[[("JUNGLER",WHITE)],[("SALAH ",CYAN),("TIMING?",CYAN)]],y0=335,size=125)
        else:
            if k==4 and t>=DEATH:
                R.headline(frame,t-DEATH,[[("...GUE ",WHITE),("IKUT",CYAN)],[("TUMBANG",CYAN)]],y0=335,size=125)
            elif k==5 and t>=TURRET:
                R.headline(frame,t-TURRET,[[("TURRET ",WHITE),("RUNTUH",CYAN)]],y0=420,size=140)
            else:
                R.headline(frame,tl,[[("MOMEN ",WHITE),(f"#{k+1}",CYAN)]],y0=400,size=150)
        R.sub(frame,tl-0.15,f"menit {gt}",y=Y0-62,size=32)
        dots(frame,k,t)
    else:
        tl=t-GEND
        R.headline(frame,tl,[[("JANGAN SAMPE",WHITE)],[("JEMPOL ",WHITE),("IKUT",CYAN)],[("SALAH TIMING",YEL)]],y0=228,size=92)
        if tl>0.25:
            box=(225,590,630)
            if tl<2.6: R.product(frame,P2,tl,2.6,box=box,z0=1.0,z1=1.1,pan=(0.2,0))
            elif tl<4.8: R.product(frame,P3,tl-2.6,2.2,box=box,z0=1.0,z1=1.08)
            else: R.product(frame,P1,tl-4.8,2.2,box=box,z0=1.0,z1=1.06)
            for c in (2.6,4.8):
                if c<=tl<c+0.25:
                    k=1-(tl-c)/0.25; a=np.array(frame); frame=Image.fromarray(np.clip(a.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')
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
        if tl>2.4:
            lay,pos=R.text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],R.RAJ(40),W/2,522,alpha=R.ease((tl-2.4)/0.3)); frame.alpha_composite(lay,pos)
    R.chrome(frame,t)
    out=np.array(frame.convert('RGB'))
    for s0,dur,amp in [(2.5,0.25,10),(DEATH,0.35,16),(TURRET,0.25,10),(GEND,0.3,14)]:
        if s0<=t<s0+dur:
            k=1-(t-s0)/dur; out=np.roll(out,(int(R.rng.integers(-amp,amp+1)*k),int(R.rng.integers(-amp,amp+1)*k)),(0,1))
    for s0 in [m[0] for m in MOM[1:]]+[GEND]:
        dt=t-s0
        if -0.08<=dt<0.1: out=R.glitch(out,1-abs(dt)/0.1,fi)
        if 0<=dt<0.06: out=np.clip(out.astype(int)+int(110*(1-dt/0.06)),0,255).astype(np.uint8)
    if t>DUR-0.6: out=(out*max(0,(DUR-t)/0.6)).astype(np.uint8)
    return out
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[2:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact5.png')
    else:
        print(GEND,DUR)
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'video_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
