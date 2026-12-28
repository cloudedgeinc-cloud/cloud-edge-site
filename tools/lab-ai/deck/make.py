import align as A,movie as M,subprocess,numpy as np,re,sys,json,cv2
SRC='vo/v.mp3';R,_,_=A.align(SRC);S,T=A.segs(SRC)
TX=dict(l.strip().split('|') for l in open('vo/script.txt',encoding='utf8') if l.strip())
R={r[0]:(r[1],r[2]) for r in R}
import itertools
def sub(key,parts):   # 段落の中の 文の始まり（段落の頭からの秒）
    a,b=R[key];P=[s for s in S if a+.2<s[0] and s[1]<b-.2];w=[A.mora(t)*.12+t[:-1].count('、')*.28+t[:-1].count('。')*.6 for t in parts];n=len(parts)
    assert len(P)>=n-1,(key,len(P))
    def cost(c):
        st=[a]+[x[1] for x in c];en=[x[0] for x in c]+[b];d=np.array(en)-st;W=np.array(w)*(d.sum()/sum(w));return ((d-W)**2).sum()-sum(min(x[1]-x[0],1)*1.5 for x in c)
    c=min(itertools.combinations(P,n-1),key=cost);o=[0]+[x[1]-a for x in c]
    print(key,[f'{x:.1f}' for x in o]);return o
sen=lambda k:[x+'。' for x in TX[k].split('。') if x]
def setd(i,c,fn):
    for o in M.O[i]:
        if o[1]==c: o[3]=max(0,fn(o[3]))*1000
s=sub('1.1',sen('1.1'));g=[s[2],s[3],s[4],s[1]];setd(1,1,lambda d:g[d//350 if d%350 in(0,) else (d-200)//350]+(.2 if d%350 else 0))
s=sub('2.1',sen('2.1'));setd(2,1,lambda d:s[d//700] if d%700==0 else s[(d-450)//700+1]-.45)
s=sub('3.1',sen('3.1'));setd(3,1,lambda d:0 if d==0 else s[2] if d==1200 else .3 if d==250 else s[1]+(d-380)/1000*1.6)
s=sub('3.3',sen('3.3'));setd(3,3,lambda d:0 if d==0 else s[2] if d==200 else s[1])
s=sub('4.4',sen('4.4'));setd(4,4,lambda d:0 if d==0 else s[{500:1,750:2,1000:3}[int(d)]])
for c in(1,2):
    s=sub(f'5.{c}',sen(f'5.{c}'));setd(5,c,lambda d:s[int(d)//650])
s=sub('6.2',sen('6.2'));setd(6,2,lambda d:{0:0,350:.35,900:s[1],1250:s[1]+.35}[int(d)])
s=sub('7.1',['案を持ち寄り、','本気で議論し、','自分の会社で試す。','いずれは、投資家から出資をつのる、ピッチの舞台も、つくっていきます。']);setd(7,1,lambda d:0 if d==0 else s[(int(d)-250)//600])
s=sub('8.1',sen('8.1'));setd(8,1,lambda d:s[int(d)//600])
s=sub('8.2',sen('8.2'));setd(8,2,lambda d:s[1]+d/1000)
# 声の配置　場面が変わる所だけ間を足す
K=list(TX);t=.9;pos={};prev=None
for k in K:
    if prev: t+=max(R[k][0]-R[prev][1],.9)+(.6 if k[0]!=prev[0] else 0)
    pos[k]=t;t+=R[k][1]-R[k][0];prev=k
END=t+5
f='';lab='';
for n,k in enumerate(K):
    a,b=R[k];f+=f'[0:a]atrim={max(a-.06,0):.3f}:{b+.16:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b+.16-max(a-.06,0)-.06:.3f}:d=0.06,adelay={int((pos[k]-min(.06,a))*1000)}:all=1[a{n}];';lab+=f'[a{n}]'
f+=f'{lab}amix=inputs={len(K)}:normalize=0,apad,atrim=0:{END:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[o]'
subprocess.run(['ffmpeg','-y','-v','error','-i',SRC,'-filter_complex',f,'-map','[o]','-ar','44100','-ac','1','vo/mix.wav'],check=True,stderr=subprocess.DEVNULL)
tl=[]
for i in range(1,9):
    ks=[k for k in K if k[0]==str(i)];st=0 if i==1 else pos[[k for k in K if k[0]==str(i-1)][-1]]+(lambda r:r[1]-r[0])(R[[k for k in K if k[0]==str(i-1)][-1]])+.4
    tl.append([i,st,[(int(k[2]),pos[k]-.1) for k in ks if k[2]!='0'],None])
for a,b in zip(tl,tl[1:]): a[3]=b[1]
tl[-1][3]=END;json.dump([tl,pos],open('vo/tl.json','w'))
for x in tl: print([x[0],round(x[1],1),[(c,round(v,1)) for c,v in x[2]],round(x[3],1)])
if sys.argv[1]=='s':
    q=[]
    for k in K: q+=[pos[k]+(R[k][1]-R[k][0])*z for z in(.45,.97)]
    q+=[tl[1][1]+.35,tl[5][1]+.35]
    I=M.render(tl,None,None,q);o=np.vstack([np.hstack([cv2.resize(x,(400,225),interpolation=cv2.INTER_AREA) for x in (I+[I[-1]]*4)[r:r+6]]) for r in range(0,54,6)]);cv2.imwrite('/tmp/o/st.jpg',o)
else: M.render(tl,'SANDBOX_LAB_紹介動画.mp4','vo/mix.wav')
