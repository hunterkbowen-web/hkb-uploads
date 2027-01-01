#!/usr/bin/env python3
"""HKB video toolkit: Shorts, and long widescreen videos (new NAME --long). One command per step:
  setup            install everything (once per machine)
  new NAME         start a project in projects/NAME
  voice NAME       record script.txt, time every word, list how each name is said
  shots NAME       show the shot list with times
  preview NAME     one picture per shot  (options: --shots 1,2,5  --at .1,.5,.9  --width 270)
  draft NAME       fast rough video with voice and music, to judge the pacing
  render NAME      full quality video. Only draws shots that changed, and carries on if stopped
  score NAME       music and sound effects
  check NAME       finds problems before you do
  finish NAME      joins picture and sound, checks it, names it and writes the upload note
  make NAME        voice, check, score, render and finish in one go
  thumb NAME       a thumbnail, from "thumb" in upload.json
  cast             pictures of every ready-made person
"""
import json,os,re,shutil,subprocess as sp,sys,time
R=os.path.dirname(os.path.abspath(__file__));EN=os.path.join(R,'engine');SC=os.path.join(R,'score');W=os.environ.get('HKB_PROJECTS') or os.path.join(R,'projects')
def die(m):sys.exit('ERROR '+m)
def run(a,**k):
    r=sp.run(a,**k)
    if r.returncode:sys.exit(r.returncode)
    return r
def proj(n):
    p=n if os.path.isdir(n) and os.path.exists(os.path.join(n,'script.txt')) else os.path.join(W,n)
    if not os.path.isdir(p):die(f'no project called {n}. Start one with  python3 hkb.py new {n}')
    return p
opt=lambda k,d=None:sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
js=lambda p,d=None:json.load(open(p,encoding='utf-8')) if os.path.exists(p) else d
node=lambda P,*a:run(['node',os.path.join(EN,'render.mjs'),P,*map(str,a)])
def setup():
    for t in('node','npm','ffmpeg'):
        if not shutil.which(t):die(f'{t} is not installed. Install it first, then run setup again')
    if not os.path.isdir(os.path.join(EN,'node_modules','three')):run([shutil.which('npm'),'install','--no-audit','--no-fund'],cwd=EN,env={**os.environ,'PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD':'1'})
    try:import numpy,scipy,soundfile,kokoro_onnx
    except ImportError:
        a=[sys.executable,'-m','pip','install','-q','numpy','scipy','soundfile','kokoro-onnx']
        if sp.run(a).returncode:run(a+['--break-system-packages'])
    d=os.environ.get('HKB_VOICE_DIR') or os.path.join(R,'voice');os.makedirs(d,exist_ok=True);import urllib.request
    for f,s in(('kokoro-v1.0.onnx',300e6),('voices-v1.0.bin',25e6)):
        q=os.path.join(d,f)
        if os.path.exists(q) and os.path.getsize(q)>s:continue
        print('downloading the voice:',f)
        try:urllib.request.urlretrieve('https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'+f,q+'.part');os.replace(q+'.part',q)
        except Exception as e:print(f'  could not download it ({e}). Put {f} in {d} yourself, or record your own voice into own/h1.wav, own/h2.wav and so on')
    t=os.path.join(R,'.t');os.makedirs(t+'/.build',exist_ok=True);json.dump([dict(id='a1',text='Hi.',start=0,end=.5,words=[['Hi.',0,.5,0]])],open(t+'/.build/words.json','w'));open(t+'/storyboard.json','w').write('{"shots":[{"recipe":"close","cast":["man"]}]}')
    c=['node',os.path.join(EN,'render.mjs'),t,'list']
    if sp.run(c,capture_output=True).returncode:
        sp.run([shutil.which('npx'),'playwright','install','--with-deps','chromium'] if sys.platform=='linux' and hasattr(os,'geteuid') and os.geteuid()==0 else [shutil.which('npx'),'playwright','install','chromium'],cwd=EN);run(c)
    shutil.rmtree(t);print('\nREADY. Try:  python3 hkb.py make demo')
