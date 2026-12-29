import sys, math, subprocess, numpy as np, os
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko'); sys.path.insert(0,S+'kiko4'); sys.path.insert(0,S+'batch')
import render as R
import render3 as B
from PIL import Image, ImageDraw
from concepts import V
W,H,FPS=1080,1920,30; Z=S+'kiko6/zip/'; K7=S+'kiko7/'; D=S+'batch/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0); RED=(255,70,90)
def sq(p):
    im=Image.open(p).convert('RGB'); s=min(im.size); return im.crop((0,0,s,s))
IMG={'P2':sq(Z+'WhatsApp Image 2026-12-04 at 13.01.14 (1).jpeg'),'P3':sq(Z+'WhatsApp Image 2026-12-04 at 13.01.15.jpeg')}
_p1=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.14.jpeg').convert('RGB').crop((40,260,1130,1000))
IMG['P1']=Image.new('RGB',(1090,1090),(255,255,255)); IMG['P1'].paste(_p1,(0,(1090-740)//2))
for n in ['hero','spec','immersive','phone']: IMG[n]=Image.open(S+f'kiko10/img/{n}.png').convert('RGB')
PROD={'SJ':dict(name="SARUNG JEMPOL AP KING",thumb='P2',end=['P2','P1','P3'],extra=[("+ Bonus ",WHITE),("pouch carbon",CYAN)]),
      'AC':dict(name="ACOME AIRDOTS T8 · TWS",pill="ACOME AIRDOTS T8",thumb='hero',end=['hero','phone','hero'],extra=[("TWS ",WHITE),("buat main & nonton",CYAN)])}
SRC={'c1':D+'f1/','c2':D+'f2/','c3':S+'kiko10/fg/','c4':D+'f4/'}
NSRC={k:len(os.listdir(v)) for k,v in SRC.items()}
def gf(c,t): return np.asarray(Image.open(SRC[c]+'%04d.jpg'%min(NSRC[c],max(1,int(t*FPS)+1))).convert('RGB'))
g=np.zeros((H,W,4),np.uint8); g[...,:3]=NAVY
top=np.clip(1-np.arange(H)/640,0,1); bot=np.clip((np.arange(H)-1300)/260,0,1)
g[...,3]=(np.maximum(top,bot)[:,None]*225).astype(np.uint8); GRAD=Image.fromarray(g,'RGBA')
cfg=V[sys.argv[1]]; P=PROD[cfg['prod']]; THUMB=IMG[P['thumb']].resize((112,112),Image.LANCZOS)
SEG=[]; t0=0
for s in cfg['seg']: SEG.append((t0,t0+s['d'],s)); t0+=s['d']
DUR=t0; NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
def chip(frame,t,y):
    p=R.ease(t/0.4); f1=R.BEBAS(54); f2=R.POPB(30); w,h=780,136; x=int(W/2-w/2+(1-p)*-W)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x,y,x+w,y+h),24,fill=(8,15,32,235),outline=CYAN,width=4)
    lay.paste(THUMB,(x+12,y+12)); d.rounded_rectangle((x+12,y+12,x+124,y+124),14,outline=YEL,width=3)
    d.text((x+146,y+16),P['name'],font=f1,fill=WHITE); d.text((x+148,y+82),"Cek keranjang kuning",font=f2,fill=YEL)
    ax=x+148+f2.getlength("Cek keranjang kuning")+18; ay=y+90+int(5*math.sin(t*7))
    d.polygon([(ax,ay),(ax+30,ay),(ax+15,ay+24)],fill=YEL); frame.alpha_composite(lay)
def ailabel(frame):
    d=ImageDraw.Draw(frame); f=R.POPB(22); txt="VISUAL AI · ILUSTRASI"; tw=f.getlength(txt)
    d.rounded_rectangle((48,224,48+tw+28,258),17,fill=YEL+(230,)); d.text((62,228),txt,font=f,fill=NAVY)
def pill(frame,txt,x,y,p,col=CYAN):
    if p<=0: return
    f=R.BEBAS(64); tw=f.getlength(txt)+56
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); xx=x+(1-p)*-200
    d.rounded_rectangle((xx,y,xx+tw,y+92),20,fill=(8,15,32,int(235*p)),outline=col+(int(255*p),),width=5)
    d.text((xx+28,y+12),txt,font=f,fill=WHITE+(int(255*p),)); frame.alpha_composite(lay)
