# 音声に合わせてパワポの動きを再現する
import json,cv2,numpy as np,subprocess,sys
O={int(k):v for k,v in json.load(open('ly/order.json')).items()}
W,H,F=1920,1080,30
LY={}
def layer(i,k):
    if (i,k) not in LY:
        a=cv2.imread(f'ly/s{i}_{k}.png',-1);ys,xs=np.where(a[...,3]>0)
        if len(xs)==0: LY[i,k]=None
        else:
            x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;LY[i,k]=(a[y0:y1,x0:x1].copy(),x0,y0)
    return LY[i,k]
base={i:cv2.imread(f'ly/base-{i}.png') for i in O}
def put(f,c,x,y,al):
    h,w=c.shape[:2];X0,Y0,X1,Y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if X1<=X0 or Y1<=Y0: return
    c=c[Y0-y:Y1-y,X0-x:X1-x];r=f[Y0:Y1,X0:X1]
    a=cv2.cvtColor(c[...,3],cv2.COLOR_GRAY2BGR)
    if al<1:a=cv2.convertScaleAbs(a,alpha=al)
    r[:]=cv2.add(c[...,:3] if al>=1 else cv2.convertScaleAbs(c[...,:3],alpha=al),cv2.multiply(r,cv2.bitwise_not(a),scale=1/255))
ease=lambda q:1-(1-q)**3
DUR={'fade':.5,'wipe':.6,'pop':.45,'rise':.6}
def draw(f,i,k,e,q):
    L=layer(i,k)
    if L is None or q<=0:return
    c,x,y=L;h,w=c.shape[:2]
    if q>=1: put(f,c,x,y,1);return
    s=ease(q)
    if e=='rise': put(f,c,x,y+int(round((1-s)*60)),s)
    elif e=='fade': put(f,c,x,y,s)
    elif e=='wipe': put(f,c[:,:max(1,int(w*s))],x,y,1)
    else:
        z=.6+.4*s;c2=cv2.resize(c,(max(1,int(w*z)),max(1,int(h*z))),interpolation=cv2.INTER_AREA);put(f,c2,x+(w-c2.shape[1])//2,y+(h-c2.shape[0])//2,s)
ORB=[(415,155,-24,.55,0),(350,300,14,-.4,2),(470,222,28,.33,4),(415,155,-24,.55,3.3)]
DOT=None
def sparks(f,t):
    # 軌道を回る光
    global DOT
    if DOT is None:
        d=cv2.imread('a/dot.png',-1).astype(np.float32);d[...,:3]*=d[...,3:]/255
        DOT=[cv2.resize(d,(z,z),interpolation=cv2.INTER_AREA).astype(np.uint8) for z in [44]+[int(26-k*.8) for k in range(22)]]
    for rx,ry,rot,v,ph in ORB:
        r=np.radians(rot)
        for k in range(22,-1,-1):
            D=DOT[k];z=D.shape[0];a=ph+v*(t-k*.03);x,y=rx*np.cos(a),ry*np.sin(a);X=1425+x*np.cos(r)-y*np.sin(r)-z/2;Y=505+x*np.sin(r)+y*np.cos(r)-z/2
            x0,y0=int(X),int(Y);put(f,cv2.warpAffine(D,np.float32([[1,0,X-x0],[0,1,Y-y0]]),(z+1,z+1)),x0,y0,1 if k==0 else .38*(1-k/23))
def bob(f,i,k,t):
    c,x,y=layer(i,k);h,w=c.shape[:2];dy=-9*np.sin(t*2*np.pi/5.2);c=cv2.copyMakeBorder(c,12,12,0,0,cv2.BORDER_CONSTANT)
    put(f,cv2.warpAffine(c,np.float32([[1,0,0],[0,1,dy]]),(w,h+24),flags=cv2.INTER_LINEAR),x,y-12,1)
def frame(i,clk):   # clk: {クリック番号: 経過秒}
    f=base[i].copy()
    if i==1: sparks(f,clk.get(0,0))
    for k,(_,c,e,d) in enumerate(O[i]):
        if e=='float': bob(f,i,k,clk.get(0,0))
        elif c in clk: draw(f,i,k,e,(clk[c]-d/1000)/DUR[e])
    return f
def settle(i,c): return max([d/1000+DUR[e] for _,cc,e,d in O[i] if cc==c] or [0])
def render(tl,out,wav,stills=None,rng=None):
    # tl: [(slide,開始,[(click,秒)...],終わり)]  秒は全体の時刻
    ff=None
    if stills is None: ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
    PU=.7;prev=None;n=0;total=round(tl[-1][3]*F)
    frames=range(*(rng or (0,total))) if stills is None else [round(t*F) for t in stills];last=None;lk=None;res=[]
    for n in frames:
        t=n/F;j=max(a for a in range(len(tl)) if tl[a][1]<=t+1e-6);i,st,cl,en=tl[j]
        clk={c:t-s for c,s in cl if t>=s};
        if i==1: clk[0]=t
        key=(i,)+tuple((c,round(v,3) if c==0 else min(round(v,3),settle(i,c))) for c,v in clk.items())
        q=(t-st)/PU if j else 1
        if key==lk and q>=1: f=last
        else: f=frame(i,clk)
        if q<1:
            p=tl[j-1];pf=frame(p[0],{**{c:99 for c,_ in p[2]},0:st}) if prev is None or prev[0]!=j else prev[1];prev=(j,pf)
            z=q*q*(3-2*q);x=int(W*z);f=np.concatenate([pf[:,x:],f[:,:x]],1);lk=None
        else: last,lk=f,key
        if ff: ff.stdin.write(cv2.cvtColor(np.ascontiguousarray(f),cv2.COLOR_BGR2RGB).tobytes())
        else: res.append(f)
    if ff: ff.stdin.close();ff.wait()
    return res
