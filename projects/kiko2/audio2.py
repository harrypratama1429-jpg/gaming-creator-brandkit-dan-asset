import numpy as np, wave, sys
SR=44100; DUR=20.0; BPM=140; B=60/BPM
N=int(SR*DUR); mix=np.zeros(N); sfx=np.zeros(N)
t_all=np.arange(N)/SR
rng=np.random.default_rng(7)
def add(buf,start,sig,g=1.0):
    i=int(start*SR); j=min(N,i+len(sig))
    if i<N: buf[i:j]+=g*sig[:j-i]
def kick():
    t=np.arange(int(0.35*SR))/SR
    f=45+120*np.exp(-t*30); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*9)
def clap():
    t=np.arange(int(0.2*SR))/SR
    n=rng.standard_normal(len(t))
    # bandish: diff noise
    n=np.diff(np.concatenate([[0],n]))
    env=np.exp(-t*25)+0.5*np.exp(-((t-0.012)*400)**2)
    return n*env*0.5
def hat(open_=False):
    t=np.arange(int((0.12 if open_ else 0.04)*SR))/SR
    n=np.diff(np.concatenate([[0],rng.standard_normal(len(t))]))
    return n*np.exp(-t*(30 if open_ else 120))*0.25
def cowbell(f):
    t=np.arange(int(0.3*SR))/SR
    s=np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.48*t))
    return s*np.exp(-t*12)*0.12
def b808(f,dur):
    t=np.arange(int(dur*SR))/SR
    fr=f*(1+0.6*np.exp(-t*40))
    s=np.tanh(2.2*np.sin(2*np.pi*np.cumsum(fr)/SR))
    return s*np.minimum(1,t*200)*np.exp(-t*1.6)*0.55
def impact():
    t=np.arange(int(1.2*SR))/SR
    f=30+90*np.exp(-t*12)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.5)
    n=rng.standard_normal(len(t))*np.exp(-t*18)*0.3
    return np.tanh(1.5*(s+n))
def whoosh(d=0.6):
    t=np.arange(int(d*SR))/SR
    n=rng.standard_normal(len(t))
    # simple moving lowpass with rising cutoff via varying window
    out=np.zeros_like(n); acc=0
    for k in range(len(n)):
        a=0.02+0.5*(t[k]/d)**2
        acc+=a*(n[k]-acc); out[k]=acc
    env=np.sin(np.pi*t/d)**2
    return out*env*1.4
# beat: start music after hook impact at 0
nb=int(DUR/B)+1
mel=[0,0,7,0,5,0,3,2]  # semitone pattern for cowbell
root=55*2**(5/12)  # D
for b in range(nb):
    st=b*B
    if st>=DUR-0.3: break
    bar=b//4; pos=b%4
    if pos in (0,2) or (pos==3 and bar%2==1): add(mix,st,kick(),0.9)
    if pos in (1,3): add(mix,st,clap(),0.8)
    for h in range(2): add(mix,st+h*B/2,hat(h==1 and pos==3),1)
    if b%2==0 and st<15.0 or (15.0<=st):
        pass
    # cowbell 8ths melody
    for h in range(2):
        idx=(b*2+h)%8
        add(mix,st+h*B/2,cowbell(587*2**(mel[idx]/12)),1)
    if pos==0:
        add(mix,st,b808(root*(2**(-2/12) if bar%2 else 1),B*3.8),1)
CUTS=[4.0,7.6,9.6,13.6,16.6]
for x in CUTS:
    i=int((x-0.25)*SR); j=int(x*SR); mix[i:j]*=np.linspace(1,0.25,j-i)
for x in CUTS[:-1]: add(sfx,x-0.45,whoosh(0.55),0.6)
add(sfx,0.0,impact(),0.9); add(sfx,16.6,impact(),0.9); add(sfx,16.15,whoosh(0.5),0.6)
add(sfx,0.8,impact()[:int(0.5*SR)],0.5)
def rise(d=0.5):
    t=np.arange(int(d*SR))/SR
    return np.sin(2*np.pi*(300*t+1800*t*t))*np.minimum(1,t*20)*np.exp(-((t-d*0.7)/(d*0.4))**2)*0.5
add(sfx,6.0,rise(),1)
def pop():
    t=np.arange(int(0.08*SR))/SR
    return np.sin(2*np.pi*(1400-6000*t)*t)*np.exp(-t*50)*0.4
for x in [4.3,6.5,10.0,14.0]: add(sfx,x,pop(),1)
m=mix/np.max(np.abs(mix))*0.6
s=sfx/np.max(np.abs(sfx))*0.55
fade=np.ones(N); fl=int(1.2*SR); fade[-fl:]=np.linspace(1,0,fl)
def write(path,x):
    x=np.tanh(x*1.2)*fade; x=(x/np.max(np.abs(x))*0.89*32767).astype(np.int16)
    st=np.stack([x,x],1)
    w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
write(sys.argv[1],m+s)
write(sys.argv[2],s*0.8)
