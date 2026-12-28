import align as A,movie as M,subprocess,numpy as np,sys,json,cv2
from concurrent.futures import ProcessPoolExecutor
SRC='vo/v.wav';RR,_,_=A.align(SRC);SN,_,_=A.align(SRC,'vo/sent.txt');S,T=A.segs(SRC)
TX=dict(l.strip().split('|') for l in open('vo/script.txt',encoding='utf8') if l.strip())
R={r[0]:(r[1],r[2]) for r in RR};TE={r[0]:float(np.clip((r[2]-r[1])/r[3],.95,1.09)) for r in RR}
def sen(k): return [(x[1]-R[k][0])/TE[k] for x in SN if x[0].split('#')[0]==k]
def phr(k,parts):
    a,b=R[k];P=[s for s in S if a+.2<s[0] and s[1]<b-.2];w=[A.mora(t)*.1+t[:-1].count('、')*.2+t[:-1].count('。')*.4 for t in parts]
    import itertools
    def cost(c):
        st=[a]+[x[1] for x in c];en=[x[0] for x in c]+[b];d=np.array(en)-st;W=np.array(w)*(d.sum()/sum(w));return ((d-W)**2).sum()-sum((x[1]-x[0])*.8 for x in c)
    c=min(itertools.combinations(P,len(parts)-1),key=cost);o=[0]+[(x[1]-a)/TE[k] for x in c];print(k,[round(x,1) for x in o]);return o
def setd(i,c,fn):
    for o in M.O[i]:
        if o[1]==c: o[3]=max(0,fn(int(o[3])))*1000
s1=sen('1.1');setd(1,1,lambda d:s1[d//350]+(d%350)/1000)
s2=sen('2.1');setd(2,1,lambda d:s2[d//700] if d%700==0 else s2[(d-450)//700+1]-.45)
s3=sen('3.1');setd(3,1,lambda d:0 if d==0 else s3[2] if d==1200 else .3 if d==250 else s3[1]+(d-380)/1000*1.6)
s4=sen('3.3');setd(3,3,lambda d:0 if d==0 else s4[2] if d==200 else s4[1])
s5=phr('4.1',['会計士の仕事に、','自分のアルファである、現代アートへの興味を掛け合わせる。','そこに、AIを足します。']);setd(4,1,lambda d:d/1000 if d<500 else s5[1]+(d-700)/1000 if d<1200 else s5[2]+(d-1400)/1000)
s6=phr('4.2',['すると、お客様から預かった決算書が、','一枚のアートに生まれ変わります。']);setd(4,2,lambda d:0 if d==0 else s6[1]-.3+(d-250)/1000*1.6)
s7=sen('4.3');setd(4,3,lambda d:d/1000 if d<900 else s7[1]+(d-900)/1000 if d<1800 else s7[2]+(d-1800)/1000)
s8=sen('4.4');setd(4,4,lambda d:s8[1] if d==0 else 0)
s9=sen('5.4');setd(5,4,lambda d:0 if d==0 else s9[{500:1,750:2,1000:3}[d]])
sa=sen('6.1');setd(6,1,lambda d:sa[d//650])
sb=sen('6.2');pp=phr('6.2',['デザイナー、','不動産会社の社長、','研修講師。','業種の違うみんなで話し合うほど、アイディアは磨かれていきます。']);setd(6,2,lambda d:pp[min(d//300,2)]+(d%300)/1000 if d<1000 else sb[1])
sc=sen('6.3');setd(6,3,lambda d:d/1000)
sd=sen('7.2');setd(7,2,lambda d:{0:0,350:.35,900:sd[1],1250:sd[1]+.35}[d])
se=phr('8.1',['案を持ち寄り、','本気で議論し、','自分の会社で試す。','いずれは、投資家から出資をつのる舞台も、つくっていきます。']);setd(8,1,lambda d:0 if d==0 else se[(d-250)//600])
sf=sen('9.1');setd(9,1,lambda d:sf[d//600])
sg=sen('9.2');setd(9,2,lambda d:sg[1]+d/1000)
# 声の配置　場面が変わる所だけ間を足す
K=list(TX);t=.9;pos={};prev=None
for k in K:
    if prev: t+=.5+(.65 if k[0]!=prev[0] else 0)
    pos[k]=t;t+=(R[k][1]-R[k][0])/TE[k];prev=k
END=t+5
f='';lab='';
for n,k in enumerate(K):
    a,b=R[k];te=TE[k];L=(b+.16-max(a-.06,0))/te;f+=f'[0:a]atrim={max(a-.06,0):.3f}:{b+.16:.3f},asetpts=PTS-STARTPTS,atempo={te:.4f},afade=t=in:d=0.03,afade=t=out:st={L-.06:.3f}:d=0.06,adelay={int((pos[k]-min(.06,a))*1000)}:all=1[a{n}];';lab+=f'[a{n}]'
f+=f'{lab}amix=inputs={len(K)}:normalize=0,apad,atrim=0:{END:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[o]'
subprocess.run(['ffmpeg','-y','-v','error','-i',SRC,'-filter_complex',f,'-map','[o]','-ar','44100','-ac','1','vo/mix.wav'],check=True,stderr=subprocess.DEVNULL)
tl=[]
for i in range(1,10):
    ks=[k for k in K if k[0]==str(i)];st=0 if i==1 else pos[[k for k in K if k[0]==str(i-1)][-1]]+(lambda z:(R[z][1]-R[z][0])/TE[z])([k for k in K if k[0]==str(i-1)][-1])+.25
    tl.append([i,st,[(int(k[2]),pos[k]-.1) for k in ks if k[2]!='0'],None])
for a,b in zip(tl,tl[1:]): a[3]=b[1]
tl[-1][3]=END;json.dump([tl,pos],open('vo/tl.json','w'))
for x in tl: print([x[0],round(x[1],1),[(c,round(v,1)) for c,v in x[2]],round(x[3],1)])
def go(a): M.render(tl,a[0],None,rng=a[1])
if __name__=='__main__':
    if sys.argv[1]=='s':
        q=[]
        for k in K: q+=[pos[k]+(R[k][1]-R[k][0])/TE[k]*z for z in(.45,.97)]
        q+=[tl[3][1]+.35,tl[6][1]+.35]
        I=M.render(tl,None,None,q);I+=[I[-1]]*(-len(I)%8);o=np.vstack([np.hstack([cv2.resize(x,(400,225),interpolation=cv2.INTER_AREA) for x in I[r:r+8]]) for r in range(0,len(I),8)]);cv2.imwrite('/tmp/o/st.jpg',o)
    else:
        n=round(END*30);c=round(tl[4][1]*30);cv2.setNumThreads(1)
        with ProcessPoolExecutor(2) as e: list(e.map(go,[('vo/p0.mp4',(0,c)),('vo/p1.mp4',(c,n))]))
        open('vo/l.txt','w').write("file 'p0.mp4'\nfile 'p1.mp4'\n")
        subprocess.run('ffmpeg -y -v error -f concat -i vo/l.txt -i vo/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart SANDBOX_LAB_紹介動画.mp4'.split(),check=True)
