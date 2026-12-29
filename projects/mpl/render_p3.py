import sys, math, subprocess, numpy as np, os
S='/tmp/claude-0/-home-user/c31ae706-1256-55b2-9a6c-7dd42c22e330/scratchpad/'
sys.path.insert(0,S+'kiko')
import render as R
from PIL import Image, ImageDraw
W,H,FPS=1080,1920,30; D=S+'mpl/'
CYAN,WHITE,NAVY=R.CYAN,R.WHITE,R.NAVY; YEL=(255,214,0)
OV=Image.open(D+'dl/overlay.png').convert('RGBA'); OVY=1420; GY=380; GH=1023
V=sys.argv[1]
if V=='A':
    SEG=[(0,2.5,'2',29),(2.5,6,'2',17),(6,10,'2',21),(10,15,'2',33),(15,19,'1',46),(19,23,'2',40),(23,24,'2',28.3)]
    DUR=24.0
else:
    SEG=[(0,17,'1',22),(17,20,'1',46)]
    DUR=20.0
NF=int(DUR*FPS); CUTS=[s[0] for s in SEG[1:]]
BG=(R.BG if isinstance(R.BG,Image.Image) else Image.fromarray(R.BG)).convert('RGBA')
N={c:len(os.listdir(D+'g'+c)) for c in '12'}
def fr(c,t): return Image.open(D+f'g{c}/%04d.jpg'%min(N[c],int(t*FPS)+1)).convert('RGBA')
def chrome(frame):
    d=ImageDraw.Draw(frame)
    d.text((48,168),"KIKO SATORU.",font=R.RAJ(40),fill=WHITE)
    f=R.POPB(22); d.rounded_rectangle((48,216,48+f.getlength("#MPLS18 · MLBB")+28,252),17,fill=CYAN); d.text((62,220),"#MPLS18 · MLBB",font=f,fill=NAVY)
    d.rounded_rectangle((W-230,170,W-48,228),14,fill=YEL); d.text((W-139,201),"PART 3",font=R.BEBAS(46),fill=NAVY,anchor='mm')
def render(fi):
    t=fi/FPS; frame=BG.copy()
    a,b,c,s0=[s for s in SEG if s[0]<=t<s[1]][0]; tl=t-a
    img=fr(c,s0+tl); z=1.0+0.04*tl/(b-a)
    if tl<0.25 and a>0: z+=0.07*(1-tl/0.25)
    if z>1:
        w2,h2=int(W*z),int(GH*z); img=img.resize((w2,h2)).crop(((w2-W)//2,(h2-GH)//2,(w2-W)//2+W,(h2-GH)//2+GH))
    frame.alpha_composite(img,(0,GY))
    d=ImageDraw.Draw(frame); d.rectangle((0,GY-4,W,GY),fill=CYAN); d.rectangle((0,GY+GH,W,GY+GH+4),fill=CYAN)
    if V=='A':
        if t<19: R.headline(frame,t-0.15,[[("2 MUSIM ",WHITE),("BERTURUT-TURUT",YEL)]],y0=278,size=80)
        else:
            R.headline(frame,t-19,[[("JUARA MPL S19 ",WHITE),("SIAPA?",YEL)]],y0=278,size=80)
            R.sub(frame,t-19.3,"Komen tim jagoan lo di bawah",y=GY+GH-90,size=40)
        if 2.5<=t<19: R.sub(frame,t-2.7,"Bigetron by Vitality · Juara MPL ID S18",y=GY+GH-90,size=34)
    else:
        if t<15: R.headline(frame,t-0.1,[[("GAME 7. ",WHITE),("WAR TERAKHIR.",CYAN)]],y0=278,size=80)
        else: R.headline(frame,t-15,[[("BTR ",WHITE),("JUARA!",YEL)]],y0=270,size=96)
        if t>=17.3: R.sub(frame,t-17.3,"Lo nonton live-nya gak? Komen di bawah",y=GY+GH-90,size=40)
    chrome(frame)
    out=np.array(frame.convert('RGB'))
    for s in CUTS:
        dt=t-s
        if 0<=dt<0.06: out=np.clip(out.astype(int)+int(110*(1-dt/0.06)),0,255).astype(np.uint8)
        if -0.06<=dt<0.08: out=R.glitch(out,(1-abs(dt)/0.08)*0.6,fi)
    img=Image.fromarray(out).convert('RGBA'); img.alpha_composite(OV,(0,OVY))
    return np.array(img.convert('RGB'))
if __name__=='__main__':
    if sys.argv[2]=='preview':
        ims=[Image.fromarray(render(int(float(x)*FPS))).resize((360,640)) for x in sys.argv[3:]]
        s=Image.new('RGB',(360*len(ims),640)); [s.paste(im,(i*360,0)) for i,im in enumerate(ims)]; s.save(D+f'contact_p3{V}.png')
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',D+f'p3{V}_noaudio.mp4'],stdin=subprocess.PIPE)
        for fi in range(NF): p.stdin.write(render(fi).tobytes())
        p.stdin.close(); p.wait()
