import sys, math, subprocess, numpy as np
sys.path.insert(0,'/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko')
import render as R
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30
D='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/kiko5/'
CYAN,WHITE,NAVY,BLUE=R.CYAN,R.WHITE,R.NAVY,R.BLUE; YEL=(255,214,0)
GEND=46.7; DUR=GEND+7.0; NF=int(DUR*FPS); NSRC=1401
Y0=650
IMGD='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/images/'
_p1=Image.open(IMGD+'1.jpg').convert('RGB').crop((40,260,1130,1000))
P1=Image.new('RGB',(1090,1090),(255,255,255)); P1.paste(_p1,(0,(1090-740)//2))
P2=Image.open(IMGD+'2.jpg').convert('RGB').crop((0,0,1162,1162))
def gframe(t):
    i=min(NSRC,max(1,int(t*30)+1)); return Image.open(f'{D}fr/{i:04d}.jpg').convert('RGBA')
LADDER=[("LEGENDARY",31.0),("DOUBLE",32.0),("TRIPLE",33.5),("MANIAC",39.0),("SAVAGE",44.75)]
def ladder(frame,t):
    f=R.RAJ(40); d=ImageDraw.Draw(frame)
    n=len(LADDER); gap=14; ws=[f.getlength(x)+36 for x,_ in LADDER]; tot=sum(ws)+gap*(n-1)
    x=W/2-tot/2; y=1290
    for (name,t0),w in zip(LADDER,ws):
        on=t>=t0; just=on and t-t0<0.4
        col=(YEL if name=="SAVAGE" else CYAN) if on else (60,80,120)
        sc=1+0.25*(1-(t-t0)/0.4) if just else 1
        cx=x+w/2; hw=w*sc/2; hh=30*sc
        d.rounded_rectangle((cx-hw,y+30-hh,cx+hw,y+30+hh),12,fill=(8,15,32,230),outline=col,width=4 if on else 2)
        ff=f.font_variant(size=int(40*sc)); d.text((cx,y+30),name,font=ff,fill=col if on else (110,130,170),anchor='mm')
        x+=w+gap
def render(fi):
    t=fi/FPS
    if t<GEND:
        frame=Image.fromarray(R.BG.copy()).convert('RGBA'); d=ImageDraw.Draw(frame)
        for (y,ln,spd,wd) in R.lines:
            x=(t*spd+y*7)%(W+ln*2)-ln; d.line((x,y,x+ln,y),fill=CYAN+(60,),width=int(wd))
        g=gframe(t)
        z=1.0
        for t0 in [6.0,33.5,39.0]:
            if t0<=t<t0+0.3: z=1+0.06*(1-(t-t0)/0.3)
        if 44.75<=t<45.15: z=1+0.12*(1-(t-44.75)/0.4)
        if z!=1.0:
            w,h=int(1080*z),int(608*z); g=g.resize((w,h),Image.BILINEAR).crop(((w-1080)//2,(h-608)//2,(w-1080)//2+1080,(h-608)//2+608))
        frame.alpha_composite(g,(0,Y0))
        # frame lines + cover CapCut marks
        d=ImageDraw.Draw(frame)
        d.line((0,Y0-3,W,Y0-3),fill=CYAN,width=4); d.line((0,Y0+608+2,W,Y0+608+2),fill=CYAN,width=4)
        if t<4.2:
            d.rounded_rectangle((850,Y0+4,W-6,Y0+66),12,fill=NAVY+(245,)); d.text((965,Y0+35),"SATORU HIGHLIGHTS",font=R.RAJ(26),fill=CYAN,anchor='mm')
        d.rounded_rectangle((6,Y0+514,250,Y0+580),12,fill=NAVY+(245,),outline=CYAN,width=2); d.text((128,Y0+547),"KIKO SATORU.",font=R.RAJ(32),fill=WHITE,anchor='mm')
        if t<2.0:
            R.kicker(frame,"SATORU HIGHLIGHTS",y=300)
            R.headline(frame,t-0.1,[[("NONTON ",WHITE),("SAMPE",CYAN)],[("AKHIR...",WHITE)]],y0=380,size=125)
        elif t<9.0:
            if t<4.0: R.headline(frame,t-2.0,[[("KILLING ",WHITE),("SPREE",CYAN)]],y0=420,size=130)
            elif t<6.0: R.headline(frame,t-4.0,[[("DOUBLE ",WHITE),("KILL",CYAN)]],y0=420,size=130)
            else: R.headline(frame,t-6.0,[[("TRIPLE ",WHITE),("KILL",CYAN)]],y0=420,size=140)
        elif 20.0<=t<25.0:
            R.headline(frame,t-20.0,[[("TERUS ",WHITE),("BURU",CYAN)]],y0=420,size=130)
        elif 28.0<=t<31.0:
            R.headline(frame,t-28.0,[[("WAR ",WHITE),("DIMULAI",CYAN)]],y0=420,size=130)
        elif t>=31.0:
            cur=[n for n,t0 in LADDER if t>=t0][-1]; t0=dict(LADDER)[cur]
            col=YEL if cur=="SAVAGE" else CYAN
            R.headline(frame,t-t0,[[(cur+("!!" if cur=="SAVAGE" else ""),col)]],y0=400,size=170 if cur=="SAVAGE" else 140)
        if t>=31.0: ladder(frame,t)
    else:
        tl=t-GEND
        frame=Image.fromarray(R.BG.copy()).convert('RGBA'); d=ImageDraw.Draw(frame)
        for (y,ln,spd,wd) in R.lines:
            x=(t*spd+y*7)%(W+ln*2)-ln; d.line((x,y,x+ln,y),fill=CYAN+(60,),width=int(wd))
        R.headline(frame,tl,[[("SAVAGE",YEL),(" BUTUH",WHITE)],[("JEMPOL YANG ",WHITE),("PEDE",CYAN)]],y0=262,size=104)
        if tl>2.5:
            lay,pos=R.text_layer([("PLAY SMART. ",WHITE),("PLAY HARD.",CYAN)],R.RAJ(42),W/2,458,alpha=R.ease((tl-2.5)/0.3))
            frame.alpha_composite(lay,pos)
        if tl>0.25:
            box=(215,530,650)
            if tl<3.6: R.product(frame,P2,tl,3.6,box=box,z0=1.0,z1=1.12,pan=(0.2,0))
            else:
                R.product(frame,P1,tl-3.6,3.4,box=box,z0=1.0,z1=1.08)
                if tl<3.9:
                    k=1-(tl-3.6)/0.3; a=np.array(frame); 
                    frame=Image.fromarray(np.clip(a.astype(int)+int(90*k),0,255).astype(np.uint8),'RGBA')
        p=R.ease((tl-0.9)/0.35)
        if p>0:
            f1=R.BEBAS(84); txt="SARUNG JEMPOL AP KING"; tw=f1.getlength(txt)+70
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            x=W/2-tw/2+(1-p)*-300; y=1215
            ld.rounded_rectangle((x,y,x+tw,y+108),22,fill=(36,85,255,int(240*p)),outline=CYAN+(int(255*p),),width=5)
            ld.text((x+tw/2,y+57),txt,font=f1,fill=WHITE+(int(255*p),),anchor='mm')
            frame.alpha_composite(lay)
        p=R.ease((tl-1.3)/0.3)
        if p>0:
            lay,pos=R.text_layer([("+ Bonus ",WHITE),("pouch carbon",CYAN)],R.POPB(40),W/2,1338,alpha=p)
            frame.alpha_composite(lay,pos)
        p=R.ease((tl-1.8)/0.3)
        if p>0:
            lay,pos=R.text_layer([("CEK ",WHITE),("KERANJANG KUNING",YEL)],R.BEBAS(84),W/2,1400,scale=1+0.3*(1-p),alpha=p)
            frame.alpha_composite(lay,pos)
            bob=int(10*math.sin(tl*7)); cx=W/2+395; y=1418+bob
            ImageDraw.Draw(frame).polygon([(cx-30,y),(cx+30,y),(cx,y+40)],fill=YEL+(int(255*p),))
    R.chrome(frame,t)
    out=np.array(frame.convert('RGB'))
    for s0,dur,amp in [(6.0,0.25,10),(33.5,0.25,10),(39.0,0.3,12),(44.75,0.4,18),(GEND,0.3,14)]:
        if s0<=t<s0+dur:
            k=1-(t-s0)/dur; out=np.roll(out,(int(R.rng.integers(-amp,amp+1)*k),int(R.rng.integers(-amp,amp+1)*k)),(0,1))
    dt=t-GEND
    if -0.1<=dt<0.12: out=R.glitch(out,1-abs(dt)/0.12,fi)
    if 0<=dt<0.07: out=np.clip(out.astype(int)+int(120*(1-dt/0.07)),0,255).astype(np.uint8)
    if t>DUR-0.6: out=(out*max(0,(DUR-t)/0.6)).astype(np.uint8)
    return out
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[2:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+'contact4.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+'video_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
