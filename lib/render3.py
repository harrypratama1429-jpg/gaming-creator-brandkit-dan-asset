import sys, math, subprocess, numpy as np
sys.path.insert(0,'/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko')
import render as R
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS=1080,1920,30
D='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko4/'
CYAN,WHITE,NAVY,BLUE=R.CYAN,R.WHITE,R.NAVY,R.BLUE
YEL=(255,214,0)
# (out_start,out_end,clip,src_start,speed)
SEG=[(0.0,3.0,'f1',1.0,1.0),
     (3.0,7.0,'f1',10.5,1.0),
     (7.0,11.0,'f1',15.0,1.5),
     (11.0,14.5,'f1',34.5,1.6),
     (14.5,17.0,'f2',1.5,1.0),
     (17.0,21.0,'f2',4.5,1.0),
     (21.0,24.0,'f2',13.0,1.0)]
DUR=29.0; NF=int(DUR*FPS)
CUTS=[3.0,7.0,11.0,14.5,17.0,21.0,24.0]
cache={}
def src(clip,t):
    n=1150 if clip=='f1' else 400
    i=min(n,max(1,int(round(t*25))+1)); k=(clip,i)
    if k not in cache:
        if len(cache)>80: cache.clear()
        a=np.asarray(Image.open(f'{D}{clip}/{i:04d}.jpg').convert('RGB')).copy()
        cache[k]=a
    return cache[k]
YO=540; SC=1.5
def place(frame,a,z=1.0):
    img=Image.fromarray(a)
    alpha=np.full(a.shape[:2],255,np.uint8)
    dark=a.max(2)<14; rows=np.ones(a.shape[0],bool); rows[104:509]=False
    alpha[dark & rows[:,None]]=0
    img.putalpha(Image.fromarray(alpha))
    w,h=int(720*SC*z),int(540*SC*z)
    img=img.resize((w,h),Image.BICUBIC)
    # centre zoom around gameplay centre
    cx,cy=W/2,YO+int(540*SC/2)
    frame.alpha_composite(img,(int(cx-w/2),int(cy-h/2)))
def bg(t):
    fr=Image.fromarray(R.BG.copy()).convert('RGBA'); d=ImageDraw.Draw(fr)
    for (y,ln,spd,wd) in R.lines:
        x=(t*spd+y*7)%(W+ln*2)-ln; d.line((x,y,x+ln,y),fill=CYAN+(60,),width=int(wd))
    return fr
def cta_banner(frame,tl):
    p=R.ease(tl/0.35)
    if p<=0: return
    f1=R.BEBAS(64); f2=R.POPB(34)
    t1="SARUNG JEMPOL"; t2="Cek keranjang kuning"
    w=max(f1.getlength(t1),f2.getlength(t2)+60)+80
    x=int(W/2-w/2+(1-p)*-W); y=1352
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x,y,x+w,y+140),22,fill=(8,15,32,230),outline=CYAN,width=4)
    d.rounded_rectangle((x,y,x+16,y+140),8,fill=YEL)
    d.text((x+44,y+10),t1,font=f1,fill=WHITE)
    d.text((x+44,y+84),t2,font=f2,fill=CYAN)
    bob=int(6*math.sin(tl*7)); ax=x+44+f2.getlength(t2)+30; ay=y+92+bob
    d.polygon([(ax,ay),(ax+34,ay),(ax+17,ay+28)],fill=YEL)
    frame.alpha_composite(lay)
def render(fi):
    t=fi/FPS
    frame=bg(t)
    seg=[s for s in SEG if s[0]<=t<s[1]]
    if seg:
        a,b,clip,s0,sp=seg[0]; tl=t-a
        z=1.0
        if a==3.0 and 2.9<=tl<3.25: z=1+0.10*(1-(tl-2.9)/0.35)
        if a==14.5 and tl<0.35: z=1+0.12*(1-tl/0.35)
        place(frame,src(clip,s0+tl*sp),z)
        if a==0.0:
            R.kicker(frame,"RANKED CHAOS",y=300)
            R.headline(frame,tl-0.1,[[("GUE ",WHITE),("MATI",CYAN)],[("DULUAN...",WHITE)]],y0=372,size=120)
        elif a==3.0:
            R.headline(frame,tl,[[("TIM GUE:",WHITE)]],y0=320,size=110)
            if tl>2.8: R.headline(frame,tl-2.8,[[("TRIPLE KILL",CYAN)]],y0=430,size=120)
        elif a==7.0:
            R.headline(frame,tl,[[("IKUT ",WHITE),("LORD",CYAN)],[("GAS PUSH",WHITE)]],y0=320,size=120)
        elif a==11.0:
            R.headline(frame,tl,[[("BASE ",WHITE),("RUNTUH",CYAN)]],y0=380,size=130)
        elif a==14.5:
            R.headline(frame,tl-0.2,[[("G",WHITE),("G!",CYAN)]],y0=360,size=150)
        elif a==17.0:
            R.headline(frame,tl,[[("GAYA ",WHITE),("DULU",CYAN)]],y0=320,size=120)
            R.sub(frame,tl-0.4,"abis menang ranked",y=460,size=40)
        elif a==21.0:
            R.headline(frame,tl,[[("SUPERB ",WHITE),("CONTROL ×3",CYAN)]],y0=380,size=110)
        if t>=15.0: cta_banner(frame,t-15.0)
    else:
        tl=t-24.0
        R.headline(frame,tl,[[("JEMPOL ",WHITE),("LICIN",CYAN)],[("PAS RANKED?",WHITE)]],y0=360,size=130)
        p=R.ease((tl-0.7)/0.3)
        if p>0:
            lay,pos=R.text_layer([("Pakai ",WHITE),("sarung jempol",CYAN),(" biar tetap pede",WHITE)],R.POP(42),W/2,690,alpha=p)
            frame.alpha_composite(lay,pos)
        R.headline(frame,tl-1.3,[[("CEK",WHITE)],[("KERANJANG",CYAN)],[("KUNING",CYAN)]],y0=860,size=150)
        p=R.ease((tl-2.0)/0.3)
        if p>0:
            bob=int(18*math.sin(tl*7)); cx=W/2; y=1350+bob
            ImageDraw.Draw(frame).polygon([(cx-55,y),(cx+55,y),(cx,y+70)],fill=YEL+(int(255*p),))
        if tl>2.4:
            lay,pos=R.text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],R.RAJ(56),W/2,1450,alpha=R.ease((tl-2.4)/0.3))
            frame.alpha_composite(lay,pos)
    R.chrome(frame,t)
    out=np.array(frame.convert('RGB'))
    for s0,dur,amp in [(5.9,0.3,14),(14.5,0.35,16)]:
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
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact3.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'video_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
