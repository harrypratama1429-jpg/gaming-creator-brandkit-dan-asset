import sys, math, subprocess, numpy as np
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko')
import render as R
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30; D=S+'mpl/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0); RED=(255,70,90)
OV=Image.open(D+'dl/overlay.png').convert('RGBA'); OVY=1360
GY=560
SEG=[(0,6,'5',38),(6,22,'5',18),(22,34,'5',46),(34,50,'4',30),(50,56,'4',48),(56,62,'CTA',0)]
DUR=62.0; NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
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
    def score(x,y,tin=0):
        p=R.ease(tin/0.3)
        if p<=0: return
        f=R.BEBAS(60); txt=f"BTR  {x} - {y}  NAVI"; tw=f.getlength(txt)+60
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); X=W/2-tw/2; Y=GY+640
        d.rounded_rectangle((X,Y,X+tw,Y+84),18,fill=(8,15,32,int(230*p)),outline=YEL+(int(255*p),),width=4)
        d.text((W/2,Y+44),txt,font=f,fill=WHITE+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
    if a==0:
        R.kicker(frame,"GRAND FINAL MPL ID S18",y=250)
        R.headline(frame,tl-0.1,[[("BTR UDAH UNGGUL ",WHITE),("2-1",YEL)],[("TAPI HAMPIR ",WHITE),("GAGAL JUARA",CYAN)]],y0=320,size=96)
    elif a==6:
        R.kicker(frame,"GAME 1 · BTR vs NAVI",y=250)
        R.headline(frame,tl,[[("REBUTAN ",WHITE),("LORD",CYAN)],[("DI GAME PEMBUKA",WHITE)]],y0=320,size=100)
        score(0,0,tl-0.3)
    elif a==22:
        R.kicker(frame,"GAME 1",y=250)
        if tl<9: R.headline(frame,tl,[[("BTR ",WHITE),("PUSH BASE",CYAN)]],y0=340,size=130); score(0,0)
        else: R.headline(frame,tl-9,[[("BTR ",WHITE),("CURI START!",YEL)]],y0=340,size=130); score(1,0,tl-9)
    elif a==34:
        R.kicker(frame,"GAME 3",y=250)
        R.headline(frame,tl,[[("GAME 2 DIAMBIL ",WHITE),("NAVI",RED)],[("BTR BALES DI ",WHITE),("GAME 3",CYAN)]],y0=320,size=96)
        score(1,1,tl-0.3)
    elif a==50:
        R.kicker(frame,"GAME 3",y=250)
        R.headline(frame,tl,[[("BTR UNGGUL ",WHITE),("2-1",YEL)]],y0=340,size=140)
        score(2,1,tl-0.2)
    else:
        R.headline(frame,tl,[[("TAPI ABIS INI...",WHITE)],[("NAVI MENANG",RED)],[("2 GAME BERUNTUN",WHITE)]],y0=300,size=112)
        p=R.ease((tl-1.0)/0.35)
        if p>0:
            lay,pos=R.text_layer([("BTR KETINGGALAN ",WHITE),("2-3",YEL)],R.BEBAS(84),W/2,720,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
        p=R.ease((tl-1.8)/0.35)
        if p>0:
            f1=R.BEBAS(92); txt="FOLLOW BUAT PART 2"; tw=f1.getlength(txt)+80
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay); x=W/2-tw/2; y=850+int(6*math.sin(tl*6))
            ld.rounded_rectangle((x,y,x+tw,y+120),26,fill=(36,85,255,int(245*p)),outline=CYAN+(int(255*p),),width=6)
            ld.text((W/2,y+64),txt,font=f1,fill=WHITE+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
        p=R.ease((tl-2.4)/0.35)
        if p>0:
            lay,pos=R.text_layer([("Komen: lo tim ",WHITE),("BTR",CYAN),(" atau ",WHITE),("NAVI",RED),("?",WHITE)],R.POPB(42),W/2,1030,alpha=p); frame.alpha_composite(lay,pos)
            lay,pos=R.text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],R.RAJ(42),W/2,1120,alpha=p); frame.alpha_composite(lay,pos)
    # series badge
    d=ImageDraw.Draw(frame); f=R.BEBAS(46); d.rounded_rectangle((W-230,112,W-48,170),14,fill=YEL); d.text((W-139,143),"PART 1",font=f,fill=NAVY,anchor='mm')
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
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact2.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'mpl2_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
