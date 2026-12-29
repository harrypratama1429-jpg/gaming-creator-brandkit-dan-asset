import sys, math, subprocess, numpy as np, os
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko'); sys.path.insert(0,S+'kiko4')
import render as R
import render3 as B
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS=1080,1920,30; D=S+'kiko17/'; Z=S+'kiko6/zip/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0); RED=(255,70,90)
def sq(p):
    im=Image.open(p).convert('RGB'); s=min(im.size); return im.crop((0,0,s,s))
P2=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.14 (1).jpeg'); P3=sq(Z+'WhatsApp Image 2026-12-04 at 13.01.15.jpeg')
_p1=Image.open(Z+'WhatsApp Image 2026-12-04 at 13.01.14.jpeg').convert('RGB').crop((40,260,1130,1000))
P1=Image.new('RGB',(1090,1090),(255,255,255)); P1.paste(_p1,(0,(1090-740)//2))
THUMB=P2.resize((112,112),Image.LANCZOS)
F1=S+'batch/f1/'; F2=S+'batch/f2/'; F4=S+'batch/f4/'
def fr(d,t): return Image.open(d+'%04d.jpg'%max(1,int(t*FPS)+1)).convert('RGB')
# (start,end,kind,src_t, caption)
SEG=[(0,3.2,'ZOOM',('F1',5.0),[("KIMMY ",WHITE),("SPAM SKILL",YEL)]),
     (3.2,6.0,'ZOOM',('F4',27.0),[("JEMPOL ",WHITE),("KERJA RODI",CYAN)]),
     (6.0,8.4,'PROD',0,[("MAKANYA ",WHITE),("PAKE INI",CYAN)]),
     (8.4,12.0,'END',0,None)]
DUR=12.0; NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
def cap(frame,parts,y,tl,size=92):
    p=R.ease(tl/0.18)
    if p<=0: return
    f=R.POPB(size); tw=sum(f.getlength(t) for t,_ in parts)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); x=W/2-tw/2
    for t,c in parts:
        d.text((x,y),t,font=f,fill=c+(255,),stroke_width=9,stroke_fill=(0,0,0,255)); x+=f.getlength(t)
    sc=1+0.25*(1-p)
    if sc!=1:
        lay=lay.resize((int(W*sc),int(H*sc))); ox=(lay.width-W)//2; oy=int((y+size/2)*(sc-1))
        lay=lay.crop((ox,oy,ox+W,oy+H))
    frame.alpha_composite(lay)
def chip(frame,t,y=1600):
    p=R.ease(t/0.4); f1=R.BEBAS(50); f2=R.POPB(28); w,h=720,124; x=int(W/2-w/2+(1-p)*-W)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x,y,x+w,y+h),22,fill=(8,15,32,225),outline=CYAN,width=3)
    lay.paste(THUMB.resize((100,100)),(x+12,y+12))
    d.text((x+128,y+14),"SARUNG JEMPOL AP KING",font=f1,fill=WHITE); d.text((x+130,y+74),"Cek keranjang kuning",font=f2,fill=YEL)
    ax=x+130+f2.getlength("Cek keranjang kuning")+16; ay=y+82+int(5*math.sin(t*7))
    d.polygon([(ax,ay),(ax+28,ay),(ax+14,ay+22)],fill=YEL); frame.alpha_composite(lay)
def ask(frame,tl):
    p=R.ease(tl/0.3); a=int(255*p); x0,y0=480,int(1296+(1-p)*30); x1,y1=1044,1476
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x0,y0,x1,y1),26,fill=(255,255,255,int(245*p)))
    d.polygon([(x0+2,y0+70),(x0-34,y0+95),(x0+2,y0+120)],fill=(255,255,255,int(245*p)))
    f=R.POPB(36); cx=(x0+x1)//2
    d.text((cx,y0+42),"Hero lo yang bikin",font=f,fill=(10,15,30,a),anchor='mm')
    d.text((cx,y0+86),"jempol capek apa?",font=f,fill=(10,15,30,a),anchor='mm')
    d.text((cx,y0+142),"KOMEN DI BAWAH",font=R.BEBAS(58),fill=(36,85,255,a),anchor='mm')
    frame.alpha_composite(lay)
def tag(frame):
    d=ImageDraw.Draw(frame); f=R.POPB(22); txt="IKLAN · AFFILIATE"; tw=f.getlength(txt)
    d.rounded_rectangle((40,120,40+tw+24,154),12,fill=(0,0,0,150)); d.text((52,124),txt,font=f,fill=(230,235,245))
    d.text((W-40,137),"@kikosatoru35",font=R.POPB(26),fill=(255,255,255,200),anchor='rm')
