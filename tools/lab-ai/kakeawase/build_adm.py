import re,json
L=open('/home/claude/cloud-edge-site/lab/index.html').read()
bm=[x for x in L.split('\n') if x.startswith('const BM=')][0]
i=L.index(bm)+len(bm);seg=L[i:L.index('function draw()',i)]
q=re.search(r"const Q=\[\n(.*?)\n\['pain'",L,re.S).group(1);jobs=re.search(r"'(#つくる.*?)'",q).group(1)
svg=re.search(r'<svg xmlns="http://www.w3.org/2000/svg" class="mark".*?</svg>',L,re.S).group(0)
t=open('adm.src.html').read()
t=t.replace('/*SEG*/',bm+seg).replace('"@@THINK@@"',json.dumps(open('think.txt').read(),ensure_ascii=False)).replace('@@JOBS@@',jobs).replace('<!--MARK-->',svg,1).replace('<!--MARK-->',svg.replace('lgS','lgW'))
open('adm/index.html','w').write(t);print(len(t),seg[:300])
# 竹田さん専用の色　白とゴールド 赤は差し色だけ
from recolor import mk,css
i=t.index('<style>');j=t.index('const BM=')
f=mk(41,.55,.92);RED=(('#9BE6E0','#D2453C'),('#5FCFC8','#AE2424'),('#38B5AE','#7F1418'))
h=t[i:j]
for a,b in RED:h=h.replace(a,b)
t=t[:i]+css(h,f).replace('</head>',open('theme.css.html').read()+'</head>',1)+t[j:]
# 後から出てくる指定より強くする
open('adm/index.html','w').write(t)
import numpy as np
from PIL import Image
for n in('think','woman','pair'):
    im=Image.open(f'/home/claude/cloud-edge-site/lab/img/{n}.png').convert('RGBA');im.thumbnail((420,9999));a=np.array(im)
    u,ix=np.unique(a[...,:3].reshape(-1,3),axis=0,return_inverse=True)
    m=np.array([mk(40,.62,1.25)(*map(int,c)) for c in u],dtype=np.uint8);a[...,:3]=m[ix.reshape(-1)].reshape(a.shape[:2]+(3,));Image.fromarray(a).save(f'adm/img/{n}.png')
