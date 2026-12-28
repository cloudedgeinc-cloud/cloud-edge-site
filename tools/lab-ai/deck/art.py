import sys,base64,math,random;sys.path.insert(0,'/home/claude/logo');import gold
from playwright.sync_api import sync_playwright as P
R='/home/claude/cloud-edge-site/'
Y=1012
wave=lambda d,c,g='':f'<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0"><defs><linearGradient id="w"><stop stop-color="{c}" stop-opacity=".35"/><stop offset=".5" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity=".6"/></linearGradient></defs>{g}<path d="{d}" fill="none" stroke="url(#w)" stroke-width="5" stroke-linecap="round"/></svg>'
def bg(css,d,c,ex=''): return f'<body style="margin:0;width:1920px;height:1080px;position:relative;overflow:hidden;background:{css}">{ex}{wave(d,c)}</body>'
D1=f'M-5 {Y}C500 {Y} 700 1046 1000 1046S1500 {Y} 1925 {Y}'
rnd=random.Random(4)
# 1枚目　光の軌道
CX,CY=1425,505
def orbit(rx,ry,rot,op,w,i): return f'<g transform="translate({CX} {CY}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" fill="none" stroke="url(#o{i})" stroke-width="{w}" opacity="{op}"/></g>'
stars=''.join(f'<circle cx="{CX+rnd.gauss(20,215):.0f}" cy="{CY+rnd.gauss(0,230):.0f}" r="{rnd.choice([1.2,1.6,2.2,3])}" fill="{rnd.choice(["#F6E2A4","#C9F5F0","#fff"])}" opacity="{rnd.uniform(.25,.85):.2f}"/>' for _ in range(90))
OR=[(415,155,-24),(350,300,14),(470,222,28)]
o1=f'<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0"><defs>'+''.join(f'<linearGradient id="o{i}" x1="0" y1="{i%2}" x2="1" y2="{1-i%2}"><stop stop-color="#F6E2A4" stop-opacity="{.95 if i!=1 else .15}"/><stop offset=".5" stop-color="{"#E0B856" if i!=1 else "#9BE6E0"}" stop-opacity=".5"/><stop offset="1" stop-color="{"#9BE6E0" if i!=1 else "#F6E2A4"}" stop-opacity="{.25 if i!=1 else .9}"/></linearGradient>' for i in range(3))+f'<radialGradient id="gl"><stop stop-color="#F6E2A4" stop-opacity=".55"/><stop offset=".35" stop-color="#62D5CE" stop-opacity=".3"/><stop offset="1" stop-color="#0ABAB5" stop-opacity="0"/></radialGradient><radialGradient id="sh"><stop stop-color="#02363B" stop-opacity=".65"/><stop offset="1" stop-color="#02363B" stop-opacity="0"/></radialGradient></defs><circle cx="{CX}" cy="{CY}" r="410" fill="url(#gl)"/>{stars}<ellipse cx="{CX}" cy="{CY+262}" rx="190" ry="34" fill="url(#sh)"/>'+''.join(orbit(*x,1,w,i) for i,(x,w) in enumerate(zip(OR,(3,2.2,1.8))))+'</svg>'
B={1:bg('radial-gradient(46% 78% at 73% 47%,#17A9A8,rgba(8,120,125,.85) 45%,transparent 82%),radial-gradient(40% 60% at 100% 100%,rgba(201,154,53,.28),transparent 70%),linear-gradient(115deg,#033E45,#05616A 50%,#04525A)',f'M-5 1030C500 1030 800 990 1200 1010S1700 1040 1925 1000','#F0D48A',o1),
2:bg('radial-gradient(55% 80% at 100% 0,#A9E9E4,transparent 72%),radial-gradient(45% 65% at 0 100%,#FBEFC9,transparent 72%),linear-gradient(120deg,#fff,#F2FBFA)',D1,'#D9AE4A'),
3:bg('radial-gradient(48% 75% at 72% 45%,#A9EAE5,transparent 76%),radial-gradient(40% 60% at 0 100%,#D5F3F0,transparent 75%),radial-gradient(30% 45% at 100% 100%,#FBEFC9,transparent 75%),linear-gradient(120deg,#F7FDFC,#E3F7F5)',D1,'#D9AE4A'),
4:bg('radial-gradient(34% 55% at 68% 44%,#FFFFFF 10%,rgba(255,255,255,.65) 50%,transparent 80%),radial-gradient(45% 70% at 0 0,#fff,transparent 75%),radial-gradient(40% 55% at 100% 100%,#F7E2A6,transparent 75%),linear-gradient(135deg,#E9F9F7,#A5E5E0)',D1,'#C99A35'),
5:bg('radial-gradient(45% 72% at 76% 46%,#0FA9A8,transparent 76%),radial-gradient(35% 50% at 0 100%,rgba(201,154,53,.22),transparent 75%),linear-gradient(120deg,#04474E,#066A71 60%,#033A40)',D1,'#F0D48A'),
6:bg('radial-gradient(42% 62% at 50% 50%,#A5E8E3,transparent 76%),radial-gradient(35% 50% at 100% 0,#FBEFC9,transparent 75%),radial-gradient(35% 50% at 0 100%,#FBEFC9,transparent 75%),linear-gradient(120deg,#F5FCFB,#E3F7F5)',D1,'#D9AE4A'),
8:bg('radial-gradient(50% 82% at 86% 32%,#12AFAD,transparent 76%),radial-gradient(40% 50% at 20% 100%,rgba(201,154,53,.25),transparent 75%),linear-gradient(120deg,#04474E,#066A71 60%,#077C83)',D1,'#F0D48A'),
9:bg('radial-gradient(60% 90% at 15% 15%,#A5EAE4,transparent 70%),radial-gradient(45% 70% at 100% 100%,#F6DB94,transparent 72%),linear-gradient(120deg,#7FDDD6,#D3F4F1 55%,#FBEFC6)',f'M-5 {Y}C500 {Y} 1000 1050 1360 1012C1490 990 1519 960 1519 900','#C99A35')}
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1920,'height':1080})
    for k,v in B.items(): g.set_content(v);g.wait_for_timeout(100);g.screenshot(path=f'a/bn{k}.jpg',type='jpeg',quality=94)
    def png(h,n,w,ht):
        q=b.new_page(viewport={'width':w,'height':ht});q.set_content('<style>body{margin:0;background:transparent}</style>'+h);q.wait_for_timeout(250);q.screenshot(path=f'a/{n}.png',omit_background=True);q.close()
    png(f'<svg width="800" height="860" viewBox="-230 -240 460 494.5" style="filter:drop-shadow(0 0 34px rgba(246,226,164,.55))">{gold.cube("B","q",False)}</svg>','cube',800,860)
    png('<svg width="120" height="120"><defs><radialGradient id="r"><stop stop-color="#fff"/><stop offset=".22" stop-color="#FBEBB4"/><stop offset=".38" stop-color="#F0C95E" stop-opacity=".55"/><stop offset="1" stop-color="#F0C95E" stop-opacity="0"/></radialGradient></defs><circle cx="60" cy="60" r="60" fill="url(#r)"/></svg>','dot',120,120)
    png(f'<div style="position:absolute;left:50px;top:36px;width:1060px;height:826px;box-sizing:border-box;padding:34px;background:linear-gradient(135deg,#F9E7B0,#C99A35 28%,#8E6718 50%,#D9AE4A 72%,#F6E2A4);box-shadow:0 34px 50px rgba(3,50,56,.42)"><div style="width:100%;height:100%;box-sizing:border-box;padding:48px;background:linear-gradient(145deg,#fff,#F1F4F3);box-shadow:inset 0 0 16px rgba(0,0,0,.45)"><div style="width:100%;height:100%;background:url(data:image/jpeg;base64,{b64(R+"lab/img/kessan-v2.jpg")}) center/cover;box-shadow:inset 0 0 8px rgba(0,0,0,.5)"></div></div></div>','art',1160,960)
