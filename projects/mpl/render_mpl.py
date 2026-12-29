import sys, math, subprocess, numpy as np
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko')
import render as R
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30; D=S+'mpl/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0)
OV=Image.open(D+'dl/overlay.png').convert('RGBA'); OVY=1360
GY=560
SEG=[(0,5,'1',0),(5,23,'3',40),(23,37,'6',15),(37,56,'1',20),(56,61,'1',46),(61,67,'CTA',0)]
DUR=67.0; NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
BG=R.BG if isinstance(R.BG,Image.Image) else Image.fromarray(R.BG)
BG=BG.convert('RGBA')
def chrome(frame):
    d=ImageDraw.Draw(frame)
    d.text((48,118),"KIKO SATORU.",font=R.RAJ(40),fill=WHITE)
    f=R.POPB(22); d.rounded_rectangle((48,168,48+f.getlength("#MPLS18 · MLBB")+28,204),17,fill=CYAN); d.text((62,172),"#MPLS18 · MLBB",font=f,fill=NAVY)
def frame_at(clip,t):
    n=len(__import__('os').listdir(D+'f'+clip)); i=min(n,int(t*FPS)+1)
    return Image.open(D+f'f{clip}/%04d.jpg'%i).convert('RGBA')
def gp(frame,img,z=1.0):
    if z>1:
        w2,h2=int(1080*z),int(778*z); img=img.resize((w2,h2)).crop(((w2-1080)//2,(h2-778)//2,(w2-1080)//2+1080,(h2-778)//2+778))
    frame.alpha_composite(img,(0,GY))
    d=ImageDraw.Draw(frame); d.rectangle((0,GY-4,W,GY),fill=CYAN); d.rectangle((0,GY+778,W,GY+782),fill=CYAN)
def render(fi):
    t=fi/FPS; frame=BG.copy()
    a,b,clip,s0=[s for s in SEG if s[0]<=t<s[1]][0]; tl=t-a
    if clip!='CTA':
        z=1.0+0.03*tl/(b-a)
        if a in CUTS and tl<0.3: z+=0.08*(1-tl/0.3)
        gp(frame,frame_at(clip,s0+tl),z)
    if a==0:
        R.kicker(frame,"MPL ID S18 · GRAND FINAL",y=250)
        R.headline(frame,tl-0.1,[[("DARI ",WHITE),("2-3",YEL)],[("JADI ",WHITE),("JUARA",CYAN)]],y0=320,size=110)
    elif a==5:
        R.kicker(frame,"GAME 6 · BTR vs NAVI",y=250)
        if tl<10: R.headline(frame,tl,[[("TERTINGGAL ",WHITE),("2-3",YEL)],[("BTR GAK MAU ",WHITE),("PULANG",CYAN)]],y0=320,size=100)
        else: R.headline(frame,tl-10,[[("DI UJUNG ",WHITE),("TANDUK",YEL)],[("BTR PAKSA ",WHITE),("GAME 7",CYAN)]],y0=320,size=100)
        if tl>12: R.sub(frame,tl-12,"MVP game 6: Nael (Fanny)",y=GY+700,size=36)
    elif a==23:
        R.kicker(frame,"GAME 7 · PENENTUAN",y=250)
        R.headline(frame,tl,[[("REBUTAN ",WHITE),("LORD",CYAN)],[("SATU LORD = ",WHITE),("JUARA?",YEL)]],y0=320,size=100)
    elif a==37:
        R.kicker(frame,"GAME 7",y=250)
        if tl<17: R.headline(frame,tl,[[("WAR ",WHITE),("PENENTUAN",CYAN)]],y0=340,size=130)
        else: R.headline(frame,tl-17,[[("BTR ",WHITE),("JUARA!",YEL)]],y0=340,size=150)
    elif a==56:
        R.kicker(frame,"BIGETRON BY VITALITY",y=250)
        R.headline(frame,tl,[[("BACK TO ",WHITE),("BACK!",CYAN)]],y0=330,size=140)
        R.sub(frame,tl-0.4,"Juara MPL ID S18 · menang 4-3 vs NAVI",y=GY+700,size=36)
    else:
        R.headline(frame,tl,[[("TIM JAGOAN LO",WHITE)],[("MUSIM DEPAN",CYAN)],[("SIAPA?",YEL)]],y0=420,size=130)
        p=R.ease((tl-0.8)/0.35)
        if p>0:
            lay,pos=R.text_layer([("KOMEN ",WHITE),("DI BAWAH",YEL)],R.BEBAS(96),W/2,850,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
            bob=int(10*math.sin(tl*7)); cx=W/2; y=980+bob
            ImageDraw.Draw(frame).polygon([(cx-34,y),(cx+34,y),(cx,y+46)],fill=YEL+(int(255*p),))
        p=R.ease((tl-1.4)/0.35)
        if p>0:
            lay,pos=R.text_layer([("Follow ",WHITE),("KIKO SATORU",CYAN),(" buat highlight MLBB",WHITE)],R.POPB(38),W/2,1090,alpha=p); frame.alpha_composite(lay,pos)
        p=R.ease((tl-1.9)/0.35)
        if p>0:
            lay,pos=R.text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],R.RAJ(44),W/2,1170,alpha=p); frame.alpha_composite(lay,pos)
    chrome(frame)
    out=np.array(frame.convert('RGB'))
    for s0 in CUTS:
        dt=t-s0
        if -0.08<=dt<0.1: out=R.glitch(out,1-abs(dt)/0.1,fi)
        if 0<=dt<0.06: out=np.clip(out.astype(int)+int(100*(1-dt/0.06)),0,255).astype(np.uint8)
        if 0<=dt<0.3:
            k=1-dt/0.3; out=np.roll(out,(int(R.rng.integers(-12,13)*k),int(R.rng.integers(-12,13)*k)),(0,1))
    img=Image.fromarray(out).convert('RGBA'); img.alpha_composite(OV,(0,OVY))  # overlay always clean, full opacity
    return np.array(img.convert('RGB'))
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[2:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'mpl_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
