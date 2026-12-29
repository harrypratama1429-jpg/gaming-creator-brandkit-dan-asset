import numpy as np, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS,DUR=1080,1920,30,20.0
NF=int(FPS*DUR)
FD='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/fonts/'
UP='/root/.claude/uploads/c31ae706-1256-55b2-9a6c-7dd42c22e330/'
NAVY=(8,15,32); CYAN=(0,200,255); BLUE=(36,85,255); WHITE=(255,255,255)
F=lambda n,s: ImageFont.truetype(FD+n,s)
BEBAS=lambda s:F('BebasNeue-Regular.ttf',s); RAJ=lambda s:F('Rajdhani-Bold.ttf',s)
POP=lambda s:F('Poppins-SemiBold.ttf',s); POPB=lambda s:F('Poppins-Bold.ttf',s)
def load(n): return Image.open(UP+n).convert('RGB').crop((0,708,1206,1914))
IMG_HANDS=load('5f72918c-image.png'); IMG_WHITE=load('6a22147e-image.png'); IMG_LED=load('585defac-image.png')

# background
yy,xx=np.mgrid[0:H,0:W]
g=np.clip(1-np.hypot((xx-W/2)/W,(yy-H*0.45)/H)*1.6,0,1)[...,None]
bg=np.array(NAVY)*(1-g*0.6)+np.array(BLUE)*g*0.35
grid=((xx%60<2)|(yy%60<2))
bg[grid]=bg[grid]*0.75+np.array(CYAN)*0.08
BG=bg.astype(np.uint8)
rng=np.random.default_rng(3)
lines=[(rng.uniform(0,H),rng.uniform(150,500),rng.uniform(1200,2600),rng.uniform(1,3)) for _ in range(26)]

