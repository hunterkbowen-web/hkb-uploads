# ======================================================================= MIX
rms=lambda x:np.sqrt((x**2).mean()+1e-12)
v,sr=sf.read('short.wav');v=v if v.ndim==1 else v.mean(1);g_=np.gcd(SR,sr);v=resample_poly(v,SR//g_,sr//g_);v=np.pad(v,(0,max(0,M-len(v))))[:M]
v=sosfilt(butter(2,78,'high',fs=SR,output='sos'),v);v=v+.22*bp(v,110,260,1)-.10*bp(v,320,600,1)+.16*bp(v,2600,5200,1)
p=np.sqrt(np.convolve(v**2,np.ones(441)/441,'same')+1e-12);lv_=20*np.log10(p);thr=20*np.log10(np.percentile(p[p>10**(-45/20)],55));h=np.hanning(2201);cg=np.convolve(-np.maximum(0,lv_-thr)*.55,h/h.sum(),'same');v=v*10**(cg/20)
on=np.zeros(M,bool)
for s_ in TL:
    for w in s_['words']:on[int(w[1]*SR):int(w[2]*SR)]=1
for s_ in TL:i,j=max(0,int((s_['start']-.05)*SR)),int((s_['end']+.1)*SR);v[i:j]*=np.clip(.12/rms(v[i:j]),.85,1.18)
v*=.13/rms(v[on]);nr=int(.28*SR);rm_=np.stack([bp(rng.normal(0,1,nr)*np.exp(-np.arange(nr)/SR*17),250,5000) for _ in(0,1)],1);rm_/=np.sqrt((rm_**2).sum(0))
vo=np.stack([v,v],1)+.07*np.stack([fftconvolve(v,rm_[:,c])[:M] for c in(0,1)],1)
# ---------- rooms: sparse early reflections, then a diffuse tail whose highs die first; stereo-decorrelated
def room(T,pre,er,lo=180,wet_er=.6):
    L=int(min(T*1.25,5.5)*SR);t=np.arange(L)/SR;out=np.zeros((L,2));P=int(pre*SR)
    for c in(0,1):
        for a_,b_,k in((lo,500,1.),(500,1400,.95),(1400,3500,.68),(3500,8000,.38)):out[:,c]+=bp(rng.normal(0,1,L),a_,b_)*10**(-3*t/(T*k))
        out[:,c]*=np.clip((t-pre*.6)/.045,0,1);out[:,c]/=np.sqrt((out[:,c]**2).sum())
        e=np.zeros(L)
        for i in range(er):u=.006+(pre+.055)*((i+rng.uniform(.2,.9))/er)**1.25;e[int(u*SR)]+=rng.choice([-1,1])*.85**i
        e=bp(e,lo,6500,1);out[:,c]+=wet_er*e/np.sqrt((e**2).sum())
    return out
HALL=room(3.6,.030,14);ROOM=room(.9,.010,10,wet_er=1.)
FH=[np.fft.rfft(x_,M,axis=0) for x_ in(HALL,ROOM)]
def conv(x,k):return np.fft.irfft(np.fft.rfft(x.astype(np.float64),axis=0)*FH[k],M,axis=0)     # circular: the last tail rings on over the first bar
SENDS=dict(mx=(.80,.26,.16),sp=(.80,.42,.12),ch=(.55,.62,.10),fx=(.75,.13,.22),amb=(.85,.12,.10),raw=(1.,.16,.10))
def space(gain,duck):
    tot=np.zeros((M,2));hit=np.zeros((M,2))
    for b,t,fade,left in EPO:
        w=np.zeros((M,2));lv=np.zeros((M,2));e=np.ones(M);i=int(t*SR);k=int(fade*SR)
        if i<M:e[i:i+k]=np.cos(np.linspace(0,np.pi/2,k))**2*(1-left)+left;tl=np.arange(M-i-k)/SR;e[i+k:]=left*np.exp(-tl*4)
        sd=np.zeros((2,M,2))
        for n in NAMES:
            x=b[n]*(gain[:,None] if n!='raw' else 1.);d,hh,rr=SENDS[n]
            if n=='raw':h_=x*d+conv(x,0)*hh+conv(x,1)*rr
            else:w+=x*d;sd[0]+=x*hh;sd[1]+=x*rr
        w+=conv(sd[0],0)+conv(sd[1],1);tot+=w*e[:,None];hit+=h_*e[:,None]
    return tot*duck[:,None],hit
bg0,_=space(np.ones(M),np.ones(M))
kw=lambda x:sosfilt(butter(1,150,'high',fs=SR,output='sos'),x.mean(1));kb=kw(bg0);VR=rms(kw(vo)[on]);GA=np.zeros(M);s3=lambda x:bp(x.mean(1),300,4000);ks_=s3(bg0);VS=rms(s3(vo)[on])
SEG.sort()
for k_,(t0,db) in enumerate(SEG):
    i=max(0,int(t0*SR));j=int((SEG[k_+1][0] if k_+1<len(SEG) else TL[-1]['end'])*SR);x=kb[i:j][on[i:j]];m=len(x)//1103
    if m<2:continue
    lv_=lambda x:np.sort((x[:m*1103].reshape(m,-1)**2).mean(1))[:max(1,int(m*.95))].mean();gd=float(np.clip(min(20*np.log10(V_)-10*np.log10(lv_(y[i:j][on[i:j]])+1e-12) for y,V_ in((kb,VR),(ks_,VS)))-db,-34,14));GA[i:]=gd;print(f'seg {t0:6.2f} -{db:4.1f} gain {gd:5.1f}')
GA[:int(.3*SR)]=GA[int(.3*SR)]
k=int(.14*SR);h=np.hanning(k);GA=np.convolve(np.concatenate([GA[-k:],GA,GA[:k]]),h/h.sum(),'same')[k:-k]
ev=np.zeros(M)
for s_ in TL:
    for c in {w[3] for w in s_['words']}:ww=[w for w in s_['words'] if w[3]==c];ev[max(0,int((ww[0][1]-.10)*SR)):int((ww[-1][2]+.05)*SR)]=1
k=int(.22*SR);h=np.hanning(k);ev=np.convolve(ev,h/h.sum(),'same')
bg,hb=space(10**(GA/20),10**(5.5*(1-ev)/20))
mid=np.stack([bp(bg[:,c],900,3800,1) for c in(0,1)],1);bg=bg-mid*(.32*ev)[:,None]
bg=bg+hb*.62*(1-.22*ev)[:,None];sd_=(bg[:,0]-bg[:,1])/2*.74;md_=bg.mean(1);bg=np.stack([md_+sd_,md_-sd_],1);bg=np.stack([sosfilt(butter(2,28,'high',fs=SR,output='sos'),bg[:,c]) for c in(0,1)],1)
out=vo+bg;q=int(.002*SR);out[:q]*=np.linspace(.0,1,q)[:,None];out[-q:]*=np.linspace(1,0,q)[:,None]
def limit(x,c):
    pk_=np.abs(resample_poly(x,4,1,axis=0)).max(1)[:4*len(x)].reshape(-1,4).max(1);g=np.minimum(1,c/np.maximum(pk_,1e-9));w=int(.006*SR);g=minimum_filter1d(g,2*w+1);h_=np.hanning(2*w+1);return x*np.convolve(np.pad(g,w,'edge'),h_/h_.sum(),'valid')[:,None]
def measure(p):
    s=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];return [float(re.search(r+r':\s+(-?[\d.]+)',s)[1]) for r in('I','Peak')]
G=1.6
for _ in range(5):
    y=limit(out*G,10**(-1.9/20));gr=20*np.log10(np.abs(y).max(1)+1e-9)-20*np.log10(np.abs(out*G).max(1)+1e-9);sf.write('short_mix.wav',y,SR,subtype='PCM_16');I,P=measure('short_mix.wav');print('LUFS',I,'TP',P,'gain',round(G,3),'limiter max',round(-gr.min(),1),'dB, >2 dB for',round(100*(gr<-2).mean(),2),'%')
    if abs(I+14)<.11:break
    G*=10**((-14-I)/20)
if os.environ.get('STEMS'):sf.write(os.environ['STEMS'],bg*G,SR,subtype='PCM_16')
print('END',END,'frames',FR,'samples',len(y),M);db=lambda x:20*np.log10(rms(x));S3=lambda x:np.stack([bp(x[:,c],300,4000) for c in(0,1)],1)
for s_ in TL:
    o=on.copy();o[:int(s_['start']*SR)]=0;o[int(s_['end']*SR):]=0
    print(s_['id'],'voice-bg dB',round(db(vo[o])-db(bg[o]),1),'speech band',round(db(S3(vo)[o])-db(S3(bg)[o]),1))
