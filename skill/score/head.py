# Score, sound design and mix for JESUS. Everything is synthesised here and the theme is original.
# Standalone: reads words.json + short.wav, writes short_mix.wav (exactly END seconds). The end wraps into the start.
import json,re,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,lfilter,resample_poly,fftconvolve
from scipy.ndimage import minimum_filter1d
SR=44100;rng=np.random.default_rng(33)
TL=json.load(open('words.json'))
_k=lambda x:re.sub(r"[^a-z'-]","",x.lower())
def Q(i,w=None,n=0,e=0):                       # start (e=1: end) of the nth spoken w in line i
    l=next(q for q in TL if q['id']==i)
    return l['start'] if not w else [x for x in l['words'] if _k(x[0])==w][n][1+e]
def QE(i):return next(q for q in TL if q['id']==i)['end']
FR=int(os.environ.get('HKB_FRAMES') or round((TL[-1]['words'][-1][2]+1.1)*30));END=FR/30;M=round(END*SR)
# ---------- buses. seal() closes an epoch: everything so far, reverb included, is faded out at t
NAMES=('mx','sp','ch','fx','amb','raw');new=lambda:{n:np.zeros((M,2),np.float32) for n in NAMES}
B=new();EPO=[]
def seal(t,fade=.06,left=0.):
    global B
    EPO.append((B,t,fade,left));B=new()
def add(bus,x,t,g=1.,pan=0.):                   # writes past END wrap to the start, so the loop has no seam
    i=int(round(t*SR));th=(np.clip(pan,-1,1)+1)*np.pi/4;b=B[bus];x=np.asarray(x)*g
    ix=np.arange(i,i+len(x))
    if i<0 or i+len(x)>M:ix=ix%M
    else:ix=slice(i,i+len(x))
    b[ix,0]+=x*np.cos(th)*1.414;b[ix,1]+=x*np.sin(th)*1.414
def cut(a,b,names=('mx','sp','ch')):            # fade dry signal already written
    i,j=int(a*SR),int(b*SR)
    for n in names:B[n][i:j]*=np.linspace(1,0,j-i)[:,None]**1.5;B[n][j:]=0
# ---------- basics
tt=lambda d:np.arange(max(8,int(d*SR)))/SR
f=lambda n:440*2**((n-69)/12)
def bp(x,lo,hi,o=2):
    if lo<=0:s=butter(o,hi,'low',fs=SR,output='sos')
    elif hi>=SR/2:s=butter(o,lo,'high',fs=SR,output='sos')
    else:s=butter(o,(lo,hi),'band',fs=SR,output='sos')
    return sosfilt(s,x)
def nz(d,lo=20,hi=16000):x=bp(rng.normal(0,1,max(8,int(d*SR))),lo,hi);return x/(np.sqrt((x**2).mean())+1e-9)*.25
def drift(n,rate):                               # smooth random curve, about -1..1
    m=max(4,int(n/SR*rate)+4);return np.interp(np.arange(n)/SR*rate,np.arange(m),rng.normal(0,.6,m))