def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def shadow_text(d_img,xy,txt,font,fill,anchor='la',sh=6):
    sh_l=Image.new('RGBA',d_img.size,(0,0,0,0)); ImageDraw.Draw(sh_l).text((xy[0]+sh//2,xy[1]+sh),txt,font=font,fill=(0,0,0,200),anchor=anchor)
    sh_l=sh_l.filter(ImageFilter.GaussianBlur(5)); d_img.alpha_composite(sh_l)
    ImageDraw.Draw(d_img).text(xy,txt,font=font,fill=fill,anchor=anchor)

def text_layer(parts,font,cx,y,scale=1.0,alpha=1.0):
    """parts: list of (text,color) on one line, centered at cx"""
    fs=int(font.size*scale); f=font.font_variant(size=fs)
    widths=[f.getlength(p) for p,_ in parts]; tw=sum(widths)
    lay=Image.new('RGBA',(W,fs+60),(0,0,0,0)); x=cx-tw/2
    for (p,c),w in zip(parts,widths):
        shadow_text(lay,(x,20),p,f,c+(int(255*alpha),)); x+=w
    if alpha<1:
        a=np.array(lay); a[...,3]=(a[...,3]*alpha).astype(np.uint8); lay=Image.fromarray(a)
    return lay,(0,int(y-20-(fs-font.size)/2))

def product(frame,img,t,dur,box=(60,500,960),z0=1.0,z1=1.12,pan=(0,0),off=(0,0)):
    x0,y0,S=box; p=t/dur; z=z0+(z1-z0)*p
    cw=img.width/z; cx=img.width*(0.5+off[0])+pan[0]*p*img.width*0.1; cy=img.height*(0.5+off[1])+pan[1]*p*img.height*0.1
    c=img.crop((cx-cw/2,cy-cw/2,cx+cw/2,cy+cw/2)).resize((S,S),Image.BICUBIC)
    # glow
    glow=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.rounded_rectangle((x0-14,y0-14,x0+S+14,y0+S+14),40,fill=CYAN+(90,)); glow=glow.filter(ImageFilter.GaussianBlur(28))
    frame.alpha_composite(glow)
    m=Image.new('L',(S,S),0); ImageDraw.Draw(m).rounded_rectangle((0,0,S-1,S-1),32,fill=255)
    frame.paste(c,(x0,y0),m)
    ImageDraw.Draw(frame).rounded_rectangle((x0,y0,x0+S,y0+S),32,outline=CYAN,width=5)
    # HUD corners
    d=ImageDraw.Draw(frame); L=60
    for (ax,ay,sx,sy) in [(x0-22,y0-22,1,1),(x0+S+22,y0-22,-1,1),(x0-22,y0+S+22,1,-1),(x0+S+22,y0+S+22,-1,-1)]:
        d.line((ax,ay,ax+sx*L,ay),fill=WHITE,width=6); d.line((ax,ay,ax,ay+sy*L),fill=WHITE,width=6)

def glitch(arr,k,seed):
    r=np.random.default_rng(seed); a=arr.copy()
    for _ in range(14):
        y=r.integers(0,H-80); h=r.integers(10,90); s=r.integers(-80,80)*k
        a[y:y+h]=np.roll(a[y:y+h],int(s),axis=1)
    o=int(18*k); out=a.copy()
    out[...,0]=np.roll(a[...,0],o,1); out[...,2]=np.roll(a[...,2],-o,1)
    return out

SCENES=[(0,3),(3,7),(7,11),(11,15),(15,20)]
CHECK=["Model jepit di belakang HP","Pakai kabel daya","Lampu LED biru"]

def headline(frame,t_in,lines,y0=250,size=150,gap=0.0):
    for i,parts in enumerate(lines):
        p=ease((t_in-i*0.12)/0.22)
        if p<=0: continue
        lay,pos=text_layer(parts,BEBAS(size),W/2,y0+i*int(size*0.92),scale=1+0.35*(1-p),alpha=p)
        frame.alpha_composite(lay,pos)

def sub(frame,t_in,txt,y=1500,size=44):
    p=ease(t_in/0.25)
    if p<=0: return
    f=POP(size); tw=f.getlength(txt)
    d=ImageDraw.Draw(frame)
    pad=26; x=W/2-tw/2
    box=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(box).rounded_rectangle((x-pad,y-14,x+tw+pad,y+size+22),18,fill=(8,15,32,int(200*p)))
    frame.alpha_composite(box)
    ImageDraw.Draw(frame).rectangle((x-pad,y-14,x-pad+8,y+size+22),fill=CYAN)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); shadow_text(lay,(x,y+int(20*(1-p))),txt,f,WHITE+(int(255*p),),sh=4); frame.alpha_composite(lay)

def kicker(frame,txt,y=200):
    f=RAJ(46); tw=f.getlength(txt); d=ImageDraw.Draw(frame)
    x=W/2-tw/2; d.rectangle((x-20,y-6,x+tw+20,y+50),fill=BLUE); d.text((x,y-4),txt,font=f,fill=WHITE)

def chrome(frame,t):
    d=ImageDraw.Draw(frame)
    d.text((48,120),"KIKO SATORU.",font=RAJ(40),fill=WHITE)
    d.rounded_rectangle((48,172,300,214),10,fill=(255,255,255,40),outline=CYAN,width=2)
    d.text((62,176),"IKLAN · AFFILIATE",font=POPB(24),fill=CYAN)

def render(fi):
    t=fi/FPS
    arr=BG.copy(); frame=Image.fromarray(arr).convert('RGBA'); d=ImageDraw.Draw(frame)
    # speed lines
    for (y,ln,sp,wd) in lines:
        x=(t*sp+y*7)%(W+ln*2)-ln; yy_=y
        d.line((x,yy_,x+ln,yy_),fill=CYAN+(70,),width=int(wd))
    si=[i for i,(a,b) in enumerate(SCENES) if a<=t<b]; si=si[0] if si else 4
    a,b=SCENES[si]; tl=t-a
    if si==0:
        product(frame,IMG_HANDS,tl,3,box=(130,660,820),z0=1.35,z1=1.15)
        kicker(frame,"GAMING GEAR",y=262)
        headline(frame,tl-0.1,[[("HP ",WHITE),("PANAS",CYAN)],[("PAS PUSH RANK?",WHITE)]],y0=340,size=140)
    elif si==1:
        product(frame,IMG_LED,tl,4,z0=1.3,z1=1.45,pan=(0.2,0),off=(0.05,-0.12))
        headline(frame,tl,[[("KIPAS ",CYAN),("PENDINGIN HP",WHITE)]],y0=300,size=130)
        sub(frame,tl-0.5,"Gear buat nemenin sesi ranked")
    elif si==2:
        product(frame,IMG_WHITE,tl,4,box=(170,470,740),z0=1.0,z1=1.1)
        headline(frame,tl,[[("CEK ",WHITE),("FITURNYA",CYAN)]],y0=300,size=130)
        for i,c in enumerate(CHECK):
            p=ease((tl-0.8-i*1.0)/0.2)
            if p<=0: continue
            y=1262+i*90; f=POP(42); tw=f.getlength(c)+90
            x=W/2-tw/2+int(60*(1-p))
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            ld.rounded_rectangle((x-20,y-12,x+tw+10,y+64),16,fill=(8,15,32,int(225*p)),outline=CYAN+(int(255*p),),width=3)
            ld.rounded_rectangle((x,y+4,x+44,y+48),10,fill=CYAN+(int(255*p),))
            ld.line((x+10,y+26,x+20,y+37,x+35,y+14),fill=NAVY+(int(255*p),),width=6)
            ld.text((x+64,y),c,font=f,fill=WHITE+(int(255*p),))
            frame.alpha_composite(lay)
    elif si==3:
        product(frame,IMG_HANDS,tl,4,z0=1.0,z1=1.18,pan=(-0.2,0))
        headline(frame,tl,[[("BUAT ",WHITE),("GAMER HP",CYAN)]],y0=300,size=130)
        sub(frame,tl-0.5,"Cek ukuran HP lo di deskripsi produk")
    else:
        product(frame,IMG_LED,tl,5,box=(320,300,440),z0=1.3,z1=1.4,off=(0.05,-0.12))
        headline(frame,tl,[[("CEK",WHITE)],[("KERANJANG",CYAN)],[("KUNING",CYAN)]],y0=895,size=150)
        p=ease((tl-0.6)/0.3)
        if p>0:
            bob=int(18*math.sin(tl*7))
            d=ImageDraw.Draw(frame); cx=W/2; y=1385+bob
            d.polygon([(cx-55,y),(cx+55,y),(cx,y+70)],fill=(255,214,0,int(255*p)))
            sub(frame,tl-0.9,"Harga & spesifikasi lengkap di sana",y=1475,size=40)
        if tl>2.2:
            p2=ease((tl-2.2)/0.3)
            lay,pos=text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],RAJ(56),W/2,800,alpha=p2)
            frame.alpha_composite(lay,pos)
    chrome(frame,t)
    out=np.array(frame.convert('RGB'))
    # shake on impacts
    for s0 in [0.0,15.0]:
        if s0<=t<s0+0.3:
            k=1-(t-s0)/0.3; out=np.roll(out,(int(rng.integers(-14,15)*k),int(rng.integers(-14,15)*k)),(0,1))
    # glitch at boundaries
    for s0 in [3.0,7.0,11.0,15.0]:
        dt=t-s0
        if -0.1<=dt<0.13: out=glitch(out,1-abs(dt)/0.13,fi)
        if 0<=dt<0.07: out=np.clip(out.astype(int)+int(120*(1-dt/0.07)),0,255).astype(np.uint8)
    # fade out end
    if t>DUR-0.6: out=(out*max(0,(DUR-t)/0.6)).astype(np.uint8)
    return out

if __name__=='__main__':
    if sys.argv[1]=='preview':
        for ts in map(float,sys.argv[2:]):
            Image.fromarray(render(int(ts*FPS))).save(f'prev_{ts}.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','video_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
