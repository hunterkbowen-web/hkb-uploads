# script.txt -> .build/short.wav + .build/words.json (start and end of every word)
import json,os,re,sys,numpy as np,soundfile as sf
HERE=os.path.dirname(os.path.abspath(__file__));VD=os.environ.get('HKB_VOICE_DIR') or os.path.join(HERE,'..','voice')
def script(P):
    out=[]
    for n,l in enumerate(open(os.path.join(P,'script.txt'),encoding='utf-8'),1):
        l=l.strip()
        if not l or l.startswith('#'):continue
        q=[x.strip() for x in l.split('|')]
        if len(q)<2 or not re.fullmatch(r'[a-z]\d+',q[0]):sys.exit(f'script.txt line {n}: write  h1 | The words to say. | pause .3 | speed .95')
        o=dict(id=q[0],text=q[1],pause=.35,speed=1.)
        for x in q[2:]:
            m=re.fullmatch(r'(pause|speed)\s+(\d*\.?\d+)',x)
            if x.lower().startswith('chapter '):o['chapter']=x[8:].strip();continue
            if not m:sys.exit(f'script.txt line {n}: "{x}" should be like  pause .3  or  speed .95  or  chapter The plan')
            o[m[1]]=float(m[2])
        out.append(o)
    ids=[o['id'] for o in out]
    if len(set(ids))<len(ids):sys.exit('script.txt: two lines have the same id')
    return out
def names(P):
    R=json.load(open(os.path.join(HERE,'names.json'),encoding='utf-8'));f=os.path.join(P,'names.json')
    if os.path.exists(f):R.update(json.load(open(f,encoding='utf-8')))
    return dict(sorted(R.items(),key=lambda x:-len(x[0])))
def phonemes(k,R,t):
    o=[]
    for p in re.split(r"\b("+"|".join(map(re.escape,R))+r")\b('s)?",t) if R else [t]:
        if p is None:continue
        if p in R:o.append(R[p])
        elif p=="'s" and o:o[-1]+=('ɪz' if o[-1][-1] in 'szʃʒ' else 'z')
        elif re.search(r'\w',p):o.append(k.tokenizer.phonemize(p,'en-gb').strip())
        elif p.strip():o.append(p.strip())
    return re.sub(r"\s+([,.?!:])",r"\1"," ".join(o))
def align(x,a,t,sr=24000):                       # split at the silences, then share time by word length
    n=len(a);env=np.convolve(abs(a),np.ones(480)/480,'same')<.006;sil=[];s0=None
    for j in range(0,n,60):
        if env[j] and s0 is None:s0=j
        if (not env[j]) and s0 is not None:
            if j-s0>1400 and s0>2000:sil.append((s0,j))
            s0=None
    cl=[c.strip() for c in re.findall(r"[^,.?!:]+[,.?!:]*",x) if c.strip()];w=[len(c)+3 for c in cl]
    ends=[i for i,c in enumerate(cl[:-1]) if c[-1] in '.?!:'];k,S=len(ends),len(sil);top=[]
    if k and S>=k:                                 # one pause per sentence end, in order: long pauses near where the text puts them
        tot=sum(w);exp=[n*sum(w[:i+1])/tot for i in ends];sc=lambda j,i:(sil[j][1]-sil[j][0])-.35*abs((sil[j][0]+sil[j][1])/2-exp[i])
        D=[[-1e18]*S for _ in range(k)];Pk=[[-1]*S for _ in range(k)]
        for j in range(S):D[0][j]=sc(j,0)
        for i in range(1,k):
            best,bj=-1e18,-1
            for j in range(S):
                if j>=1 and D[i-1][j-1]>best:best,bj=D[i-1][j-1],j-1
                if bj>=0:D[i][j]=best+sc(j,i);Pk[i][j]=bj
        j=max(range(S),key=lambda j:D[k-1][j]);ch=[]
        for i in range(k-1,-1,-1):ch.append(j);j=Pk[i][j]
        top=[sil[j] for j in reversed(ch)]
    elif k:top=sorted(sorted(sil,key=lambda s:s[0]-s[1])[:k])
    while len(top)<k:top.append((n-1,n-1))
    B={-1:(0,0),len(cl)-1:(n,n)}
    for i,s in zip(ends,top):B[i]=s
    ks=sorted(B)
    for lo,hi in zip(ks,ks[1:]):
        s0,e0=B[lo][1],B[hi][0];ww=w[lo+1:hi+1];acc=0;prev=s0
        for m in range(lo+1,hi):
            acc+=w[m];g=s0+(e0-s0)*acc/sum(ww);cand=[s for s in sil if s[0]>prev and s[1]<e0 and abs((s[0]+s[1])/2-g)<(e0-s0)*.14]
            B[m]=min(cand,key=lambda s:abs((s[0]+s[1])/2-g)) if cand else (int(g),int(g));prev=B[m][1]
    b=[0]
    for i in range(len(cl)-1):b+=list(B[i])
    b.append(n);W=[]
    for i,c in enumerate(cl):
        s,e=b[2*i],b[2*i+1];ws=c.split();q=[len(z)+1.5 for z in ws];p=0
        for z,qq in zip(ws,q):W.append((z,round(t+(s+(e-s)*p/sum(q))/sr,3),round(t+(s+(e-s)*(p+qq)/sum(q))/sr,3),i));p+=qq
    return W