env=lambda t,d,a,r:np.sin(np.pi/2*np.clip(t/a,0,1))**2*np.sin(np.pi/2*np.clip((d-t)/r,0,1))**2
hump=lambda t,p=1.:np.sin(np.pi*np.clip(t/t[-1],0,1))**p
sweep=lambda w:2*np.pi*np.cumsum(w)/SR
TB=2048;_tc={}
def table(q,amp,key):                            # band-limited single cycle whose partials follow a body/vowel curve
    if (round(q),key) in _tc:return _tc[round(q),key]
    K=int(min(70,9500/q));k=np.arange(1,K+1);sp=np.zeros(TB//2+1,complex);sp[1:K+1]=amp(k*q,k)*np.exp(1j*np.random.default_rng(K+7).uniform(0,6.28,K))
    y=np.fft.irfft(sp);y/=np.sqrt((y**2).mean());y=np.append(y,y[0]);_tc[round(q),key]=y;return y
def osc(T,ph):x=(ph%1)*TB;i=x.astype(np.int32);u=x-i;return T[i]*(1-u)+T[i+1]*u
pk=lambda q,c,w,g:g*np.exp(-((np.log2(q/c))/w)**2)
body=lambda q:1+pk(q,285,.25,1.2)+pk(q,470,.25,1.)+pk(q,1150,.4,.7)+pk(q,2600,.35,.5)
STD=lambda q,k:body(q)/k**1.75/(1+(q/2600)**4)**.5
STB=lambda q,k:body(q)/k**1.12/(1+(q/5200)**4)**.5
HND=lambda q,k:np.exp(-k/2.6)/(1+(q/900)**4)**.5
HNB=lambda q,k:1/k**.9/(1+(q/2100)**4)**.5
VOW={'a':((720,.30,1),(1150,.24,.6),(2650,.2,.20),(3400,.2,.12)),'o':((470,.32,1),(820,.26,.55),(2600,.2,.08)),'u':((340,.35,1),(700,.28,.22),(2300,.2,.03))}
def vow(v):return lambda q,k:(sum(pk(q,c,w,g) for c,w,g in VOW[v])+.05)/k**.55
# ---------- sections
def strings(t0,ns,d,a=.5,r=.6,g=1,br=.5,pl=6,trem=0,bus='mx',swell=0):
    n=int(d*SR);t=np.arange(n)/SR
    for j,m in enumerate(ns):
        L=np.zeros(n);R=np.zeros(n);q=f(m);D=table(q,STD,'sd');H=table(q,STB,'sb')
        for p in range(pl):
            cents=rng.normal(0,5)+4*drift(n,1.3);vb=rng.uniform(.10,.20)*np.clip((t-rng.uniform(.05,.3))/.6,0,1)
            w=q*2**((cents/100+vb*np.sin(2*np.pi*(rng.uniform(4.7,6.)*t)+rng.uniform(0,6)))/12)
            ph=np.cumsum(w)/SR+rng.uniform();dl=rng.uniform(0,.05);e=env(np.maximum(0,t-dl),d-dl,a*rng.uniform(.85,1.25),r)*(1+.10*drift(n,2))
            if swell:e*=.25+.75*(t/d)**swell
            if trem:e*=.35+.65*np.abs(np.sin(np.pi*rng.uniform(10.5,12.5)*t+rng.uniform(0,6)))
            y=(osc(D,ph)*(1-.45*br*e)+br*.7*e*osc(H,ph))*e;th=((p+.5)/pl*1.3-.65+1)*np.pi/4;L+=y*np.cos(th);R+=y*np.sin(th)
        bow=bp(rng.normal(0,1,n),900,4200)*env(t,d,a,r)*.10*br*pl**.5;s=np.stack([L+bow,R+bow],1)*.045*g/pl**.5/(len(ns)**.45)
        i=int(t0*SR);b=B[bus];ix=np.arange(i,i+n)%M;b[ix]+=s
def horns(t0,ns,d,a=.12,r=.25,g=1,br=.6):
    n=int(d*SR);t=np.arange(n)/SR
    for j,m in enumerate(ns):
        q=f(m);D=table(q,HND,'hd');H=table(q,HNB,'hb')
        for p in range(3):
            e=env(np.maximum(0,t-.012*p),d-.012*p,a,r)*(1+.06*drift(n,3));w=q*2**((rng.normal(0,.04)+.05*drift(n,1.5)-.25*np.exp(-t/.035))/12);ph=np.cumsum(w)/SR+rng.uniform()
            add('mx',(osc(D,ph)*.8+br*e*e*osc(H,ph))*e*.045/len(ns)**.4,t0,g,(p-1)*.35+.1)
def choir(t0,ns,d,a=.8,r=.8,g=1,v='a',pl=6):
    n=int(d*SR);t=np.arange(n)/SR
    for j,m in enumerate(ns):
        for p in range(pl):
            q=f(m);T=table(q*(1+.03*(p%3-1)),vow(v),'v'+v+str(p%3))
            w=q*2**((rng.normal(0,.07)+.09*drift(n,2.2)+.20*np.clip((t-.4)/.8,0,1)*np.sin(2*np.pi*rng.uniform(4.6,5.6)*t+rng.uniform(0,6))-.5*np.exp(-t/.07)*rng.uniform(0,1))/12)
            dl=rng.uniform(0,.09);e=env(np.maximum(0,t-dl),d-dl,a*rng.uniform(.85,1.2),r);x=osc(T,np.cumsum(w)/SR+rng.uniform())*e*(1+.12*drift(n,4))
            if p<2:x=x+bp(rng.normal(0,1,n),500,3800)*e*.16
            add('ch',x*.045/pl**.5/len(ns)**.45,t0,g,(p+.5)/pl*1.5-.75)
# ---------- solo lines: one continuous breath or bow, notes slurred, vibrato arriving late
DS=np.array([0,2,4,6,7,9,11])                    # D major around D, for grace notes
def upper(n):
    for k in(1,2,3):
        if (n+k)%12 in(2,4,6,7,9,11,1):return n+k
def line(ins,L,t0,beat,g=1,pan=0.,o=0,grace=False,stop=None,bus=None,tail=.22):
    ed=np.concatenate([[0],np.cumsum([l*beat for _,l in L])]);d=ed[-1]+tail;n=int(d*SR);t=np.arange(n)/SR
    pit=np.zeros(n);vb=np.zeros(n);am=np.zeros(n);W=[]
    for i,(m,l) in enumerate(L):
        a,b=int(ed[i]*SR),int(ed[i+1]*SR) if i<len(L)-1 else n;u=t[a:b]-ed[i];pit[a:b]=m+o
        if grace and l>=1.5 and beat*l>.45:pit[a:min(b,a+int(.065*SR))]=upper(m+o)
        vb[a:b]=np.clip((u-.16)/.35,0,1);dur=(b-a)/SR;am[a:b]=(.72+.28*np.sin(np.pi*np.clip(u/dur,0,1))**.7)*(1-.30*np.exp(-u/.03)*(i>0))
        w=np.zeros(n);w[a:b]=1;W.append(w)
    k=int(.032*SR) if ins!='flute' else int(.022*SR);h=np.hanning(k);h/=h.sum();sm=lambda x:np.convolve(np.pad(x,k,'edge'),h,'same')[k:-k]
    pit=sm(pit);am=sm(am)*env(t,d,.05 if ins=='flute' else .09,tail);vb=sm(vb);out=np.zeros(n)
    sc=-.35*np.exp(-t/.05)
    if ins=='flute':
        w=f(1)*2**((pit-1+sc+.03*drift(n,3)+.16*vb*np.sin(2*np.pi*(4.8*t+.15*drift(n,1))))/12);ph=sweep(w);am*=1+.10*vb*np.sin(2*np.pi*4.8*t+.6)
        s=np.sin(ph)+.30*am*np.sin(2*ph+.4)+.16*am**2*np.sin(3*ph+1)+.05*am**2*np.sin(4*ph)
        wn=rng.normal(0,1,n)
        for (m,l),w_ in zip(L,W):
            q=f(m+o);a=max(0,int(np.argmax(w_))-900);b=min(n,int(np.argmax(w_)+w_.sum())+900);z=bp(wn[a:b],q*.88,q*1.14)*.55+bp(wn[a:b],q*1.8,min(q*3.4,12000))*.13;z+=bp(wn[a:b],2500,8000)*(.035+.30*np.exp(-np.abs(np.arange(b-a)-900)/SR/.018)*(m>0));e_=np.minimum(1,np.minimum(np.arange(b-a),np.arange(b-a)[::-1])/900);s[a:b]+=z*e_
        out=s*am*.085
    else:                                        # cello / viola-like solo
        w=f(1)*2**((pit-1+.4*sc+.03*drift(n,3)+.22*vb*np.sin(2*np.pi*(5.3*t+.2*drift(n,1))))/12);ph=np.cumsum(w)/SR
        for (m,l),w_ in zip(L,W):q=f(m+o);w_=sm(w_);out+=w_*(osc(table(q,STD,'sd'),ph)*.8+.55*am*osc(table(q,STB,'sb'),ph))
        out=(out+bp(rng.normal(0,1,n),700,3600)*.09)*am*.07
    if stop is not None:                         # broken off mid-note
        i=int((stop-t0)*SR);out=out[:i];k=int(.03*SR);out[-k:]*=np.linspace(1,0,k)
    add(bus or 'sp',out,t0,g,pan)
# ---------- plucked and struck
_kc={}
def ks(q,d,bright,damp,pos=.18):                 # plucked string: comb-shaped excitation into a damped loop, fine-tuned
    P=SR/q-1;N=int(P);u=P-N;n=int(d*SR);x=np.zeros(n);m=N+1;e=rng.uniform(-1,1,m);e=lfilter([bright],[1,-(1-bright)],e);e-=e.mean();x[:m]=e
    c=max(1,int(pos*P));x[c:]-=.9*x[:-c].copy();g=10**(-3/(damp*q));ker=np.convolve([.25*.6,1-.5*.6,.25*.6],[1-u,u])*g
    return lfilter([1],np.concatenate([[1],np.zeros(N-1),-ker]),x)
def pluck_(n,d,bright,damp,kind):
    key=(n,round(d,2),kind)
    if key not in _kc:
        q=f(n);y=ks(q*1.0012,d,bright,damp);z=ks(q*.9985,d,bright,damp);k=int(.007*SR);y[k:]+=.8*z[:-k];y=y+.9*bp(y,95,240)+.5*bp(y,330,520);y+=bp(rng.normal(0,1,len(y)),900,4500)*np.exp(-np.arange(len(y))/SR*160)*.10
        t=np.arange(len(y))/SR;y*=np.minimum(1,(d-t)/.12)*np.minimum(1,t/.0015);_kc[key]=y/np.sqrt((y[:int(.25*SR)]**2).mean())*.10
    return _kc[key]
lute=lambda n,d=1.7:pluck_(n,d,.42,1.9,'l')
harp=lambda n,d=2.6:pluck_(n,d,.22,3.6,'h')
pizz=lambda n,d=.45:pluck_(n,d,.20,.32,'p')
def felt(n,d=2.6):                               # felt piano: soft hammer, two-stage decay, key noise
    t=tt(d);q=f(n);y=sum(np.sin(2*np.pi*q*k*np.sqrt(1+.0004*k*k)*t+k)*(.7*np.exp(-t*(2.6+.9*k))+.3*np.exp(-t*(.7+.3*k)))/k**2.1 for k in range(1,8))
    y=y*(1-np.exp(-t/.006))+nz(d,120,900)[:len(t)]*np.exp(-t*55)*.5;return y*np.minimum(1,(d-t)/.2)*.20
def glass(n,d=3.,a=.05):                         # rubbed-glass tone
    t=tt(d);q=f(n);return sum(np.sin(2*np.pi*q*m*t+np.sin(2*np.pi*.9*t)*.15)*np.exp(-t*r)*k for m,r,k in((1,.9,1),(1.0025,1.,.6),(2.01,1.6,.13),(2.76,2.4,.10),(5.4,5,.04)))*(1-np.exp(-t/a))**2*np.minimum(1,(d-t)/.5)*.11
def play(ins,L,t0,beat,g=1,pan=0.,o=0,bus='mx',stop=1e9):
    t=t0
    for n,l in L:
        if t<stop-.02 and n:add(bus,ins(n+o),t+rng.uniform(0,.008),g*rng.uniform(.88,1.05),pan)
        t+=l*beat
def arp(ins,ns,a,b,st,g=1,pan=0.,bus='mx',grow=0):
    k=0;t=a
    while t<b-.03:add(bus,ins(ns[k%len(ns)]),t+rng.uniform(0,.01),g*(1 if k%len(ns)==0 else .68)*(1+grow*(t-a)/(b-a)),pan+.15*np.sin(k*1.7));t+=st;k+=1
def drum(t,g=1,q=78,d=.7,pan=0.,bus='fx',skin=.5):  # large frame drum / felt mallet: pitch falls, membrane modes, skin
    x=tt(d);p=sweep(q*(1+.55*np.exp(-x/.022)));y=np.sin(p)*np.exp(-x*7/d*.75)+.42*np.sin(1.59*p+1)*np.exp(-x*15)+.24*np.sin(2.14*p)*np.exp(-x*20)+.14*np.sin(2.9*p)*np.exp(-x*28)
    y=np.tanh(y*1.3)/1.1*np.minimum(1,x/.003)+nz(d,250,2600)[:len(x)]*np.exp(-x*60)*skin;add(bus,y*np.minimum(1,(d-x)/.05)*.45,t,g,pan)
def tak(t,g=1,pan=.25):x=tt(.13);add('fx',(nz(.13,1100,6000)[:len(x)]*np.exp(-x*62)*1.1+np.sin(2*np.pi*395*x)*np.exp(-x*48)*.22+np.sin(2*np.pi*640*x)*np.exp(-x*60)*.13)*np.minimum(1,x/.001),t,.42*g,pan)
def jing(t,g=1,pan=-.3):x=tt(.16);add('fx',nz(.16,5500,12500)[:len(x)]*np.exp(-x*30)*np.minimum(1,x/.006),t,.20*g,pan)
def groove(a,b,st,g=1,P='D.tTD.t.'):
    for k,t in enumerate(np.arange(a,b-.05,st)):
        c=P[k%len(P)];t+=rng.uniform(-.004,.006);t=max(t,0)
        if c=='D':drum(t,.62*g)
        elif c=='T':tak(t,.9*g)
        elif c=='t':tak(t,.45*g,-.1)
        if k%2:jing(t,.6*g)
def boom(t,g=1,q=41,d=1.9,bus='raw'):            # deep cinematic hit with enough upper partials for a phone
    x=tt(d);p=sweep(q*(1+.9*np.exp(-x/.035)));y=np.tanh(2.*np.sin(p)*np.exp(-x*3.2))*.36+.34*np.sin(2.02*p)*np.exp(-x*4)+.24*np.sin(3.03*p+1)*np.exp(-x*5)+.12*np.sin(4.1*p)*np.exp(-x*7)+nz(d,60,420)[:len(x)]*np.exp(-x*7)*.9+nz(d,400,2200)[:len(x)]*np.exp(-x*26)*.35;add(bus,y*np.minimum(1,x/.004)*np.minimum(1,(d-x)/.3)*.5,t,g)
def sub(a,b,st,g=1,q=46):                        # sub pulse, like a slow heart
    for t in np.arange(a,b-.1,st):x=tt(.5);p=2*np.pi*q*x;add('fx',np.tanh(1.8*np.sin(p))*hump(x,1.2)*.11+np.sin(2*p)*hump(x,1.5)*.13+np.sin(3*p)*hump(x,2)*.06,t,g)
def riser(a,b,g=1,lo=250,hi=5500):               # air opening upwards, cut at b
    n=int((b-a)*SR);u=np.arange(n)/n;y=np.zeros(n)
    for i in range(6):c=lo*(hi/lo)**(i/5);y+=bp(rng.normal(0,1,n),c*.75,c*1.3)*np.exp(-((u*1.12-(i+.5)/6)/.26)**2)
    y*=u**1.7*.16
    y[-int(.012*SR):]*=np.linspace(1,0,int(.012*SR))
    for p,s in((-.6,0),(.6,331)):add('fx',np.roll(y,s)*.7,a,g,p)
# ---------- sound effects
def whoosh(t,d,g=1,lo=250,hi=2600,pan=0.,pk_=.5):x=tt(d);u=x/d;e=np.where(u<pk_,u/pk_,(1-u)/(1-pk_))**1.6;add('fx',(nz(d,lo,hi*.45)[:len(x)]+nz(d,hi*.4,hi)[:len(x)]*e)*e*.55,t,g,pan)
def wind(a,b,g=1,bus='amb',lo=160,hi=900,whistle=.0,fa=.5,fb=.5):
    n=int((b-a)*SR);t=np.arange(n)/SR;e=env(t,b-a,fa,fb)
    for p in(-.65,.65):
        y=bp(rng.normal(0,1,n),lo,hi,1)*(1+.45*drift(n,.8))+.45*bp(rng.normal(0,1,n),hi,hi*3,1)*(.6+.5*drift(n,1.1))
        if whistle:
            for c in(410,655,980):y+=whistle*bp(rng.normal(0,1,n),c*.94,c*1.06)*np.clip(.5+drift(n,1.7),0,2)*2.2
        add(bus,y*e*.11,a,g,p)
def bird(t,g=1,pan=0.,q=3300):
    for k in range(rng.integers(2,6)):d=rng.uniform(.045,.12);x=tt(d);w=q*(1+rng.uniform(-.12,.2)*x/d+.07*np.sin(2*np.pi*rng.uniform(18,34)*x));add('amb',(np.sin(sweep(w))+.12*np.sin(2*sweep(w)))*hump(x,1.4)*.075,t,g*rng.uniform(.5,1),pan);t+=d+rng.uniform(.02,.09)
def birds(a,b,g=1,every=.55):
    t=a
    while t<b-.3:bird(t,g*rng.uniform(.5,1),rng.uniform(-.85,.85),rng.choice([2500,3050,3600,4300]));t+=rng.uniform(.4,1.6)*every
def dove(t,g=1,pan=0.):x=tt(.5);add('amb',(np.sin(sweep(430+60*hump(x)))+.3*np.sin(sweep(860+120*hump(x))))*hump(x)*(1+.5*np.sin(2*np.pi*24*x))*.09,t,g,pan)
def wings(t,d,g=1,pan=0.,rate=12.,to=None):
    x=tt(d);y=nz(d,350,3400)[:len(x)]*np.clip(np.sin(2*np.pi*rate*x*(1-.15*x/d)),0,1)**1.5*hump(x,.6)*(1-.5*x/d)
    k=max(1,len(x)//8)
    for i in range(8):add('fx',y[i*k:(i+1)*k],t+i*k/SR,g,pan+((pan*1.8 if to is None else to)-pan)*i/8)
def grind(a,b,g=1,pan=0.):n=int((b-a)*SR);t=np.arange(n)/SR;y=(bp(rng.normal(0,1,n),70,420)+.45*bp(rng.normal(0,1,n),500,1700)*(np.abs(drift(n,22))+.2))*(1+.7*drift(n,9));add('fx',y*env(t,b-a,.25,.2)*.24,a,g,pan)
def crack(t,g=1):                                # stone splitting: ticks, snap, drop, falling chips
    for u,h in((-.09,.35),(-.05,.5)):x=tt(.05);add('raw',nz(.05,1500,9000)[:len(x)]*np.exp(-x*120),t+u,h*g,.2)
    x=tt(.5);add('raw',nz(.5,500,8500)[:len(x)]*np.exp(-x*34)*1.5+nz(.5,140,900)[:len(x)]*np.exp(-x*13)*.9,t,.62*g);boom(t,1.0*g,43,1.7)
    x=tt(1.0);add('raw',np.sin(sweep(150*np.exp(-x*1.9)+30))*np.exp(-x*2.2)*np.minimum(1,x/.02)*.30,t+.02,g)
    for k in range(14):u=.12+rng.uniform(0,.9)**1.3;chip(t+u,g*rng.uniform(.15,.5)*(1.15-u),rng.uniform(-.7,.7))
def chip(t,g=1,pan=0.,q=None):x=tt(.09);q=q or rng.uniform(1300,3200);add('fx',(np.sin(2*np.pi*q*x)*np.exp(-x*70)+.6*np.sin(2*np.pi*q*1.73*x)*np.exp(-x*95)+nz(.09,900,7000)[:len(x)]*np.exp(-x*110))*.30,t,g,pan)
def mallet(t,g=1,pan=0.):chip(t,1.1*g,pan,1850);x=tt(.2);add('fx',np.sin(sweep(170+90*np.exp(-x*60)))*np.exp(-x*26)*.45,t,g,pan);[chip(t+rng.uniform(.06,.25),.18*g,pan+.2) for _ in range(3)]
def wood(t,g=1,q=170,pan=0.):x=tt(.35);add('fx',(sum(np.sin(2*np.pi*q*m*x)*np.exp(-x*r)*a for m,r,a in((1,17,1),(1.83,24,.5),(2.7,36,.35),(4.2,55,.2)))*.33+nz(.35,300,3500)[:len(x)]*np.exp(-x*65)*.6)*np.minimum(1,x/.0015),t,g,pan)
def creak(a,b,g=1,q=70,pan=0.):                  # stick-slip timber
    n=int((b-a)*SR);t=np.arange(n)/SR;ph=np.cumsum(q*(1+.35*np.sin(2*np.pi*.9*t+1)+.2*drift(n,7)))/SR;im=np.diff(np.floor(ph),prepend=0)*(1+.5*rng.normal(0,1,n));y=sum(bp(im,c*.93,c*1.07)*h for c,h in((330,1.),(610,.9),(1050,.7),(1900,.4)));y/=np.sqrt((y**2).mean())+1e-9;add('fx',y*hump(t+1e-4,.7)*.10,a,g,pan)
def splash(t,g=1,pan=0.,d=.7):x=tt(d);add('fx',nz(d,450,7500)[:len(x)]*np.exp(-x*7/d*.7)*np.minimum(1,x/.012)*.7+nz(d,120,600)[:len(x)]*np.exp(-x*9)*.4,t,g,pan)
def drop(t,g=1,pan=0.,q=None):q=q or rng.uniform(500,1700);x=tt(.11);add('fx',np.sin(sweep(q*(1+1.1*x/.11)))*np.exp(-x*38)*np.minimum(1,x/.002)*.22,t,g,pan)
def drops(a,b,r,g=1):[drop(rng.uniform(a,b),g*rng.uniform(.25,1),rng.uniform(-.7,.7)) for _ in range(int((b-a)*r))]
def step(t,g=1,pan=0.):x=tt(.16);add('fx',nz(.16,180,2400)[:len(x)]*hump(x)**2*.35,t,g,pan)
def march(a,b,per,g=1):
    for k,t in enumerate(np.arange(a,b,per)):
        for j in range(5):x=tt(.13);add('fx',nz(.13,120,1500)[:len(x)]*np.exp(-x*38)*.30,t+rng.uniform(0,.03),g*.6,rng.uniform(-.6,.6))
        drum(t,.35*g,88,.3,(-.2,.2)[k%2]);x=tt(.1);add('fx',nz(.1,3000,8000)[:len(x)]*np.exp(-x*45)*.10,t+.05,g,rng.uniform(-.4,.4))
def crowd(a,b,g=1):                              # murmur: many syllable-gated voices far away
    n=int((b-a)*SR);t=np.arange(n)/SR;e=env(t,b-a,.35,.3)
    for i in range(9):
        q=rng.uniform(105,235);gt=np.clip(drift(n,rng.uniform(4,6))+.25,0,2);ph=np.cumsum(q*(1+.14*drift(n,3)))/SR;c=rng.uniform(420,760);s=2*(ph%1)-1+.6*rng.normal(0,1,n);add('amb',(bp(s,c*.8,c*1.25)+.5*bp(s,c*2.1,c*2.8))*gt*e*.07,a,g,i/8*1.6-.8)
def coin(t,g=1,pan=0.):
    q=rng.uniform(3100,6200);u=0;gap=rng.uniform(.10,.2)
    for k in range(rng.integers(2,5)):x=tt(.22);add('fx',(np.sin(2*np.pi*q*x)+.6*np.sin(2*np.pi*q*1.47*x)+.35*np.sin(2*np.pi*q*2.09*x))*np.exp(-x*(24+6*k))*np.minimum(1,x/.0008)*.085,t+u,g*.72**k,pan+.1*k);u+=gap;gap*=.66
def cup(t,g=1,pan=.2):x=tt(.3);add('fx',(np.sin(2*np.pi*1240*x)*np.exp(-x*22)+.5*np.sin(2*np.pi*2890*x)*np.exp(-x*32)+nz(.3,800,4000)[:len(x)]*np.exp(-x*90))*np.minimum(1,x/.001)*.16,t,g,pan)
def paper(t,g=1,pan=0.,d=.32):x=tt(d);add('fx',nz(d,1100,6500)[:len(x)]*hump(x)**1.5*(.45+.55*np.abs(drift(len(x),45)))*.7,t,g,pan)
def pen(a,b,g=1):
    t=a
    while t<b-.05:d=rng.uniform(.06,.17);x=tt(d);add('fx',nz(d,2300,7200)[:len(x)]*hump(x,.8)*(.6+.4*np.sin(2*np.pi*64*x))*.42,t,g*rng.uniform(.5,1),.25);t+=d+rng.uniform(.01,.06)
def fire(a,b,g=1):wind(a,b,.18*g,lo=90,hi=420);[add('amb',nz(.03,1300,7500)*np.exp(-tt(.03)*190),rng.uniform(a,b-.04),g*rng.uniform(.05,.35),.3) for _ in range(int((b-a)*10))]
def rain(a,b,g=1,fa=.15,fb=.05):
    n=int((b-a)*SR);t=np.arange(n)/SR
    for p in(-.7,.7):add('amb',bp(rng.normal(0,1,n),1400,9500,1)*(1+.25*drift(n,6))*env(t,b-a,fa,fb)*.10,a,g,p)
def thunder(t,g=1,d=2.6,cr=1.,bus='fx'):
    x=tt(d);e=np.clip(1+.8*drift(len(x),9),0,3)*np.exp(-x*1.5)*np.minimum(1,x/.02);y=bp(rng.normal(0,1,len(x)),38,230)*e*.55+bp(rng.normal(0,1,len(x)),230,1100)*e*np.exp(-x*3)*.32+cr*bp(rng.normal(0,1,len(x)),900,9000)*np.exp(-x*20)*(np.abs(drift(len(x),60))+.3)*.42;add(bus,np.tanh(y*1.6)*.6,t,g,.1)
def wave(t,d,g=1,pan=0.):x=tt(d);u=x/d;add('fx',nz(d,60,480)[:len(x)]*np.where(u<.6,(u/.6)**2,((1-u)/.4)**1.2)*1.3+nz(d,500,5200)[:len(x)]*np.where(u<.62,(u/.62)**4,((1-u)/.38)**1.6)*.9,t,g,pan)
def goatbell(t,g=1,pan=.4,q=720):x=tt(.7);add('fx',sum(np.sin(2*np.pi*q*m*x)*np.exp(-x*r)*a for m,r,a in((1,8,1),(1.52,11,.6),(2.44,16,.35)))*np.minimum(1,x/.002)*.10,t,g,pan)
def glint(t,ns,st=.07,g=1,ins=None):
    for k,n in enumerate(ns):add('sp',(ins or harp)(n),t+k*st,g*(1-.05*k),.55*np.sin(k*2.1))
