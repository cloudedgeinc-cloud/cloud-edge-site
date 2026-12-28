# 読み上げの間を見つけて 25の段落に区切る
import numpy as np,subprocess,re,sys
def segs(path):
    pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
    h=160;n=len(pcm)//h;e=np.sqrt((pcm[:n*h].reshape(n,h)**2).mean(1)+1e-12);db=20*np.log10(e);th=np.percentile(db,95)-32
    v=db>th;S=[];i=0
    while i<n:
        if not v[i]:
            j=i
            while j<n and not v[j]: j+=1
            if j-i>=18: S.append((i/100,j/100))
            i=j
        else: i+=1
    return S,n/100
KANA=re.compile('[ぁ-んァ-ヶー]')
def mora(t):
    x=0
    for c in t:
        if c in '、。・　 ': continue
        if c in 'ゃゅょャュョァィェォ': continue
        x+=1 if KANA.match(c) else (2.0 if c.isascii() else 1.85)
    return x
def align(path,txt='vo/script.txt'):
    L=[l.rstrip('\n').split('|') for l in open(txt,encoding='utf8') if l.strip()]
    S,T=segs(path);lead=S[0][1] if S[0][0]==0 else 0;tail=S[-1][0] if S[-1][1]>=T-.05 else T
    P=[s for s in S if s[0]>0 and s[1]<T-.05];K=len(L)
    # 文章の長さの見込み　拍＋句読点の間
    w=[mora(t)*.125+t[:-1].count('、')*.28+t[:-1].count('。')*.6 for _,t in L]
    sp=tail-lead;best=None
    for sc in np.linspace(.75,1.35,25):
        W=[x*sc for x in w];N=len(P);INF=1e9
        C=np.full((K,N),INF);B=np.zeros((K,N),int)
        c=lambda a,b,k:((b-a-W[k])/(.35+.16*W[k]))**2
        g=[1.6*max(0,.95-(s[1]-s[0]))*4 for s in P]
        for j in range(N): C[0,j]=c(lead,P[j][0],0)+g[j]
        for k in range(1,K-1):
            for j in range(k,N):
                q=[C[k-1,i]+c(P[i][1],P[j][0],k) for i in range(j)];i=int(np.argmin(q));C[k,j]=q[i]+g[j];B[k,j]=i
        q=[C[K-2,i]+c(P[i][1],tail,K-1) for i in range(N)];i=int(np.argmin(q))
        if best is None or q[i]<best[0]:
            pt=[i]
            for k in range(K-2,0,-1): pt.append(B[k,pt[-1]])
            best=(q[i],sc,pt[::-1])
    cut=[P[i] for i in best[2]];st=[lead]+[c[1] for c in cut];en=[c[0] for c in cut]+[tail]
    return [(l[0],a,b,w[k]*best[1],(cut[k][1]-cut[k][0]) if k<K-1 else 0) for k,(l,a,b) in enumerate(zip(L,st,en))],best[:2],sorted((round(s[1]-s[0],2) for s in P),reverse=True)
if __name__=='__main__':
    r,b,g=align(sys.argv[1]);print(b);print('長い間',g[:34])
    for x in r: print(x[0],*[f'{v:.2f}' for v in x[1:3]],'長さ%.1f 見込み%.1f 間%.2f'%(x[2]-x[1],x[3],x[4]))
