import sys, math, subprocess, numpy as np, os
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko'); sys.path.insert(0,S+'kiko4')
import render as R
import render3 as B
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30; D=S+'kiko10/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0); RED=(255,70,90)
I={n:Image.open(D+f'img/{n}.png').convert('RGB') for n in ['hero','spec','immersive','phone']}
THUMB=I['hero'].resize((112,112),Image.LANCZOS)
NG=len(os.listdir(D+'fg'))
def g(t): return np.asarray(Image.open(D+'fg/%04d.jpg'%min(NG,max(1,int(t*FPS)+1))).convert('RGB'))
SEG=[(0,3,'G',46),(3,5.5,'G',4),(5.5,8.2,'HERO',0),(8.2,12,'SPEC',0),(12,14.5,'G',50),(14.5,19.5,'END',0)]
DUR=19.5; NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
def chip(frame,t,y=1352):
    p=R.ease(t/0.4); f1=R.BEBAS(54); f2=R.POPB(30); w,h=780,136; x=int(W/2-w/2+(1-p)*-W)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=(8,15,32,235),outline=CYAN,width=4)
    lay.paste(THUMB,(x+12,y+12)); d.rounded_rectangle((x+12,y+12,x+124,y+124),14,outline=YEL,width=3)
    d.text((x+146,y+16),"ACOME AIRDOTS T8 · TWS",font=f1,fill=WHITE); d.text((x+148,y+82),"Cek keranjang kuning",font=f2,fill=YEL)
    ax=x+148+f2.getlength("Cek keranjang kuning")+18; ay=y+90+int(5*math.sin(t*7))
    d.polygon([(ax,ay),(ax+30,ay),(ax+15,ay+24)],fill=YEL); frame.alpha_composite(lay)
def clock(frame,t):
    d=ImageDraw.Draw(frame); x,y=W-270,112
    d.rounded_rectangle((x,y,x+222,y+70),18,fill=(8,15,32,230),outline=CYAN,width=3)
    col=WHITE if int(t*2)%2==0 else (180,190,210)
    d.text((x+111,y+37),"02:00",font=R.BEBAS(60),fill=col,anchor='mm')
def pill(frame,txt,x,y,p,col=CYAN):
    if p<=0: return
    f=R.BEBAS(64); tw=f.getlength(txt)+56
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); xx=x+(1-p)*-200
    d.rounded_rectangle((xx,y,xx+tw,y+92),20,fill=(8,15,32,int(235*p)),outline=col+(int(255*p),),width=5)
    d.text((xx+28,y+12),txt,font=f,fill=WHITE+(int(255*p),)); frame.alpha_composite(lay)
