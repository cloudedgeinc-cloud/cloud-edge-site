# 動画の最後に SANDBOX LAB のロゴの場面をつける（前の場面は描き直さない）
import cv2,numpy as np,subprocess,base64
from playwright.sync_api import sync_playwright as P
W,H,F,D=1920,1080,30,5.0
R='/home/claude/cloud-edge-site/';e=lambda f:base64.b64encode(open(f,'rb').read()).decode()
SRC='vo/src_v5.mp4'
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':H})
    fnt=f'<style>@font-face{{font-family:C;font-weight:700;src:url(data:font/woff2;base64,{e("end/package/files/cormorant-garamond-latin-700-normal.woff2")})}}body{{margin:0;width:{W}px;height:{H}px;position:relative;overflow:hidden}}</style>'
    import random;rn=random.Random(7)
    st=''.join(f'<circle cx="{960+rn.gauss(0,430):.0f}" cy="{430+rn.gauss(0,260):.0f}" r="{rn.choice([1.2,1.8,2.4,3])}" fill="{rn.choice(["#F6E2A4","#C9F5F0","#fff"])}" opacity="{rn.uniform(.25,.8):.2f}"/>' for _ in range(110))
    g.set_content(fnt+f'<div style="position:absolute;inset:0;background:radial-gradient(48% 62% at 50% 40%,#2CC3BE,rgba(10,150,152,.85) 50%,transparent 85%),radial-gradient(40% 60% at 100% 100%,rgba(201,154,53,.3),transparent 70%),linear-gradient(115deg,#033E45,#066A71 50%,#04525A)"></div><svg style="position:absolute;inset:0" viewBox="0 0 1920 1080">{st}<defs><radialGradient id="k"><stop stop-color="#02363B" stop-opacity=".6"/><stop offset="1" stop-color="#02363B" stop-opacity="0"/></radialGradient></defs><ellipse cx="960" cy="660" rx="210" ry="30" fill="url(#k)"/></svg>');g.wait_for_timeout(200);g.screenshot(path='end/bg.png')
    def lay(h,n):
        g.set_content(fnt+'<style>body{background:transparent}</style>'+h);g.wait_for_timeout(400);g.screenshot(path=f'end/{n}.png',omit_background=True)
    lay('<div style="position:absolute;left:0;right:0;top:712px;text-align:center;font:700 118px/1 C;letter-spacing:.1em;text-indent:.1em;color:#fff">SANDBOX LAB</div>','word')
    lay(f'<div style="position:absolute;left:0;right:0;top:862px;display:flex;justify-content:center;align-items:center;gap:18px;color:#D5F4F1;font:400 32px \'Noto Sans CJK JP\'">by<img src="data:image/png;base64,{e(R+"img/brand/ce_gold_white.png")}" style="height:50px"></div>','by')
subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.1','-i',SRC,'-update','1','-frames:v','3','end/last.png'])
last=cv2.imread('end/last.png');bg=cv2.imread('end/bg.png')
def prem(f):
    a=cv2.imread(f,-1).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a.astype(np.uint8)
word,by=prem('end/word.png'),prem('end/by.png');cube=prem('a/cube.png')
def crop(a):
    ys,xs=np.where(a[...,3]>0);return a[ys.min():ys.max()+1,xs.min():xs.max()+1],xs.min(),ys.min()
word,by=crop(word),crop(by)
def put(f,c,x,y,al):
    h,w=c.shape[:2];r=f[y:y+h,x:x+w];a=cv2.convertScaleAbs(cv2.cvtColor(c[...,3],cv2.COLOR_GRAY2BGR),alpha=al)
    r[:]=cv2.add(cv2.convertScaleAbs(c[...,:3],alpha=al),cv2.multiply(r,cv2.bitwise_not(a),scale=1/255))
ez=lambda q:1-(1-min(max(q,0),1))**3
def frame(t):
    q=min(max(t/.7,0),1);q=q*q*(3-2*q);f=cv2.addWeighted(last,1-q,bg,q,0) if q<1 else bg.copy()
    s=min(max((t-.45)/.75,0),1)
    if s>0:
        k=1+2.2*(s-1)**3+1.2*(s-1)**2;z=.62*(.35+.65*k);c=cv2.resize(cube,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);h,w=c.shape[:2]
        put(f,c,960-w//2,412-h//2,min(1,s*2.2))
    for (c,x,y),t0 in ((word,1.15),(by,1.55)):
        a=ez((t-t0)/.7)
        if a>0: put(f,c,x,y+int(round((1-a)*36)),a)
    return f
if __name__=='__main__':
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p end/end.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(int(D*F)): ff.stdin.write(cv2.cvtColor(frame(n/F),cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close();ff.wait()
    open('end/l.txt','w').write("file '../vo/v_only.mp4'\nfile 'end.mp4'\n")
    r=lambda c:subprocess.run(c.split(),check=True)
    r(f'ffmpeg -y -v error -i {SRC} -an -c copy vo/v_only.mp4')
    r('ffmpeg -y -v error -f concat -safe 0 -i end/l.txt -i vo/mix.wav -filter_complex [1:a]apad=pad_dur=8[a] -map 0:v -map [a] -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart SANDBOX_LAB_紹介動画.mp4')