def blurbg(img):
    b=img.resize((W,H)).filter(ImageFilter.GaussianBlur(30)); a=np.array(b).astype(np.float32)*0.45
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')
def render(fi):
    t=fi/FPS; a,b,k,s0,c=[s for s in SEG if s[0]<=t<s[1]][0]; tl=t-a
    if k=='FACE':
        im=fr(F2,s0+tl).crop((24,34,696,516))   # drop frame border
        frame=blurbg(im); z=1.12+0.06*tl/(b-a)
        w=int(W*z); h=int(w*im.height/im.width); big=im.resize((w,h))
        frame.paste(big.crop(((w-W)//2,0,(w-W)//2+W,min(h,1300))),(0,420))
        cap(frame,c,250,tl-0.05,110)
    elif k=='ZOOM':
        src=fr({'F1':F1,'F4':F4}[s0[0]],s0[1]+tl); g=src.crop((0,100,720,444)); cam=src.crop((0,444,200,540))
        frame=blurbg(g); z=2.35+0.15*tl/(b-a)
        gw,gh=int(720*z),int(344*z); gz=g.resize((gw,gh),Image.BICUBIC)
        cx=gw//2; frame.paste(gz.crop((cx-W//2,0,cx+W//2,gh)),(0,(H-gh)//2-80))
        cz=cam.resize((400,192)); d=ImageDraw.Draw(frame)
        frame.paste(cz,(40,1290)); d.rounded_rectangle((36,1286,444,1486),14,outline=CYAN,width=5)
        cap(frame,c,250,tl if a>0 else tl+1,96)
        if t>=4.0: chip(frame,t-4.0)
        if 2.0<=t<6.0: ask(frame,t-2.0)
    elif k=='PROD':
        frame=blurbg(P2)
        p=R.ease(tl/0.3); s=int(880*(0.9+0.1*p)+40*tl/(b-a)); im=P2.resize((s,s))
        m=Image.new('L',(s,s),0); ImageDraw.Draw(m).rounded_rectangle((0,0,s,s),40,fill=255)
        frame.paste(im,((W-s)//2,500+(880-s)//2),m)
        cap(frame,c,280,tl,96)
        lay,pos=R.text_layer([("2 sarung + ",WHITE),("pouch carbon",CYAN)],R.POPB(44),W/2,1430,alpha=R.ease((tl-0.4)/0.3)); frame.alpha_composite(lay,pos)
        chip(frame,9,y=1600)
    else:
        frame=B.bg(t)
        cap(frame,[("HERO LO YANG",WHITE)],200,tl,84); cap(frame,[("BIKIN JEMPOL ",WHITE),("CAPEK?",YEL)],310,tl-0.12,84)
        lay,pos=R.text_layer([("jawab di komen 👇".replace('👇',''),(210,220,240))],R.POPB(40),W/2,430,alpha=R.ease((tl-0.4)/0.3)); frame.alpha_composite(lay,pos)
        box=(240,520,600); seg=1.3
        j=min(2,int(tl/seg)); R.product(frame,[P2,P1,P3][j],tl-j*seg,seg,box=box,z0=1.0,z1=1.07)
        p=R.ease((tl-0.5)/0.35)
        if p>0:
            f1=R.BEBAS(80); txt="SARUNG JEMPOL AP KING"; tw=f1.getlength(txt)+70
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay); x=W/2-tw/2+(1-p)*-300; y=1190
            ld.rounded_rectangle((x,y,x+tw,y+104),22,fill=(36,85,255,int(240*p)),outline=CYAN+(int(255*p),),width=5)
            ld.text((x+tw/2,y+55),txt,font=f1,fill=WHITE+(int(255*p),),anchor='mm'); frame.alpha_composite(lay)
        lay,pos=R.text_layer([("+ Bonus ",WHITE),("pouch carbon",CYAN)],R.POPB(40),W/2,1310,alpha=R.ease((tl-0.9)/0.3)); frame.alpha_composite(lay,pos)
        p=R.ease((tl-1.2)/0.3)
        if p>0:
            lay,pos=R.text_layer([("CEK ",WHITE),("KERANJANG KUNING",YEL)],R.BEBAS(84),W/2,1372,scale=1+0.3*(1-p),alpha=p); frame.alpha_composite(lay,pos)
            bob=int(10*math.sin(tl*7)); cx=W/2+395; y=1390+bob
            ImageDraw.Draw(frame).polygon([(cx-30,y),(cx+30,y),(cx,y+40)],fill=YEL+(int(255*p),))
    tag(frame)
    out=np.array(frame.convert('RGB'))
    for s in CUTS:
        dt=t-s
        if 0<=dt<0.05: out=np.clip(out.astype(int)+int(80*(1-dt/0.05)),0,255).astype(np.uint8)
        if 0<=dt<0.2:
            k_=1-dt/0.2; out=np.roll(out,(int(R.rng.integers(-10,11)*k_),int(R.rng.integers(-10,11)*k_)),(0,1))
    return out
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((270,480)) for x in sys.argv[2:]]
        s=Image.new('RGB',(270*len(ims),480)); [s.paste(im,(i*270,0)) for i,im in enumerate(ims)]; s.save(D+'contact.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
