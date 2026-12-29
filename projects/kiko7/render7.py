import sys, math, subprocess, numpy as np
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko')
import render as R
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30
D=S+'kiko7/'; Z=S+'kiko6/zip/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0)
def sq(p):
    im=Image.open(p).convert('RGB'); s=min(im.size); return im.crop((0,0,s,s))
P2=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.14 (1).jpeg'); P3=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.15.jpeg')
_p1=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.14.jpeg').convert('RGB').crop((40,260,1130,1000))
P1=Image.new('RGB',(1090,1090),(255,255,255)); P1.paste(_p1,(0,(1090-740)//2))
THUMB=P2.resize((112,112),Image.LANCZOS)
V=sys.argv[1]; CL=10.0; DUR=15.0; NF=int(DUR*FPS)
NCLIP=len(__import__('os').listdir(D+V))
if V=='v1':
    BEATS=[(0,4.3,'hook'),(4.3,5.3,'mid'),(5.3,10,'prod')]
    HOOK=[[("JEMPOL ",WHITE),("KERINGETAN",CYAN)],[("PAS PUSH RANK?",WHITE)]]
    MID=[[("SOLUSINYA?",YEL)]]
else:
    BEATS=[(0,4.6,'hook'),(4.6,7.0,'mid'),(7.0,10,'prod')]
    HOOK=[[("MAIN LAMA,",WHITE)],[("JEMPOL ",WHITE),("LICIN?",CYAN)]]
    MID=[[("PAUSE ",WHITE),("BENTAR...",YEL)]]
CUTS=[b[0] for b in BEATS[1:]]+[CL]
# gradients
g=np.zeros((H,W,4),np.uint8); g[...,:3]=NAVY
top=np.clip(1-np.arange(H)/640,0,1); bot=np.clip((np.arange(H)-1480)/300,0,1)
g[...,3]=(np.maximum(top,bot)[:,None]*225).astype(np.uint8); GRAD=Image.fromarray(g,'RGBA')
def chip(frame,t):
    p=R.ease(t/0.4); pulse=1+0.04*max(0,math.sin((t%4.0)/4.0*math.pi*2))
    f1=R.BEBAS(54); f2=R.POPB(30)
    w=int(780*pulse); h=int(136*pulse); x=int(W/2-w/2+(1-p)*-W); y=1660
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=(8,15,32,235),outline=CYAN,width=4)
    lay.paste(THUMB,(x+12,y+12)); d.rounded_rectangle((x+12,y+12,x+124,y+124),14,outline=YEL,width=3)
    d.text((x+146,y+16),"SARUNG JEMPOL AP KING",font=f1,fill=WHITE)
    d.text((x+148,y+82),"Cek keranjang kuning",font=f2,fill=YEL)
    ax=x+148+f2.getlength("Cek keranjang kuning")+18; ay=y+90+int(5*math.sin(t*7))
    d.polygon([(ax,ay),(ax+30,ay),(ax+15,ay+24)],fill=YEL); frame.alpha_composite(lay)
def ailabel(frame):
    d=ImageDraw.Draw(frame); f=R.POPB(22); txt="VISUAL AI · ILUSTRASI"; tw=f.getlength(txt)
    d.rounded_rectangle((48,224,48+tw+28,258),17,fill=(255,214,0,230)); d.text((62,228),txt,font=f,fill=NAVY)
def flash(frame,k):
    a=np.array(frame); return Image.fromarray(np.clip(a.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')
def render(fi):
    t=fi/FPS
    if t<CL:
        i=min(NCLIP,int(t*FPS)+1)
        frame=Image.open(D+V+'/%04d.jpg'%i).convert('RGBA')
        z=1.0+0.04*t/CL
        if z>1: 
            w2,h2=int(W*z),int(H*z); frame=frame.resize((w2,h2)).crop(((w2-W)//2,(h2-H)//2,(w2-W)//2+W,(h2-H)//2+H))
        frame.alpha_composite(GRAD)
        a,b,k=[x for x in BEATS if x[0]<=t<x[1]][0]; tl=t-a
        if k=='hook':
            R.kicker(frame,"GAMING GEAR",y=170+130); R.headline(frame,tl-0.1,HOOK,y0=372,size=118)
        elif k=='mid':
            R.headline(frame,tl,MID,y0=360,size=140)
        else:
            R.headline(frame,tl,[[("SARUNG JEMPOL",WHITE)],[("AP KING",CYAN)]],y0=250,size=110)
            R.sub(frame,tl-0.4,"tinggal pasang di jempol",y=490,size=40)
        chip(frame,t); ailabel(frame)
    else:
        frame=R.BG.copy() if isinstance(R.BG,Image.Image) else Image.fromarray(R.BG).convert('RGBA')
        frame=frame.convert('RGBA'); tl=t-CL
        R.headline(frame,tl,[[("SIAPIN JEMPOL",WHITE)],[("SEBELUM ",WHITE),("PUSH RANK",CYAN)]],y0=250,size=100)
        if tl>1.6:
            lay,pos=R.text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],R.RAJ(40),W/2,470,alpha=R.ease((tl-1.6)/0.3)); frame.alpha_composite(lay,pos)
        if tl>0.2:
            box=(225,560,630)
            if tl<1.8: R.product(frame,P1,tl,1.8,box=box,z0=1.0,z1=1.08)
            elif tl<3.4: R.product(frame,P2,tl-1.8,1.6,box=box,z0=1.0,z1=1.08)
            else: R.product(frame,P3,tl-3.4,1.6,box=box,z0=1.0,z1=1.06)
            for c in (1.8,3.4):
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
    for s0 in CUTS:
        dt=t-s0
        if -0.08<=dt<0.1: out=R.glitch(out,1-abs(dt)/0.1,fi)
        if 0<=dt<0.06: out=np.clip(out.astype(int)+int(100*(1-dt/0.06)),0,255).astype(np.uint8)
        if 0<=dt<0.3:
            k=1-dt/0.3; out=np.roll(out,(int(R.rng.integers(-12,13)*k),int(R.rng.integers(-12,13)*k)),(0,1))
    if t>DUR-0.5: out=(out*max(0,(DUR-t)/0.5)).astype(np.uint8)
    return out
if __name__=='__main__':
    if sys.argv[2]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[3:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact_'+V+'.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+V+'_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
