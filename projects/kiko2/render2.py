import sys, math, subprocess, numpy as np
sys.path.insert(0,'/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko')
import render as R
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS,DUR=1080,1920,30,20.0; NF=int(FPS*DUR)
D='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko2/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY
cache={}
def src(clip,t):
    i=min(240,max(1,int(round(t*24))+1)); k=(clip,i)
    if k not in cache:
        if len(cache)>60: cache.clear()
        cache[k]=Image.open(f'{D}{clip}/{i:04d}.jpg').convert('RGB').resize((W,H),Image.BICUBIC)
    return cache[k]
yy,xx=np.mgrid[0:H,0:W]
VIG=(1-0.45*np.clip(np.hypot((xx-W/2)/(W*0.75),(yy-H/2)/(H*0.7))-0.35,0,1))[...,None]
TINT=np.array([0.95,1.0,1.07])
def grade(img,zoom=1.0,shift=(0,0)):
    if zoom!=1.0:
        cw,ch=W/zoom,H/zoom; cx,cy=W/2+shift[0],H/2+shift[1]
        img=img.crop((cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2)).resize((W,H),Image.BILINEAR)
    a=np.asarray(img).astype(np.float32)
    a=(a-128)*1.08+128
    a=a*TINT*VIG
    return np.clip(a,0,255).astype(np.uint8)
# scenes: (start,end,clip,src_start,speed,zoom0,zoom1)
SC=[(0.0,4.0,'hot',3.0,1.25,1.12,1.0),
    (4.0,7.6,'fan',0.0,1.25,1.0,1.06),
    (7.6,9.6,'fan',4.5,1.0,1.0,1.12),
    (9.6,13.6,'fan',6.5,0.875,1.05,1.0)]
def kicker_at(frame,txt,y):
    R.kicker(frame,txt,y=y)
def ai_tag(frame):
    d=ImageDraw.Draw(frame); f=R.POPB(22); txt="VISUAL AI · ILUSTRASI"
    d.rounded_rectangle((48,226,48+f.getlength(txt)+28,262),10,fill=(8,15,32,170))
    d.text((62,229),txt,font=f,fill=(255,255,255,230))
def render(fi):
    t=fi/FPS
    sc=[s for s in SC if s[0]<=t<s[1]]
    if sc:
        a,b,clip,s0,sp,z0,z1=sc[0]; tl=t-a; p=tl/(b-a)
        z=z0+(z1-z0)*p
        # snap zoom on LED-on moment & smoke
        if clip=='fan' and a==4.0 and 2.3<=tl<2.6: z*=1+0.12*(1-(tl-2.3)/0.3)
        base=grade(src(clip,s0+tl*sp),z)
        frame=Image.fromarray(base).convert('RGBA')
        # bottom/top gradient for text legibility
        ov=np.zeros((H,W,4),np.uint8); g=np.clip((yy-900)/500,0,1)*np.clip((1560-yy)/200,0,1)
        ov[...,3]=(g*150).astype(np.uint8); ov[...,:3]=NAVY
        frame.alpha_composite(Image.fromarray(ov,'RGBA'))
        if a==0.0:
            R.kicker(frame,"GAMING GEAR",y=930)
            R.headline(frame,tl-0.1,[[("HP ",WHITE),("PANAS",CYAN)],[("PAS PUSH RANK?",WHITE)]],y0=1010,size=140)
        elif a==4.0:
            if tl<2.3: R.headline(frame,tl,[[("KIPAS ",CYAN),("PENDINGIN HP",WHITE)]],y0=1180,size=120)
            else: R.headline(frame,tl-2.3,[[("JEPIT. ",WHITE),("COLOK. ",WHITE),("NYALA.",CYAN)]],y0=1180,size=120)
        elif a==7.6:
            R.headline(frame,tl,[[("LED ",WHITE),("BIRU",CYAN)]],y0=1180,size=130)
        else:
            R.headline(frame,tl,[[("MABAR ",WHITE),("LANJUT",CYAN)]],y0=1150,size=130)
            R.sub(frame,tl-0.6,"Gear buat nemenin sesi ranked",y=1320)
        ai_tag(frame)
    elif t<16.6:
        tl=t-13.6
        frame=Image.fromarray(R.BG.copy()).convert('RGBA'); d=ImageDraw.Draw(frame)
        for (y,ln,spd,wd) in R.lines:
            x=(t*spd+y*7)%(W+ln*2)-ln; d.line((x,y,x+ln,y),fill=CYAN+(70,),width=int(wd))
        R.product(frame,R.IMG_LED,tl,3,box=(140,560,800),z0=1.3,z1=1.42,off=(0.05,-0.12))
        R.headline(frame,tl,[[("PRODUK ",WHITE),("ASLINYA",CYAN)]],y0=330,size=130)
        R.sub(frame,tl-0.5,"Cek varian & ukuran di keranjang",y=1430,size=40)
    else:
        tl=t-16.6
        frame=Image.fromarray(R.BG.copy()).convert('RGBA'); d=ImageDraw.Draw(frame)
        for (y,ln,spd,wd) in R.lines:
            x=(t*spd+y*7)%(W+ln*2)-ln; d.line((x,y,x+ln,y),fill=CYAN+(70,),width=int(wd))
        R.product(frame,R.IMG_LED,tl,3.4,box=(320,300,440),z0=1.3,z1=1.4,off=(0.05,-0.12))
        R.headline(frame,tl,[[("CEK",WHITE)],[("KERANJANG",CYAN)],[("KUNING",CYAN)]],y0=895,size=150)
        p=R.ease((tl-0.6)/0.3)
        if p>0:
            bob=int(18*math.sin(tl*7)); cx=W/2; y=1385+bob
            ImageDraw.Draw(frame).polygon([(cx-55,y),(cx+55,y),(cx,y+70)],fill=(255,214,0,int(255*p)))
            R.sub(frame,tl-0.9,"Harga & spesifikasi lengkap di sana",y=1475,size=40)
        if tl>1.6:
            lay,pos=R.text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],R.RAJ(56),W/2,800,alpha=R.ease((tl-1.6)/0.3))
            frame.alpha_composite(lay,pos)
    R.chrome(frame,t)
    out=np.array(frame.convert('RGB'))
    for s0,dur,amp in [(0.0,0.3,14),(0.8,0.35,18),(16.6,0.3,14)]:
        if s0<=t<s0+dur:
            k=1-(t-s0)/dur; out=np.roll(out,(int(R.rng.integers(-amp,amp+1)*k),int(R.rng.integers(-amp,amp+1)*k)),(0,1))
    for s0 in [4.0,7.6,9.6,13.6,16.6]:
        dt=t-s0
        if -0.1<=dt<0.13: out=R.glitch(out,1-abs(dt)/0.13,fi)
        if 0<=dt<0.07: out=np.clip(out.astype(int)+int(120*(1-dt/0.07)),0,255).astype(np.uint8)
    if t>DUR-0.6: out=(out*max(0,(DUR-t)/0.6)).astype(np.uint8)
    return out
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[2:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact2.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'video_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