def flash(frame,k):
    a=np.array(frame); return Image.fromarray(np.clip(a.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')
def line(frame,parts,y,font,tl,delay,pop=False):
    p=R.ease((tl-delay)/0.3)
    if p>0:
        lay,pos=R.text_layer(parts,font,W/2,y,scale=(1+0.3*(1-p)) if pop else 1.0,alpha=p); frame.alpha_composite(lay,pos)
def num(frame,s,tl):
    if 'num' in s: R.headline(frame,tl,[[(s['num'],YEL)]],y0=s.get('numy',200),size=80)
def render(fi):
    t=fi/FPS; a,b,s=[x for x in SEG if x[0]<=t<x[1]][0]; tl=t-a; k=s['k']
    if k=='G':
        frame=B.bg(t); z=1.0+(0.10*(1-tl/0.3) if (tl<0.3 and a>0) else 0)+0.03*tl/(b-a)
        B.place(frame,gf(s['c'],s['t']+tl),z)
        if 'kick' in s: R.kicker(frame,s['kick'],y=290)
        hy=372 if 'kick' in s else s.get('hy',320)
        R.headline(frame,tl-0.05,s['head'],y0=hy,size=s.get('size',118))
        if 'sub' in s: line(frame,s['sub'],hy+len(s['head'])*int(s.get('size',118)*0.92)+20,R.POPB(42),tl,0.5)
        if 'big' in s: line(frame,s['big'],1395,R.BEBAS(88),tl,0.6,True)
        num(frame,s,tl); chip(frame,t,1352 if 'big' not in s else 1560)
    elif k=='AI':
        i=min(300,int((s['t']+tl)*FPS)+1); frame=Image.open(K7+'v1/%04d.jpg'%i).convert('RGBA')
        z=1.0+0.05*tl/(b-a); w2,h2=int(W*z),int(H*z)
        frame=frame.resize((w2,h2)).crop(((w2-W)//2,(h2-H)//2,(w2-W)//2+W,(h2-H)//2+H)); frame.alpha_composite(GRAD)
        R.headline(frame,tl,s['head'],y0=330,size=s.get('size',116))
        if 'sub' in s: line(frame,s['sub'],330+len(s['head'])*int(s.get('size',116)*0.92)+20,R.POPB(42),tl,0.5)
        num(frame,s,tl); ailabel(frame); chip(frame,t,1640)
    elif k=='P':
        frame=B.bg(t)
        R.product(frame,IMG[s['img']],tl,b-a,box=(170,420,740),z0=1.0,z1=1.08)
        if tl<0.2: frame=flash(frame,1-tl/0.2)
        R.headline(frame,tl,s['head'],y0=s.get('hy',275),size=s.get('size',96))
        if 'sub' in s: line(frame,s['sub'],1215,R.POPB(42),tl,0.4)
        num(frame,s,tl)
        if s.get('spec'):
            for j,txt in enumerate(s['spec']): pill(frame,txt,120,1300+j*105,R.ease((tl-0.4-0.4*j)/0.3))
            line(frame,[("*spesifikasi dari halaman produk seller",(200,210,230))],1300+len(s['spec'])*105+10,R.POP(28),tl,1.2)
        else: chip(frame,t,1352)
    else:
        frame=B.bg(t)
        R.headline(frame,tl,s['head'],y0=210,size=s.get('size',104))
        hy=210+len(s['head'])*int(s.get('size',104)*0.92)+15
        if 'sub' in s: line(frame,s['sub'],hy,R.POPB(38),tl,0.4)
        if tl>0.2:
            box=(225,540,630); ims=P['end']; seg=(b-a-0.2)/3
            j=min(2,int((tl-0.2)/seg)); R.product(frame,IMG[ims[j]],tl-0.2-j*seg,seg,box=box,z0=1.0,z1=1.07)
            if j>0 and tl-0.2-j*seg<0.25: frame=flash(frame,1-(tl-0.2-j*seg)/0.25)
        p=R.ease((tl-0.6)/0.35)
        if p>0:
            f1=R.BEBAS(84); txt=P.get('pill',P['name']); tw=f1.getlength(txt)+70
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay); x=W/2-tw/2+(1-p)*-300; y=1232
            ld.rounded_rectangle((x,y,x+tw,y+108),22,fill=(36,85,255,int(240*p)),outline=CYAN+(int(255*p),),width=5)
            ld.text((x+tw/2,y+57),txt,font=f1,fill=WHITE+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
        line(frame,P['extra'],1350,R.POPB(40),tl,1.0)
        p=R.ease((tl-1.4)/0.3)
        if p>0:
            lay,pos=R.text_layer([("CEK ",WHITE),("KERANJANG KUNING",YEL)],R.BEBAS(84),W/2,1412,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
            bob=int(10*math.sin(tl*7)); cx=W/2+395; y=1430+bob
            ImageDraw.Draw(frame).polygon([(cx-30,y),(cx+30,y),(cx,y+40)],fill=YEL+(int(255*p),))
    R.chrome(frame,t)
    out=np.array(frame.convert('RGB'))
    for c in CUTS:
        dt=t-c
        if -0.08<=dt<0.1: out=R.glitch(out,1-abs(dt)/0.1,fi)
        if 0<=dt<0.06: out=np.clip(out.astype(int)+int(100*(1-dt/0.06)),0,255).astype(np.uint8)
        if 0<=dt<0.3:
            k_=1-dt/0.3; out=np.roll(out,(int(R.rng.integers(-12,13)*k_),int(R.rng.integers(-12,13)*k_)),(0,1))
    return out
if __name__=='__main__':
    O=D+f'out/{sys.argv[1]}'; os.makedirs(O,exist_ok=True)
    if sys.argv[2]=='preview':
        ts=[x[0]+min(1.6,(x[1]-x[0])*0.7) for x in SEG]
        ims=[Image.fromarray(render(int(x*FPS))).resize((270,480)) for x in ts]
        s=Image.new('RGB',(270*len(ims),480)); [s.paste(im,(i*270,0)) for i,im in enumerate(ims)]; s.save(O+'/contact.png')
    else:
        open(O+'/dur.txt','w').write(f"{DUR}\n"+" ".join(str(c) for c in CUTS))
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',O+'/noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