long=lambda P:(js(os.path.join(P,'storyboard.json'),{}) or {}).get('format')=='long'
def new(n):
    if not re.fullmatch(r'[a-z0-9-]+',n):die('use a short name with small letters, numbers and dashes, like caiaphas')
    p=os.path.join(W,n)
    if os.path.exists(p):die(f'{n} already exists')
    shutil.copytree(os.path.join(R,'template-long' if '--long' in sys.argv else 'template'),p);print(f'made {p}\nNow fill in facts.md, then script.txt, then storyboard.json and upload.json')
def voice(P):sys.path.insert(0,SC);import voice as v;v.build(P,float(opt('--speed',1.1)))
def need_voice(P):
    rec=os.path.join(P,'recorded')
    if os.path.isdir(rec):                                                            # a finished recording that must not change
        B=os.path.join(P,'.build');os.makedirs(B,exist_ok=True)
        for f in('short.wav','words.json'):
            if not os.path.exists(os.path.join(B,f)):shutil.copy2(os.path.join(rec,f),os.path.join(B,f))
        return
    w=os.path.join(P,'.build','words.json');deps=[os.path.join(P,f) for f in('script.txt','names.json')]
    if not os.path.exists(w) or any(os.path.exists(d) and os.path.getmtime(d)>os.path.getmtime(w) for d in deps):voice(P)