def build(P,speed=1.1,voice='bm_george'):
    L=script(P);R=names(P);B=os.path.join(P,'.build');os.makedirs(B,exist_ok=True);own=os.path.join(P,'own');k=None
    need=[o for o in L if not any(os.path.exists(os.path.join(own,o['id']+e)) for e in('.wav','.flac'))]
    if need:
        m,v=os.path.join(VD,'kokoro-v1.0.onnx'),os.path.join(VD,'voices-v1.0.bin')
        if not(os.path.exists(m) and os.path.exists(v)):sys.exit('the voice files are missing: run  python3 hkb.py setup')
        from kokoro_onnx import Kokoro
        k=Kokoro(m,v)
    t=.06;au=[np.zeros(int(t*24000),np.float32)];TL=[];seen={}
    for o in L:
        f=next((os.path.join(own,o['id']+e) for e in('.wav','.flac') if os.path.exists(os.path.join(own,o['id']+e))),None)
        if f:
            a,sr=sf.read(f,dtype='float32');a=a if a.ndim==1 else a.mean(1)
            if sr!=24000:from scipy.signal import resample_poly;g=np.gcd(sr,24000);a=resample_poly(a,24000//g,sr//g).astype(np.float32)
            a=a*(.09/(np.sqrt((a[abs(a)>.01]**2).mean())+1e-9))
        else:
            ph=phonemes(k,R,o['text']);a,sr=k.create(ph,voice=voice,speed=speed*o['speed'],is_phonemes=True);a=a.astype(np.float32)
            for m in re.finditer(r"[A-Za-z][\w'-]*",o['text']):       # capital letters that don't just start a sentence, plus every name on file
                w=re.sub(r"'s$",'',m[0]);b=o['text'][:m.start()].rstrip()
                if w in R or (w[0].isupper() and b and b[-1] not in '.?!:' and w not in('I','AD','BC')):seen[w]=(R.get(w) or k.tokenizer.phonemize(w,'en-gb').strip(),w in R)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-240):nz[-1]+1500];n=len(a)
        TL.append(dict(**({'chapter':o['chapter']} if 'chapter' in o else {}),id=o['id'],text=o['text'],start=round(t,3),end=round(t+n/24000,3),words=align(o['text'],a,t)));au+=[a,np.zeros(int(o['pause']*24000),np.float32)];t+=n/24000+int(o['pause']*24000)/24000
    sf.write(os.path.join(B,'short.wav'),np.concatenate(au),24000);json.dump(TL,open(os.path.join(B,'words.json'),'w'));json.dump({w:[p,s] for w,(p,s) in seen.items()},open(os.path.join(B,'names_heard.json'),'w'),ensure_ascii=False)
    print(f"voice: {TL[-1]['end']+1.1:.1f} seconds with the ending")
    for q in TL:print(f"  {q['id']:4}{q['start']:6.2f}  {q['text']}")
    if seen:
        print('\nHOW EACH NAME IS SAID. Check every one. Wrong? Add it to names.json in the project.')
        for w,(p,s) in seen.items():print(f"  {w:16} {p}{'   (set by you)' if s else ''}")
