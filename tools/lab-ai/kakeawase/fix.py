import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
S='/home/claude/cloud-edge-site/lab/img/kessan.jpg'
im=cv2.imread(S);H,W=im.shape[:2]
from fontTools.ttLib import TTFont
f=TTFont('/home/claude/fnt/node_modules/@fontsource/allerta-stencil/files/allerta-stencil-latin-400-normal.woff2');f.flavor=None;f.save('/tmp/st.ttf')
F=ImageFont.truetype('/tmp/st.ttf',300)
def label(t):
    b=F.getbbox(t);i=Image.new('L',(b[2]-b[0],b[3]-b[1]));ImageDraw.Draw(i).text((-b[0],-b[1]),t,font=F,fill=255);return np.array(i)
# 1行目と2行目の四隅（左上 右上 右下 左下）
def q(ox,oy,k,p):return [(ox+x/k,oy+y/k) for x,y in p]
B=[(q(590,480,4,[(105,125),(478,112),(480,212),(108,228)]),q(590,480,4,[(160,250),(450,244),(452,342),(163,356)])),
   (q(590,480,4,[(110,540),(548,520),(552,640),(116,664)]),q(590,480,4,[(172,694),(518,680),(520,798),(178,818)])),
   (q(180,700,2.6,[(66,76),(372,78),(372,168),(68,164)]),q(180,700,2.6,[(104,186),(344,192),(346,280),(106,276)])),
   (q(180,700,2.6,[(800,62),(1138,66),(1136,160),(804,158)]),q(180,700,2.6,[(840,182),(1110,186),(1108,284),(842,282)])),
   (q(180,700,2.6,[(1426,116),(1632,80),(1634,160),(1430,196)]),q(180,700,2.6,[(1452,208),(1614,180),(1616,256),(1454,290)]))]
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);m=np.zeros((H,W),np.uint8)
for a,b in B:
    for p in(a,b):
        c=np.zeros_like(m);P=np.array(p);cen=P.mean(0);P2=cen+(P-cen)*[1.03,1.10];cv2.fillPoly(c,[P2.round().astype(np.int32)],255)
        bg=np.percentile(g[c>0],80);m|=((c>0)&(g<bg-26)).astype(np.uint8)*255
m=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=1)
# リュックの文字と腕の2本線
def pol(p):
    c=np.zeros((H,W),np.uint8);cv2.fillPoly(c,[np.array([(610+x/4,330+y/4) for x,y in p]).round().astype(np.int32)],255);return c
w=((pol([(112,480),(112,390),(185,140),(236,140),(236,190),(180,480)])>0)|(pol([(270,215),(378,215),(378,304),(270,304)])>0))&(g>52)
w=cv2.dilate(w.astype(np.uint8)*255,np.ones((3,3),np.uint8),iterations=2)
o=cv2.inpaint(im,m|w,4,cv2.INPAINT_TELEA)
# 埋めた所に 壁のざらつきを戻す
n=np.random.default_rng(3).normal(0,1,(H,W)).astype(np.float32);n=cv2.GaussianBlur(n,(0,0),.9);n/=n.std();k=cv2.GaussianBlur((m>0).astype(np.float32),(0,0),1)
o=np.clip(o+(n*4.2*k)[...,None],0,255)
al=np.zeros((H,W),np.float32)
for a,b in B:
    for t,p in(('INVEST',a),('MENT',b)):
        L=cv2.dilate(np.pad(label(t),6),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));h,wd=L.shape;M=cv2.getPerspectiveTransform(np.float32([(0,0),(wd,0),(wd,h),(0,h)]),np.float32(p)*4)
        x=cv2.warpPerspective(L,M,(W*4,H*4),flags=cv2.INTER_AREA);al=np.maximum(al,cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255)
al=cv2.GaussianBlur(al,(0,0),.55);tx=1-.07*np.clip(cv2.GaussianBlur(n,(0,0),1.2)*2,0,1)
ink=np.array([24,21,21],np.float32);A=(al*.98*tx)[...,None]
o=(o*(1-A)+ink*A).clip(0,255).astype(np.uint8)
cv2.imwrite('/home/claude/fnt/kessan-v2.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,90]);cv2.imwrite('/tmp/k.png',cv2.resize(o[330:830,170:850],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