def score_long(P,B,L):                                                                # scored in parts of about a minute, joined where nobody is talking, so a long film doesn't run out of memory
    import numpy as np,soundfile as sf;from concurrent.futures import ThreadPoolExecutor
    EV,END,T,SR,PAD=L['EV'],L['END'],js(B+'/words.json'),44100,3.
    if not EV:die('long videos need a storyboard.json: the music reads it')
    busy=lambda a:any(w[1]<a+.04 and w[2]>a+.04 for l in T for w in l['words']) or any(l['words'][0][1]<a+.04<l['words'][-1][2] for l in T)
    cuts=[0]
    for i,e in enumerate(EV):
        if i and e['a']-EV[cuts[-1]]['a']>=45 and END-e['a']>=20 and not busy(e['a']):cuts.append(i)
    v,vr=sf.read(B+'/short.wav');jobs=[]
    code=''.join(open(x,encoding='utf-8').read()+'\n' for x in(SC+'/head.py',SC+'/auto.py',SC+'/tail.py'))
    for k,i in enumerate(cuts):
        j=cuts[k+1] if k+1<len(cuts) else len(EV);a=EV[i]['a'] if i else 0.;last=j==len(EV);b=END if last else EV[j]['a'];d=os.path.join(B,f'part{k}');os.makedirs(d,exist_ok=True)
        if b-a>150:die(f"the music needs a break: start a shot at a new line somewhere between {a:.0f} and {b:.0f} s")
        sh=lambda e:{**e,**{q:(e[q]-a if e.get(q) is not None else None) for q in('a','e','hit','turn')}}
        W=[{**l,'start':l['start']-a,'end':l['end']-a,'words':[[w[0],w[1]-a,w[2]-a,*w[3:]] for w in l['words']]} for l in T if a-.05<=l['words'][0][1]<b]
        if not W:die(f'nobody speaks between {a:.0f} and {b:.0f} s')
        json.dump(W,open(d+'/words.json','w'));json.dump(dict(EV=[sh(e) for e in EV[i:j]]),open(d+'/list.json','w'));sf.write(d+'/short.wav',v[max(0,int(a*vr)):int(b*vr)],vr);open(d+'/_score.py','w',encoding='utf-8').write(code)
        jobs.append((k,d,a,b,last))
    def one(q):
        k,d,a,b,last=q;import hashlib;key=hashlib.sha1(b''.join(open(d+'/'+x,'rb').read() for x in('words.json','list.json','short.wav','_score.py'))+str((k,last,os.path.basename(P))).encode()).hexdigest();kf=d+'/key'
        if os.path.exists(kf) and open(kf).read()==key:print(f'  music part {k+1} of {len(jobs)} already done');return []
        r=sp.run([sys.executable,'_score.py'],cwd=d,env={**os.environ,'HKB_NAME':os.path.basename(P),'HKB_PART':str(k),'HKB_LAST':str(int(last)),'HKB_FRAMES':str(round((b-a+PAD)*30))},capture_output=True,text=True)
        if r.returncode:die(r.stderr[-1500:])
        open(kf,'w').write(key);print(f'  music part {k+1} of {len(jobs)} done',flush=True);return [l for l in r.stdout.splitlines() if 'voice-bg dB' in l and float(l.split()[3])<8.5]
    with ThreadPoolExecutor(max(1,min(3,(os.cpu_count() or 2)//2))) as X:low=sum(X.map(one,jobs),[])
    N=round(END*SR);out=np.zeros((N+int((PAD+1)*SR),2),np.float32)
    for k,d,a,b,last in jobs:                                                          # each part rings on under the next one
        x,_=sf.read(d+'/short_mix.wav',dtype='float32');n=round((b-a)*SR);x=x.copy();f=len(x)-n;x[n:]*=(np.cos(np.linspace(0,np.pi/2,f))**2)[:,None];i=round(a*SR);out[i:i+len(x)]+=x
    e=int(.6*SR);out=out[:N];out[-e:]*=np.linspace(1,0,e)[:,None];raw=B+'/_joined.wav';sf.write(raw,out,SR,subtype='FLOAT')
    m=lambda p:[float(re.search(k+r':\s+(-?[\d.]+)',sp.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1])[1]) for k in('I','Peak')]
    g=-14-m(raw)[0]
    for _ in range(3):
        run(['ffmpeg','-y','-v','error','-i',raw,'-af',f'volume={g:.2f}dB,aresample=176400,alimiter=limit=0.79:attack=3:release=60:level=0,aresample=44100','-c:a','pcm_s16le',B+'/short_mix.wav']);I,pk=m(B+'/short_mix.wav')
        if abs(I+14)<.2:break
        g+=-14-I
    print(f'music done. {len(jobs)} parts, loudness {I}, peak {pk}');[print('  quiet voice:',l) for l in low]
def stamp(t,c=','):t=max(0,t);return f'{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d}{c}{int(round(t%1*1000))%1000:03d}'
def srt(P):                                                                           # captions file: up to two lines of 42 letters
    T,C=js(os.path.join(P,'.build','words.json')),[]
    for l in T:
        c=[]
        for w in l['words']:
            if c and len(' '.join(q[0] for q in c)+' '+w[0])>80 or c and len(' '.join(q[0] for q in c))>40 and c[-1][0][-1] in '.?!':C.append(c);c=[]
            c.append(w)
        C.append(c)
    o=[]
    for i,c in enumerate(C):
        t=' '.join(q[0] for q in c)
        if len(t)>42:s=[k for k,x in enumerate(t) if x==' '];k=min(s,key=lambda k:abs(k-len(t)/2));t=t[:k]+'\n'+t[k+1:]
        e=c[-1][2]+.25;e=min(e,C[i+1][0][1]-.03) if i+1<len(C) else e;o.append(f'{i+1}\n{stamp(c[0][1])} --> {stamp(e)}\n{t}\n')
    return '\n'.join(o)
def chapters(P):
    q=[(l['start'],l['chapter']) for l in js(os.path.join(P,'.build','words.json')) if l.get('chapter')]
    return [(0 if i==0 else t,c) for i,(t,c) in enumerate(q)]
def thumb(P):
    q=js(P+'/upload.json',{}).get('thumb')
    if not q:die('put this in upload.json first:  "thumb":{"shot":1,"at":0.5,"text":"TWO WORDS"}')
    o=os.path.join(P,'thumbnail.jpg');node(P,'thumb',q.get('shot',1),q.get('at',.5),json.dumps(q),o);return o
def score(P):
    B=os.path.join(P,'.build');node(P,'list');own=os.path.join(P,'score.py');L=js(B+'/list.json')
    if long(P):return score_long(P,B,L)
    if not os.path.exists(own) and not L['EV']:die('this project has its own scene code, so it needs its own score.py')
    f=B+'/_score.py';open(f,'w',encoding='utf-8').write(''.join(open(x,encoding='utf-8').read()+'\n' for x in(SC+'/head.py',own if os.path.exists(own) else SC+'/auto.py',SC+'/tail.py')))
    r=sp.run([sys.executable,'_score.py'],cwd=B,env={**os.environ,'HKB_NAME':os.path.basename(P)},capture_output=True,text=True)
    if r.returncode:print(r.stderr[-1500:]);sys.exit(1)
    m=[l for l in r.stdout.splitlines() if l.startswith('LUFS')][-1];low=[l for l in r.stdout.splitlines() if 'voice-bg dB' in l and float(l.split()[3])<8.5];print('music done.',m.split(' gain')[0]);[print('  quiet voice:',l) for l in low]
def join(P,draft=False):
    B=os.path.join(P,'.build');o=os.path.join(B,'draft.mp4' if draft else 'film.mp4');run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',B+('/draft.txt' if draft else '/film.txt'),'-i',B+'/short_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',o]);return o
def score_if(P):
    m,B=os.path.join(P,'.build','short_mix.wav'),os.path.join(P,'.build')
    d=[B+'/short.wav',P+'/storyboard.json',P+'/score.py',SC+'/auto.py',SC+'/head.py',SC+'/tail.py']
    if not os.path.exists(m) or any(os.path.exists(x) and os.path.getmtime(x)>os.path.getmtime(m) for x in d):score(P)
def check(P,film=None):
    B=os.path.join(P,'.build');bad=[];warn=[];node(P,'stills','all','.5',8,120,B+'/_c.jpg');I=js(B+'/list.json');L,END,EV=I['L'],I['END'],I['EV'];T=js(B+'/words.json');U=js(P+'/upload.json',{});SB=js(P+'/storyboard.json',{'shots':[]})['shots']
    G=long(P)
    if G:
        if not 180<=END<=720:warn.append(f'the film is {END/60:.1f} minutes. Aim for 5 to 9')
        if len(L)<END/6:warn.append(f'{len(L)} shots is slow for {END/60:.1f} minutes. Aim for about {END/4.5:.0f}')
        H=chapters(P)
        if len(H)<3:warn.append('YouTube needs at least 3 chapters. Add  | chapter Name  to lines in script.txt')
        elif not T[0].get('chapter'):bad.append('the first line needs a chapter, because YouTube chapters must start at 0:00')
        elif any(y[0]-x[0]<10 for x,y in zip(H,H[1:]+[(END,'')])):bad.append('a chapter is shorter than 10 seconds, so YouTube would ignore them all')
        if not U.get('thumb'):warn.append('no thumbnail yet. Add "thumb" to upload.json')
    elif not 45<=END<=75:warn.append(f'the film is {END:.0f} s. Aim for 60 to 72')
    if not G and len(L)<END/3.4:warn.append(f'{len(L)} shots is slow for {END:.0f} s. Aim for about {END/2.6:.0f}')
    for i,n,a,b in L:
        if (b-a)/30>(8 if G else 4.6):warn.append(f'shot {i+1} {n} holds for {(b-a)/30:.1f} s. Split it or add a turn')
    if not G and not any(3.4<=a/30<=7.2 for _,_,a,_ in L):warn.append('nothing new happens at 4 to 7 s, where most people leave')
    if EV:
        t=SB[0].get('title');t=t.get('text') if isinstance(t,dict) else t
        if not t:bad.append('the first shot has no title')
        elif len(t.split())>4:warn.append('the first title is long. 1 to 3 words reads faster')
        if SB[0]['recipe'] not in('slam','throw','rain','reveal','shadow','crowd','march'):warn.append(f'the first shot is "{SB[0]["recipe"]}", which starts calm. Try slam, rain or shadow')
        if EV[0]['hit'] and EV[0]['hit']>.6:warn.append('the first hit lands late. Aim for the first half second')
        if not any(e['silence'] for e in EV):warn.append('no quiet moment. Put "silence": true on the most important shot')
        for x,y in zip(EV,EV[1:]):
            if x['recipe']==y['recipe'] and x['mood']==y['mood']:warn.append(f"{x['name']} and {y['name']} look alike. Change the recipe or mood")
    import numpy as np
    for i in range(len(L)):
        f=f'{B}/st/{i:03d}.jpg';r=sp.run(['ffmpeg','-v','error','-i',f,'-vf','crop=iw*.8:ih*.5:iw*.1:ih*.24,scale=40:-1','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout;v=np.frombuffer(r,np.uint8)
        if len(v) and np.percentile(v,85)<62:warn.append(f'shot {i+1} {L[i][1]} may be too dark for a phone')
    for w,(p,s) in js(B+'/names_heard.json',{}).items():
        if not s and w not in js(P+'/names_ok.json',[]):warn.append(f'is "{w}" said right? It will sound like {p}. Fix it in names.json, or list it in names_ok.json')
    if not U.get('title') or 'TODO' in json.dumps(U):bad.append('upload.json is not finished')
    elif len(U['title'])>100:bad.append('the title is over 100 characters')
    if len(U.get('tags',''))>480:bad.append('the tags are too long for YouTube')
    f=P+'/facts.md'
    if not os.path.exists(f) or 'TODO' in open(f,encoding='utf-8').read():bad.append('facts.md is not finished. Every claim needs a source')
    if film:
        r=sp.run(['ffmpeg','-hide_banner','-nostats','-i',film,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1];l,p=(float(re.search(k+r':\s+(-?[\d.]+)',r)[1]) for k in('I','Peak'))
        if abs(l+14)>.7:bad.append(f'loudness is {l}, should be near -14')
        if p>-1:bad.append(f'sound peaks at {p} dB, should be under -1')
        d=float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',film],capture_output=True,text=True).stdout)
        if abs(d-END)>.15:bad.append(f'the video is {d:.2f} s but should be {END:.2f}')
        print(f'finished film: {d:.1f} s, loudness {l}, peak {p}')
    print('\n'+(f'{len(bad)} MUST FIX, {len(warn)} to look at' if bad or warn else 'ALL CHECKS PASSED'));[print('  MUST FIX  '+x) for x in bad];[print('  look at   '+x) for x in warn];return bad
def note(P,U):
    U=dict(U);H=chapters(P) if long(P) else []
    if H:U['description']=U.get('description','')+'\n\n'+'\n'.join(f'{int(t//60)}:{int(t%60):02d} {c}' for t,c in H)
    o=[];g=lambda h,k:U.get(k) and o.append(f'{h}\n{U[k]}\n')
    g('POST','when');g('TITLE','title');g('DESCRIPTION','description');g('TAGS','tags');g('PINNED COMMENT','pinned');g('RELATED VIDEO','related');o.append('SETTINGS\nMade for kids: No\nAge restriction: No\nCategory: Education\n');return '\n'.join(o)
def finish(P):
    f=join(P);bad=check(P,f);U=js(P+'/upload.json',{});safe=lambda s:re.sub(r'\s+',' ',re.sub(r'[^\w .\-()]','',s)).strip(' .')
    n=safe(U.get('title') or os.path.basename(P));w=safe(U.get('when','').split(',')[0]);D=os.path.join(P,'finished');os.makedirs(D,exist_ok=True)
    for x in os.listdir(D):
        if x.endswith(('.mp4','.txt','.jpg','.srt')):os.remove(os.path.join(D,x))
    v=os.path.join(D,(f'{w} - ' if w else '')+n+'.mp4');shutil.copy(f,v);open(os.path.join(D,'Upload info.txt'),'w',encoding='utf-8').write(note(P,U))
    if long(P):open(os.path.join(D,'Captions.srt'),'w',encoding='utf-8').write(srt(P))
    if U.get('thumb'):shutil.copy(thumb(P),os.path.join(D,'Thumbnail.jpg'))
    I=js(P+'/.build/list.json');k=max(1,round(I['END']*30/60))
    run(['ffmpeg','-y','-v','error','-i',v,'-vf',f"select='not(mod(n\\,{k}))',scale={320 if long(P) else 180}:-1,tile={'6x10' if long(P) else '12x5'}",'-frames:v','1','-q:v','3',os.path.join(D,'Whole film.jpg')]);print('\nfinished folder:',D);print('  look at "Whole film.jpg" before sending it')
    if bad:print('  NOT READY TO POST: fix the MUST FIX lines first')
def render(P,*a):
    w=opt('--workers');node(P,'render',*a,*(['--workers',w] if w else []))
def cast():
    who=['jesus','judas']+[f'disciple{i}' for i in range(8)]+[f'elder{i}' for i in range(3)]+[f'guard{i}' for i in range(3)]+['soldier0','soldier1']+[f'man{i}' for i in range(5)]+['woman0','woman1','woman2','kid0','kid1','kid2','modern0','modern1','modern2','modern3','king','queen','mary','joseph','shepherd0','shepherd1','shepherd2','magdalene','pilate','fisher0','fisher1','monk','scholar','knight','bishop']
    P=os.path.join(R,'.cast');os.makedirs(P+'/.build',exist_ok=True);n=len(who);json.dump([dict(id='a1',text='x',start=0,end=n-1.1,words=[[' ',0,.01,0]])],open(P+'/.build/words.json','w'));json.dump(dict(shots=[dict(at=i,recipe='talk',mood='day',set='plain',cam='still',cast=[w],title=dict(text=w,size=110)) for i,w in enumerate(who)]),open(P+'/storyboard.json','w'));node(P,'stills','all','.5',11,200,os.path.join(R,'docs','cast.jpg'));shutil.rmtree(P)
def arts():
    who=['graffito','ossuary','jar','stele','plaque','sherd','seal','ring','leaf','coin','tablet','foil','ivory','supper','banner','menorah','boat','devil','fish','stone']
    for fmt in('short','long'):
        P=os.path.join(R,'.arts');shutil.rmtree(P,ignore_errors=True);os.makedirs(P+'/.build');n=len(who);json.dump([dict(id='a1',text='x',start=0,end=n*2-1.1,words=[[' ',0,.01,0]])],open(P+'/.build/words.json','w'));json.dump(dict(**({'format':'long'} if fmt=='long' else {}),shots=[dict(at=i*2,recipe='artifact',prop=w,mood=['lamp','gold','day'][i%3],set='room',cast=[dict(who='scholar',feel='calm')],title=dict(text=w,size=110)) for i,w in enumerate(who)]),open(P+'/storyboard.json','w'));node(P,'stills','all','.6',5,300,os.path.join(R,'arts-'+fmt+'.jpg'))
def main():
    if len(sys.argv)<2 or sys.argv[1] in('-h','--help','help'):print(__doc__);return
    c=sys.argv[1]
    if c in('setup','cast','arts'):return globals()[c]()
    if len(sys.argv)<3:die(f'which project? Like  python3 hkb.py {c} demo')
    if c=='new':return new(sys.argv[2])
    P=proj(sys.argv[2]);t=time.time()
    if c=='voice':voice(P)
    elif c in('shots','preview','draft','render','score','check','finish','make','thumb'):
        need_voice(P)
        if c=='shots':node(P,'list')
        elif c=='preview':
            s,u=opt('--shots','all'),opt('--at','.5');o=os.path.join(P,'preview.jpg');m=len(u.split(','));node(P,'stills',s,u,m*(1 if m>3 or (long(P) and m>1) else 3) if long(P) else m*(1 if m>5 else 2 if m>2 else 6//m+m%2),opt('--width',480 if long(P) else 270),o)
        elif c=='draft':score_if(P);render(P,'--draft');print('saved',shutil.copy(join(P,True),os.path.join(P,'draft.mp4')))
        elif c=='render':render(P)
        elif c=='score':score(P)
        elif c=='thumb':thumb(P)
        elif c=='check':check(P)
        elif c=='finish':score_if(P);render(P);finish(P)
        elif c=='make':
            if check(P) and '--force' not in sys.argv:die('fix the MUST FIX lines above, or add --force')
            score_if(P);render(P);finish(P)
    else:die(f'unknown command {c}\n'+__doc__)
    print(f'({time.time()-t:.0f} s)')
main()
