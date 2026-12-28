import json,subprocess,copy,cv2,numpy as np,glob,os
from pptx import Presentation
D=json.load(open('steps.json'));mx={k:max(v[0] for v in d.values()) for k,d in D.items()}
os.makedirs('st',exist_ok=True)
for k in range(max(mx.values())+1):
    p=Presentation('SANDBOX_LAB.pptx')
    for s in p.slides:
        for sh in list(s.shapes):
            v=D.get(str(s.part.partname),{}).get(str(sh.shape_id))
            if v and v[0]>k: sh._element.getparent().remove(sh._element)
        t=s._element.find('{http://schemas.openxmlformats.org/presentationml/2006/main}timing')
        if t is not None: s._element.remove(t)
    p.save(f'st/k{k}.pptx')
    subprocess.run(['python3','/mnt/skills/public/pptx/scripts/office/soffice.py','--headless','--convert-to','pdf','--outdir','st',f'st/k{k}.pptx'],capture_output=True)
    subprocess.run(['pdftoppm','-jpeg','-r','96','-scale-to-x','1280','-scale-to-y','720',f'st/k{k}.pdf',f'st/k{k}'])
im=lambda k,i:cv2.imread(f'st/k{k}-{i}.jpg')
ff=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 30 -i - -c:v libx264 -crf 20 -pix_fmt yuv420p -movflags +faststart SANDBOX_LAB_動きの確認.mp4'.split(),stdin=subprocess.PIPE)
w=lambda f:ff.stdin.write(f.tobytes());prev=None;keys=[]
for i in range(1,9):
    n=mx[f'/ppt/slides/slide{i}.xml'];a=im(0,i)
    if prev is not None:
        for t in range(1,22):
            q=t/21;q=q*q*(3-2*q);x=int(1280*q);f=np.concatenate([prev[:,x:],a[:,:x]],1);w(np.ascontiguousarray(f))
    for _ in range(36): w(a)
    keys.append(a)
    for k in range(1,n+1):
        b=im(k,i)
        for t in range(1,19): w(cv2.addWeighted(b,t/18,a,1-t/18,0))
        for _ in range(46 if k<n else 62): w(b)
        a=b;keys.append(b)
    prev=a
ff.stdin.close();ff.wait()
c=4;r=-(-len(keys)//c);o=np.full((r*250,c*440,3),136,np.uint8)
for i,k in enumerate(keys): o[i//c*250:i//c*250+242,i%c*440:i%c*440+430]=cv2.resize(k,(430,242),interpolation=cv2.INTER_AREA)
cv2.imwrite('K.png',o);print(len(keys),mx)
