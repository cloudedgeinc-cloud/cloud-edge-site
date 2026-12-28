# 動く部品を1つずつ透明の絵にする
import json,subprocess,os,glob
from concurrent.futures import ThreadPoolExecutor
from pptx import Presentation
from pptx.dml.color import RGBColor
import cv2,numpy as np
P='{http://schemas.openxmlformats.org/presentationml/2006/main}'
D=json.load(open('steps.json'));os.makedirs('ly',exist_ok=True)
p=Presentation('SANDBOX_LAB.pptx');order={}
for i,s in enumerate(p.slides,1):
    d=D.get(str(s.part.partname),{});order[i]=[(sh.shape_id,)+tuple(d[str(sh.shape_id)]) for sh in s.shapes if str(sh.shape_id) in d]
json.dump(order,open('ly/order.json','w'))
N=max(len(v) for v in order.values());print(N,sum(map(len,order.values())))
def one(k,col=None):
    p=Presentation('SANDBOX_LAB.pptx')
    for i,s in enumerate(p.slides,1):
        o=order[i];keep=None if k<0 else (o[k][0] if k<len(o) else -1);ids={x[0] for x in o}
        for sh in list(s.shapes):
            if (k<0 and sh.shape_id in ids) or (k>=0 and sh.shape_id!=keep): sh._element.getparent().remove(sh._element)
        if k>=0:
            b=s._element.cSld.find(P+'bg'); b is not None and s._element.cSld.remove(b)
            s.background.fill.solid();s.background.fill.fore_color.rgb=RGBColor.from_string(col)
        t=s._element.find(P+'timing'); t is not None and s._element.remove(t)
    f=f'ly/L{k}{col}';p.save(f+'.pptx')
    subprocess.run(['python3','/mnt/skills/public/pptx/scripts/office/soffice.py','--headless',f'-env:UserInstallation=file:///tmp/lo{k%2}','--convert-to','pdf','--outdir','ly',f+'.pptx'],capture_output=True)
    if k<0: subprocess.run(['pdftocairo','-png','-scale-to-x','1920','-scale-to-y','1080',f+'.pdf','ly/base'])
    else:
        for i in order:
            if k<len(order[i]): subprocess.run(['pdftocairo','-png','-singlefile','-f',str(i),'-l',str(i),'-scale-to-x','1920','-scale-to-y','1080',f+'.pdf',f'ly/{col}{i}_{k}'])
def lane(q):
    for k in range(-1,N):
        if k%2==q:
            if k<0: one(k);continue
            one(k,'FFFFFF');one(k,'000000')
            for i in order:
                if k<len(order[i]):
                    w,b=[cv2.imread(f'ly/{c}{i}_{k}.png').astype(np.int16) for c in ('FFFFFF','000000')]
                    al=np.clip(255-(w-b).max(2),0,255)
                    cv2.imwrite(f'ly/s{i}_{k}.png',np.dstack([np.clip(b,0,255),al]).astype(np.uint8))
with ThreadPoolExecutor(2) as e: list(e.map(lane,(0,1)))
print(len(glob.glob('ly/s*_*.png')),len(glob.glob('ly/base*.png')))
