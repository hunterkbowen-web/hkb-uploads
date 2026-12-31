# ======================================================================= AUTOMATIC SCORE: reads the storyboard's moods, hits, turns and silences and writes music and sound for them
I=json.load(open('list.json'));EV=I['EV'];_sd=sum(map(ord,os.environ.get('HKB_NAME','x')));KEY=(38,40,36,41,43)[_sd%5]      # each film gets its own key and tune
SEG=[];lev=lambda t,db:SEG.append((t,db))
bell=lambda t,n=62,g=.8:add('sp',sum(np.sin(2*np.pi*f(n)*m*tt(4.5))*np.exp(-tt(4.5)*r)*a for m,r,a in((.5,.7,.5),(1,.9,1),(1.19,1.2,.6),(1.5,1.6,.4),(2,2,.5),(2.74,3,.25),(3.76,4,.14)))*np.minimum(1,tt(4.5)/.002)*.11,t,g)
MIN=(0,2,3,5,7,8,10);MAJ=(0,2,4,5,7,9,11);_r=np.random.default_rng(_sd+97*int(os.environ.get('HKB_PART','0')))
def deg(sc,d,o=0):return KEY+24+12*(d//7)+sc[d%7]+12*o
def chord(sc,d):b=KEY+sc[d%7]-(12 if sc[d%7]>6 else 0);return (b,b+12,deg(sc,d),deg(sc,d+2),deg(sc,d+4))
_st=[0]
while len(_st)<7:n=_st[-1]+int(_r.choice([-2,-1,1,2,3]));_st.append(int(np.clip(n,-2,6)))
_bt=[[1,.5,.5,1,1,.5,1.5],[1,1,.5,.5,1.5,.5,1],[.5,.5,1,1,1,.5,1.5]][_sd%3]
THEME=lambda sc,o=0:[(deg(sc,d,o),b) for d,b in zip(_st,_bt)]                       # one short tune, bent to fit each mood
MO=dict(day=(MAJ,(0,3),'warm'),gold=(MAJ,(5,3),'warm'),dawn=(MAJ,(0,4),'tender'),night=(MIN,(0,5),'dark'),lamp=(MIN,(0,3),'close'),fire=(MIN,(0,6),'drive'),grim=(MIN,(0,1),'tense'),blood=(MIN,(0,1),'dread'),modern=(MAJ,(0,5),'light'),storm=(MIN,(0,5),'drive'))
prev=None
for i,s in enumerate(EV):
    a,b=s['a'],s['e'];d=b-a;sc,ch,st=MO[s['mood']];r=s['recipe'];hit=s['hit'];turn=s['turn']
    if s['silence']:                                                                 # near silence: a held note and a slow heart
        seal(a,.2,.0);lev(a,16);strings(a,(KEY+12,),d,.4,.3,.55,.15);sub(a+.1,b,.8,.8);prev=st;continue
    lev(a,{'warm':10.8,'tender':11.6,'dark':11.4,'close':11.6,'drive':10.4,'tense':11.8,'dread':10.6,'light':11.2}[st])
    if i and st!=prev:seal(a,.12,.12)
    if i:whoosh(a-.16,.42,.45,350,3200,rng.uniform(-.4,.4))
    half=a+d/2;C1,C2=chord(sc,ch[0]),chord(sc,ch[1]);bq=d/6.5
    if st in('warm','light'):
        strings(a,C1,d/2+.05,.06,.12,1.1,.5);strings(half,C2,d/2+.05,.08,.15,1.1,.5);line('flute',THEME(sc,1),a,bq,1.,.1,0,True);line('cello',THEME(sc),a,bq,.7,-.1,-12);arp(lute if st=='warm' else harp,C1[1:],a,half,max(.14,bq/2),.6,-.3);arp(lute if st=='warm' else harp,C2[1:],half,b,max(.14,bq/2),.6,-.3);groove(a,b,max(.15,bq/2),.75,'D.t.D.tT')
        if s['mood']!='modern':birds(a,b,.5)
    elif st=='tender':strings(a,C1,d/2+.1,.3,.2,1.,.3);strings(half,C2,d/2+.1,.3,.3,1.,.3);[add('mx',felt(n),a+.05+k*.42,.8,0) for k,(n,_) in enumerate(THEME(sc,1)) if a+.05+k*.42<b-.1];choir(half,C2[2:],d/2,.3,.3,1.,'a');dove(a+.4,.5,.5)
    elif st=='close':strings(a,C1,d/2+.05,.2,.15,.95,.35);strings(half,C2,d/2+.05,.15,.2,.95,.35);line('cello',THEME(sc),a+.05,bq,.9,-.1,-12);fire(a,b,.6);arp(harp,C1[1:],a,b-.1,.27,.45,.2)
    elif st=='dark':wind(a,b,.45,lo=140,hi=800);strings(a,C1[:4],d/2+.05,.25,.15,1.,.4);strings(half,C2[:4],d/2+.1,.2,.2,1.05,.5);line('flute',THEME(sc)[:4],a+.1,bq*1.2,.7,.1,0,True);[step(t,.35) for t in np.arange(a+.2,b-.1,.42)]
    elif st=='tense':strings(a,C1[:3]+(C1[2]+6,),d,.05,.15,.9,.6,trem=1);[add('mx',pizz(n),a+.05+k*.2,.85,(-.3,.3)[k%2]) for k,n in enumerate([deg(sc,x) for x in(0,1,0,4,3,1,0,2)]*8) if a+.05+k*.2<b-.05]
    elif st=='drive':strings(a,C1,d/2+.05,.03,.1,1.2,.9,trem=1);strings(half,C2,d/2+.05,.03,.12,1.3,.9,trem=1);horns(a,C1[:3],d/2,.04,.15,1.1,1.);horns(half,C2[:3],d/2,.04,.15,1.1,1.);groove(a,b,.18,.95,'D.TtDtT.');fire(a,b,.8)
    elif st=='dread':strings(a,(KEY-12,KEY,KEY+6,KEY+12),d,.05,.1,1.4,1.,trem=1,swell=.7);choir(a,(KEY+12,KEY+15,KEY+18),d,.3,.1,1.2,'o');wind(a,b,.4)
    # what the pictures do
    if r=='slam':
        whoosh(hit-.28,.30,.9,500,5500,0,.9);boom(hit,1.,40,1.7);wood(hit,1.1,110);strings(hit,(KEY,KEY+6,KEY+12,KEY+15),b-hit,.02,.2,1.2,.8,trem=1)
        if s['thing']=='coin':[coin(hit+.02+.75*k/22,1.2*rng.uniform(.6,1),rng.uniform(-.6,.6)) for k in range(22)]
    elif r=='rain':[(coin if s['thing']=='coin' else (lambda t,g,p:paper(t,.5*g,p,.2)))(a+.1+(d-.2)*k/30,rng.uniform(.6,1.1),rng.uniform(-.6,.6)) for k in range(30)]
    elif r=='count':
        n=min(s['count'] or 30,30);[coin(a+.19+1.3*k/n,1.1,np.sin(k)*.6) for k in range(n)];riser(a,a+1.45,.5);boom(a+1.5,.7,38,1.4) if d>1.7 else None
    elif r=='reveal':grind(hit-.4,hit,1.1);boom(hit,.7,45,1.2);glint(hit+.03,[deg(MAJ,x,1) for x in(0,2,4,7,9)],.07,.7);choir(hit,C1[2:],b-hit,.05,.2,1.4,'a')
    elif r=='march':march(a+.1,b,.3,1.);fire(a,b,1.4);horns(half,(KEY,KEY+6),d/2,.05,.2,1.2,1.)
    elif r=='walk':[step(t,.5,rng.uniform(-.4,.4)) for t in np.arange(a+.1,b,.21)];crowd(a,b,.6)
    elif r=='crowd':crowd(a,b,1.8)
    elif r=='leave':creak(a,a+.7,.6,80);q=turn if turn else b-.9;boom(q+.65,.9,37,1.9);wood(q+.65,1.,75)
    elif r=='question':[add('mx',pizz(KEY+26+3*k),a+.05+.06*k,.8,.6*np.sin(k)) for k in range(9)]
    elif r=='throw':boom(hit+.05,.9,41,1.6);whoosh(hit-.15,.4,1.,400,4500,0,.6);[coin(hit+.12+.95*k/36,1.2*rng.uniform(.6,1),rng.uniform(-.7,.7)) for k in range(36)];choir(hit,C2[2:],b-hit,.04,.3,1.2,'a')
    elif r=='page':paper(a,1.1,0,.45)
    elif r=='shadow':
        if turn:whoosh(turn-.2,.55,1.1,200,2500,0,.8);boom(turn+.25,1.,34,2.)
    if turn and r in('talk','close','crowd'):boom(turn,.65,40,1.5);strings(turn,(KEY,KEY+3,KEY+6,KEY+12),max(.3,b-turn),.03,.25,1.2,.8,trem=1)
    if i+1<len(EV) and EV[i+1]['hit'] and d>.9:riser(b-.6,b+.05,.5)
    prev=st
if os.environ.get('HKB_LAST','1')=='1':bell(EV[-1]['a'],KEY+24,.6)
if 'HKB_FRAMES' not in os.environ:riser(END-.9,END+.2,.7)
seal(END+9,.1)
