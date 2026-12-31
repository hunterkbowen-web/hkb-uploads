# ======================================================================= JUDAS: original theme in E minor. JA is a friend's tune (warm), JB is the same shape broken downwards
JA=[(64,1),(67,.5),(71,.5),(69,1),(67,1),(66,.5),(67,.5),(64,2)];JB=[(76,1),(74,.5),(71,.5),(72,1.5),(71,.5),(69,.5),(67,.5),(66,2)];JC=[(71,1.5),(69,.5),(67,1),(66,1),(64,3)]
Em=(40,52,55,59,64);C_=(36,48,55,60,64);Am=(45,52,57,60,64);B7=(35,47,51,57,59);G_=(43,50,55,59,62);D_=(38,50,57,62,66)
SEG=[];lev=lambda t,db:SEG.append((t,db))
S={n:(a/30,b/30) for _,n,a,b in json.load(open('list.json'))['L']}
wh=lambda n,g=.5:whoosh(S[n][0]-.16,.42,g,350,3200,rng.uniform(-.4,.4))
bell=lambda t,n=64,g=.8:add('sp',sum(np.sin(2*np.pi*f(n)*m*tt(4.5))*np.exp(-tt(4.5)*r)*a for m,r,a in((.5,.7,.5),(1,.9,1),(1.19,1.2,.6),(1.5,1.6,.4),(2,2,.5),(2.74,3,.25),(3.76,4,.14)))*np.minimum(1,tt(4.5)/.002)*.11,t,g)
cs=lambda t,n,w,g=1:[coin(t+w*k/n,g*rng.uniform(.6,1),rng.uniform(-.6,.6)) for k in range(n)]
pz=lambda a,b,st,ns,g=.9:[add('mx',pizz(ns[k%len(ns)]),a+k*st,g,(-.3,.3)[k%2]) for k in range(int((b-a)/st))]
# --- h1 the silver slams down
ask=Q('h1','asked');lev(0,10.5);whoosh(-.02,.28,.9,500,5500,0,.9);boom(.24,1.,40,1.7);wood(.24,1.1,110);cs(.26,22,.75,1.2);strings(.24,(40,46,52,55),ask-.3,.02,.15,1.4,.7,trem=1);sub(.6,ask,.5,.8);pz(.75,ask-.1,.22,(52,53,52,51))
boom(ask-.05,.7,43,1.4);bell(ask-.05,63,.7);strings(ask-.05,(39,46,51,57,63),4.33-ask+.1,.03,.2,1.5,.9);choir(ask,(63,66,69),4.33-ask,.05,.2,1.2,'a');riser(3.4,4.33,.6)
# --- h2 the cave
a,b=S['j_cave'];y=Q('h2','seventeen');lev(a,10.8);wh('j_cave');fire(a,b,1.);strings(a,(40,47),.9,.05,.1,.8,.4,trem=1);grind(a+.3,a+.95,1.1);boom(a+.97,.7,45,1.2);glint(a+1.0,(71,75,78,83,87),.07,.7);choir(a+1.,(59,63,66,71),y-a-.9,.05,.2,1.5,'a');strings(a+1.,(47,51,59,63,66),y-a-.9,.05,.2,1.4,.7);[tak(y+.05*k,.45,rng.uniform(-.4,.4)) for k in range(17)];strings(y,Em,b-y+.1,.05,.3,1.3,.6);line('flute',JA[:5],y,(b-y)/4,.9,.1,12)
# --- s1 darker
a,b=S['j_dark'];d=Q('s1','darker');seal(a,.12,.2);lev(a,12.3);wind(a,b,.6,lo=140,hi=800);bell(a+.05,40,.9);strings(a,(40,47),d-a,.3,.1,.8,.3);[step(t,.5) for t in np.arange(a+.2,a+1.6,.42)];boom(d,.7,37,1.8);strings(d,(39,46,52,57),b-d+.1,.03,.25,1.3,.8,trem=1);horns(d,(39,45),b-d,.05,.3,.9)
# --- s2 one of the twelve: the warm theme
a,b=S['j_twelve'];lev(a,10.6);wh('j_twelve');bq=(b-a)/7;line('flute',JA,a,bq,1.2,.1,12,True);line('cello',JA,a,bq,.8,-.1,-12);strings(a,Em,2*bq,.05,.15,1.1,.5);strings(a+2*bq,C_,2*bq,.1,.15,1.1,.5);strings(a+4*bq,G_,3*bq,.1,.15,1.2,.5);groove(a,b,bq/2,.8,'D.t.D.tT');arp(lute,(52,59,64,67),a,b,bq/2,.7,-.3);birds(a,b,.6);crowd(a,b,.6)
a,b=S['j_bag'];lev(a,10.6);wh('j_bag',.4);[coin(t,.9,rng.uniform(-.5,.5)) for t in np.arange(a+.05,b,.17)];pz(a,b,.155,(52,59,64,59,55,62,67,62));strings(a,D_,b-a,.05,.1,1.,.5);[tak(t,.5) for t in np.arange(a+.155,b,.31)]
a,b=S['j_steal'];k=Q('s2','stole')-.1;lev(a,12);seal(a,.08,.1);strings(a,(40,47,52),k-a,.1,.05,.7,.3,trem=1);pz(a+.05,k,.27,(52,51,52,53));tak(k,.7,0);cs(k+.05,5,.35,1.1);strings(k,(39,46,51,57),b-k+.05,.03,.2,1.2,.7,trem=1);line('cello',[(63,1),(64,1),(63,2)],k+.1,(b-k-.1)/4,.7,0,-12)
# --- s3 the deal
a,b=S['j_deal'];lev(a,11);boom(a+.05,.7,36,1.7);bell(a+.05,47,.7);horns(a+.05,(40,47,52),b-a,.05,.15,1.2);fire(a,b,.9);strings(a,(40,47,55),b-a,.05,.1,1.1,.5)
a,b=S['j_silver'];lev(a,10.3);[coin(a+.19+k*.04,1.15,np.sin(k)*.6) for k in range(30)];[tak(a+.19+k*.08,.4) for k in range(15)];riser(a,a+1.35,.6);boom(a+1.4,.8,38,1.5);strings(a,(40,47,52,55),1.35,.05,.05,1.2,.8,trem=1,swell=.8);strings(a+1.4,(35,47,51,57),b-a-1.35,.03,.2,1.4,.8)
# --- s4 supper
a,b=S['j_supper'];lev(a,11.5);seal(a,.10,.1);fire(a,b,.6);crowd(a,Q('s4','jesus'),1.3);cup(a+.5,.8);cup(a+1.1,.6,-.3);arp(harp,(52,59,64,67),a,b-.1,.24,.6,.2);strings(a,Em,b-a+.05,.2,.2,.9,.3);line('cello',JA[:4],a+.1,(b-a)/3.2,.8,-.1,-12)
a,b=S['j_oneofyou'];y=Q('s4','betray')-.08;lev(a,11);seal(a+.02,.10,.05);strings(a+.05,(47,),y-a,.1,.03,.7,.3);boom(y,.8,39,1.6);strings(y,(39,45,51,54,60),b-y+.15,.03,.25,1.5,.9,trem=1);crowd(y,b+.2,1.8);horns(y,(39,45),b-y,.03,.25,1.1);wood(y+.2,.6,190,.4)
a,b=S['j_bread'];lev(a,12.2);seal(a,.10,.05);fire(a,b,.6);strings(a,(40,52,59),b-a,.3,.2,.8,.2);line('cello',JC,a+.1,(b-a-.1)/7,1.,0,-12);[add('mx',harp(n),a+.3+k*.62,.7,.2) for k,n in enumerate((64,67,66,63,64))];paper(Q('s4','hands'),.5,0,.2)
# --- s5 out into the dark
a,b=S['j_out'];d=Q('s5','into');lev(a,13);creak(a,a+.7,.7,80);strings(a,(40,47,55),d-a,.2,.1,.9,.3);[step(t,.6) for t in np.arange(a+.2,b-.4,.40)];line('flute',JB[:3],a+.2,(d-a)/2.2,.7,.1,0,True);boom(d+.68,1.,37,2.);wood(d+.68,1.1,75);seal(d+.66,.02,.15);wind(d+.5,b+.6,.8,lo=130,hi=900,whistle=.15);strings(d+.75,(28,40),b-d-.6,.1,.3,.9,.2)
# --- s6 torches, signal
a,b=S['j_garden'];g=Q('s6','gethsemane');lev(a,10.6);[bird(a+u,.25,.6,2100) for u in(.4,1.5)];fire(a,b,1.6);march(a+.2,b,.30,.9);bq=.30;strings(a,(40,47,52),g-a,.4,.05,1.2,.8,trem=1,swell=.7);[drum(t,.45+.4*(t-a)/(b-a),64) for t in np.arange(a+.2,b,.60)];horns(a+1.,(40,47),g-a-1.,.3,.1,1.,.8);boom(g,.8,38,1.6);horns(g,(40,46,52),b-g+.1,.03,.2,1.4,1.);strings(g,(40,46,52,58),b-g+.1,.03,.2,1.5,.9)
a,b=S['j_signal'];lev(a,12.6);seal(a,.10,.1);fire(a,b,1.);pz(a+.05,b,.24,(52,53,52,50,51,50));strings(a,(40,47),b-a,.1,.1,.7,.3,trem=1);tak(Q('s6','signal'),.6,0)
a,b=S['j_plan'];k=Q('s6','kiss');lev(a,13);strings(a,(39,46,51),k-a,.05,.1,.8,.4,trem=1);seal(k+.35,.12,.0);bell(k,51,.6)
a,b=S['j_theone'];lev(a,13);bell(a,52,.7);choir(a,(59,64,67),b-a+.2,.1,.4,1.1,'u');strings(a,(40,52,59),b-a+.2,.1,.4,.9,.2)
# --- s7 the kiss: almost silence
a,b=S['j_friend'];fr_=Q('s7','friend');seal(a,.25,.0);lev(a,16);wind(a,b,.25,lo=130,hi=500);sub(a+.1,fr_-.1,.8,.9);strings(a+.8,(52,),fr_-a-.6,.4,.3,.5,.1);[add('mx',felt(n),fr_+.02+.5*k,.9,0) for k,n in enumerate((64,60))];strings(fr_+.35,(45,52,60),b-fr_-.35,.3,.3,.7,.2)
# --- s8 why
a,b=S['k_why'];lev(a,11);wh('k_why',.8);boom(a+.05,.5,45,1.);[add('mx',pizz(n),a+.05+.07*k,.9,.6*np.sin(k)) for k,n in enumerate((64,67,70,73,76,79,82,85,88))];pz(a+.75,b,.14,(52,58,55,61));strings(a,(40,46,55,61),b-a,.03,.1,1.1,.6,trem=1)
a,b=S['k_money'];lev(a,10.3);wh('k_money');cs(a+.1,34,1.2,1.1);strings(a,C_,b-a,.03,.1,1.2,.8);horns(a,(48,55,60),b-a,.03,.15,1.1,1.);groove(a,b,.18,.9,'D.tTD.tT');arp(lute,(60,64,67,72),a,b,.12,.7)
a,b=S['k_luke'];e=Q('s8','entered');lev(a,10.5);seal(a,.08,.1);strings(a,(27,39,45,51),e-a,.05,.05,1.5,1.,trem=1,swell=.9);choir(a,(51,54,57),e-a,.2,.05,1.3,'o');whoosh(e-.35,.55,1.1,200,2500,0,.8);boom(e+.2,1.,34,2.);horns(e+.2,(39,45),b-e,.03,.2,1.4,1.);thunder(e+.2,.5,1.6)
a,b=S['k_mark'];lev(a,14);seal(a,.05,.0);paper(a-.02,1.2,0,.45);[add('mx',pizz(n),a+.65+.18*j,.9) for j,n in enumerate((64,63,59)) if a+.65+.18*j<b];wind(a+.4,b,.3)
# --- s9 the book
a,b=S['k_lab'];d=Q('s9','truly');lev(a,11);wh('k_lab',.5);[add('mx',glass(n,1.2,.02),a+.05+.21*k,.5,.4*np.sin(k)) for k,n in enumerate((76,79,83,78,76,79,83,86,83,79,76,78,83,86))];strings(a,Em,d-a,.1,.1,1.,.4);strings(d,C_,b-d+.05,.05,.2,1.2,.5);bell(d,76,.5);glint(d+.03,(76,79,83,88),.06,.6);pz(a,b,.21,(52,59,55,59),.6)
a,b=S['k_scribe'];lev(a,11.8);wh('k_scribe',.4);pen(a+.05,b,.9);fire(a,b,.5);strings(a,Am,b-a+.05,.1,.2,1.,.4);line('cello',[(64,1),(67,.5),(66,.5),(64,1),(60,1)],a+.05,(b-a)/4,.9,-.1,-12);arp(harp,(57,60,64,69),a,b,.24,.5,.2)
a,b=S['k_nothistory'];d=Q('s9',"don't");lev(a,11.3);strings(a,(43,50,55,59),d-a+.05,.05,.1,1.,.5);tak(d,.7,0);drum(d,.7,64);strings(d,B7,b-d+.05,.05,.2,1.2,.6);pz(d,b,.22,(59,57,54,51))
# --- s10 handed over
a,b=S['k_ring'];lev(a,11);wh('k_ring');fire(a,b,1.2);march(a,a+1.3,.2,1.1);horns(a,(40,47,52),b-a,.05,.1,1.2);strings(a,Em,b-a,.05,.1,1.2,.7);boom(a+1.25,.8,38,1.5)
a,b=S['k_ledaway'];o=Q('s10','one');lev(a,11.5);strings(a,C_,(o-a)/2+.1,.1,.15,1.1,.4);strings(a+(o-a)/2,D_,(o-a)/2+.05,.1,.15,1.1,.4);line('cello',JB,a,(b-a)/7.5,1.1,-.1,-12);line('flute',JB[:5],a,(b-a)/7.5,.7,.1,0,True);choir(a,(55,60,64),o-a,.3,.2,1.1,'a');[step(t,.4) for t in np.arange(a+.1,b-.3,.42)];strings(o,B7,b-o+.1,.05,.4,1.3,.6);boom(o,.5,40,1.6)
# --- s11 morning
a,b=S['k_dawn'];lev(a,12.3);seal(a,.10,.1);dove(a+.3,.6,.5);dove(a+1.5,.4,-.5);wings(a+.2,.8,.4);strings(a,Am,b-a,.3,.2,.9,.3);[add('mx',felt(n),a+.05+.42*k,.8,0) for k,n in enumerate((64,67,71,69,67,66)) if a+.05+.42*k<b-.1];[step(t,.5) for t in np.arange(a+.1,a+1.6,.4)];riser(b-.5,b+.45,.5)
a,b=S['k_throw'];h=Q('s11','threw')-.02;lev(a,10.4);boom(h+.05,.9,41,1.6);whoosh(h-.15,.4,1.,400,4500,0,.6);cs(h+.12,40,.95,1.3);strings(h,(40,48,52,57,64),b-h+.05,.03,.2,1.6,.9);horns(h,(45,52,57),b-h,.03,.2,1.3,1.);choir(h,(57,60,64,69),b-h+.1,.04,.3,1.3,'a')
a,b=S['k_late'];seal(a+.05,.12,.05);lev(a,14.5);[coin(a+.12+.09*k*(1+.05*k),.7*.86**k,.3) for k in range(9)];[add('mx',felt(n),a+.1+.45*k,.8,0) for k,n in enumerate((64,63,59))];strings(a+.3,(40,47,51),b-a-.3,.3,.2,.6,.2)
# --- s12 the question, and round again
a,b=S['k_museum'];lev(a,11.8);wh('k_museum',.4);crowd(a,b,.5);strings(a,Em,b-a+.05,.1,.2,1.1,.4);line('flute',JA[:5],a+.05,(b-a)/4,1.,.1,12,True);arp(harp,(52,59,64,67),a,b,.2,.6,.2)
a,b=S['k_loop'];y=Q('s12','why');lev(a,11.3);fire(a,END,.8);strings(a,C_,y-a,.1,.1,1.2,.5);strings(y,(35,47,51,57),END-y,.05,.04,1.3,.7,trem=1,swell=.6);bell(y,59,.7);choir(y,(59,63,66),END-y,.1,.04,1.2,'o');line('cello',[(64,1),(67,.5),(66,1.5)],a+.05,(y-a)/3,.9,0,-12);riser(END-1.0,END+.22,.8)
seal(END+9,.1)