def flash(frame,k):
    a=np.array(frame); return Image.fromarray(np.clip(a.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')
def render(fi):
    t=fi/FPS; frame=B.bg(t)
    a,b,k,s0=[s for s in SEG if s[0]<=t<s[1]][0]; tl=t-a
    if k=='G':
        z=1.0+(0.10*(1-tl/0.3) if (tl<0.3 and a>0) else 0)
        B.place(frame,g(s0+tl),z)
        if a<5.5:
            night=Image.new('RGBA',(W,H),(10,20,70,70)); frame.alpha_composite(night); clock(frame,t)
        if a==0:
            R.kicker(frame,"RANKED CHAOS",y=300)
            R.headline(frame,tl-0.1,[[("PUSH RANK ",WHITE),("JAM 2 PAGI",CYAN)]],y0=372,size=118)
        elif a==3:
            R.headline(frame,tl,[[("PAKE ",WHITE),("SPEAKER HP?",RED)]],y0=320,size=120)
            R.sub(frame,tl-0.3,"satu rumah ikut denger war lo",y=460,size=42)
        else:
            R.headline(frame,tl,[[("PUSH RANK ",WHITE),("LANJUT",CYAN)]],y0=320,size=120)
            R.sub(frame,tl-0.3,"orang rumah tetep tidur nyenyak",y=460,size=42)
        chip(frame,t)
    elif k=='HERO':
        R.product(frame,I['hero'],tl,b-a,box=(140,520,800),z0=1.0,z1=1.08)
        if tl<0.2: frame=flash(frame,1-tl/0.2)
        R.headline(frame,tl,[[("SOLUSINYA: ",WHITE),("TWS",CYAN)]],y0=250,size=120)
        R.sub(frame,tl-0.3,"ACOME Airdots T8",y=390,size=44)
    elif k=='SPEC':
        R.product(frame,I['spec'],tl,b-a,box=(140,420,800),z0=1.0,z1=1.06)
        if tl<0.2: frame=flash(frame,1-tl/0.2)
        R.headline(frame,tl,[[("SPEK ",WHITE),("DARI SELLER",YEL)]],y0=230,size=110)
        pill(frame,"LATENSI 60MS*",120,1250,R.ease((tl-0.4)/0.3))
        pill(frame,"32 JAM PLAYTIME*",120,1360,R.ease((tl-0.9)/0.3))
        pill(frame,"IPX5*",120,1470,R.ease((tl-1.4)/0.3))
        p=R.ease((tl-1.8)/0.3)
        if p>0:
            lay,pos=R.text_layer([("*spesifikasi dari halaman produk seller",(200,210,230))],R.POP(28),W/2,1590,alpha=p); frame.alpha_composite(lay,pos)
    else:
        R.headline(frame,tl,[[("LO PUSH RANK",WHITE)],[("JAM ",WHITE),("BERAPA?",YEL)]],y0=220,size=104)
        lay,pos=R.text_layer([("Komen di bawah",(210,220,240))],R.POPB(38),W/2,430,alpha=R.ease((tl-0.4)/0.3)); frame.alpha_composite(lay,pos)
        if tl>0.2:
            box=(225,520,630)
            if tl<1.8: R.product(frame,I['hero'],tl,1.8,box=box,z0=1.0,z1=1.08)
            elif tl<3.4: R.product(frame,I['immersive'],tl-1.8,1.6,box=box,z0=1.0,z1=1.06)
            else: R.product(frame,I['phone'],tl-3.4,1.6,box=box,z0=1.0,z1=1.06)
            for c in (1.8,3.4):
                if c<=tl<c+0.25: frame=flash(frame,1-(tl-c)/0.25)
        p=R.ease((tl-0.5)/0.35)
        if p>0:
            f1=R.BEBAS(84); txt="ACOME AIRDOTS T8"; tw=f1.getlength(txt)+70
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay); x=W/2-tw/2+(1-p)*-300; y=1212
            ld.rounded_rectangle((x,y,x+tw,y+108),22,fill=(36,85,255,int(240*p)),outline=CYAN+(int(255*p),),width=5)
            ld.text((x+tw/2,y+57),txt,font=f1,fill=WHITE+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
        p=R.ease((tl-0.9)/0.3)
        if p>0:
            lay,pos=R.text_layer([("TWS ",WHITE),("buat main & nonton",CYAN)],R.POPB(40),W/2,1330,alpha=p); frame.alpha_composite(lay,pos)
        p=R.ease((tl-1.3)/0.3)
        if p>0:
            lay,pos=R.text_layer([("CEK ",WHITE),("KERANJANG KUNING",YEL)],R.BEBAS(84),W/2,1395,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
            bob=int(10*math.sin(tl*7)); cx=W/2+395; y=1413+bob
            ImageDraw.Draw(frame).polygon([(cx-30,y),(cx+30,y),(cx,y+40)],fill=YEL+(int(255*p),))
    R.chrome(frame,t)
    out=np.array(frame.convert('RGB'))
    for s in CUTS:
        dt=t-s
        if -0.08<=dt<0.1: out=R.glitch(out,1-abs(dt)/0.1,fi)
        if 0<=dt<0.06: out=np.clip(out.astype(int)+int(100*(1-dt/0.06)),0,255).astype(np.uint8)
        if 0<=dt<0.3:
            k_=1-dt/0.3; out=np.roll(out,(int(R.rng.integers(-12,13)*k_),int(R.rng.integers(-12,13)*k_)),(0,1))
    if t>DUR-0.4: out=(out*max(0,(DUR-t)/0.4)).astype(np.uint8)
    return out
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[2:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
