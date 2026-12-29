import numpy as np, wave, sys
SR=44100; dur=float(sys.argv[2]); cuts=[float(x) for x in sys.argv[3:]]
N=int(SR*dur); sfx=np.zeros(N); rng=np.random.default_rng(7)
def add(st,sig,g=1.0):
    i=int(st*SR); j=min(N,i+len(sig))
    if 0<=i<N: sfx[i:j]+=g*sig[:j-i]
def impact():
    t=np.arange(int(1.2*SR))/SR; f=30+90*np.exp(-t*12)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.5); n=rng.standard_normal(len(t))*np.exp(-t*18)*0.3
    return np.tanh(1.5*(s+n))
def whoosh(d=0.55):
    t=np.arange(int(d*SR))/SR; n=rng.standard_normal(len(t))
    k=0.15*0.85**np.arange(60); out=np.convolve(n,k)[:len(n)]
    return out*np.sin(np.pi*t/d)**2*1.4
def pop():
    t=np.arange(int(0.08*SR))/SR; return np.sin(2*np.pi*(1400-6000*t)*t)*np.exp(-t*50)*0.5
add(0.03,impact(),0.8)
for c in cuts: add(c-0.45,whoosh(),0.5); add(c+0.35,pop(),1)
add(cuts[-1],impact(),0.8)
x=sfx/np.max(np.abs(sfx))*0.8; x=(x*32767).astype(np.int16)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes()); w.close()
