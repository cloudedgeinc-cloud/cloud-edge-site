import re,json
L=open('/home/claude/cloud-edge-site/lab/index.html').read()
bm=[x for x in L.split('\n') if x.startswith('const BM=')][0]
i=L.index(bm)+len(bm);seg=L[i:L.index('function draw()',i)]
q=re.search(r"const Q=\[\n(.*?)\n\['pain'",L,re.S).group(1);jobs=re.search(r"'(#つくる.*?)'",q).group(1)
svg=re.search(r'<svg xmlns="http://www.w3.org/2000/svg" class="mark".*?</svg>',L,re.S).group(0)
t=open('adm.src.html').read()
t=t.replace('/*SEG*/',bm+seg).replace('"@@THINK@@"',json.dumps(open('think.txt').read(),ensure_ascii=False)).replace('@@JOBS@@',jobs).replace('<!--MARK-->',svg,1).replace('<!--MARK-->',svg.replace('lgS','lgW'))
open('adm/index.html','w').write(t);print(len(t),seg[:300])
