from playwright.sync_api import sync_playwright as P
import re,segno
h=open('/home/claude/lab/index.html',encoding='utf8').read()
av=re.findall(r'<svg viewBox="-100 -112 200 200" class="av".*?</svg>',h)[:6]
ic=re.findall(r'<svg viewBox="0 0 120 84" class="ic".*?</svg>',h)
mark=re.search(r'<svg [^>]*class="mark".*?</svg>',h,re.S).group(0)
dn=re.search(r'<svg class="dn".*?</svg>',h,re.S).group(0)
def bg(css,extra='',line='',col='#D9AE4A'):
    return f'<body style="margin:0;width:1920px;height:1080px;position:relative;overflow:hidden;background:{css}">{extra}<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0;width:1920px;height:1080px"><path d="{line}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/></svg></body>'
wave=lambda f,top=0:f'<svg viewBox="0 0 1440 110" preserveAspectRatio="none" style="position:absolute;left:0;{"top:0;transform:scaleY(-1)" if top else "bottom:0"};width:1920px;height:130px"><path d="M0 62C220 6 420 0 700 44s520 62 740-4v71H0z" fill="{f}"/></svg>'
Y=1012
B={1:bg('radial-gradient(62% 95% at 84% 40%,#3CCBC5,rgba(10,186,181,.75) 38%,transparent 78%),linear-gradient(115deg,#05525A,#076C73 48%,#0A9DA0)',line=f'M1218 806C1218 960 1500 {Y} 1925 {Y}',col='#F0D48A'),
2:bg('radial-gradient(50% 60% at 100% 0,#D3F4F1,transparent 75%),#fff',line=f'M-5 {Y}C500 {Y} 620 1048 960 1040S1500 {Y} 1925 {Y}'),
3:bg('radial-gradient(50% 70% at 78% 45%,#D3F4F1,transparent 75%),#EBFAF8',line=f'M-5 {Y}C400 {Y} 700 1050 1000 1044S1500 {Y} 1925 {Y}'),
4:bg('radial-gradient(45% 70% at 76% 46%,#0A979A,transparent 75%),linear-gradient(120deg,#05525A,#066A71 60%,#04434A)',line=f'M-5 {Y}C500 {Y} 700 1040 1100 1040S1600 {Y} 1925 {Y}',col='#F0D48A'),
5:bg('radial-gradient(45% 60% at 50% 56%,#CDF3F0,transparent 75%),#EBFAF8',line=f'M-5 {Y}C400 {Y} 700 1046 1000 1046S1500 {Y} 1925 {Y}'),
6:bg('linear-gradient(180deg,#D3F4F1,#F3F6E2 26%,#FBEBC0 62%,#F2D591)',dn.replace('class="dn"','style="position:absolute;left:0;bottom:0;width:1920px;height:300px"').replace('#064B52','#05525A'),f'M-5 {Y}C300 {Y} 420 1044 800 1040S1500 {Y} 1925 {Y}','#F6E2A4'),
7:bg('radial-gradient(50% 80% at 88% 30%,#0A979A,transparent 75%),linear-gradient(120deg,#05525A,#066A71 60%,#077C83)',line=f'M-5 {Y}C500 {Y} 700 1040 1100 1040S1600 {Y} 1925 {Y}',col='#F0D48A'),
8:bg('radial-gradient(60% 90% at 20% 20%,#B5EDE8,transparent 70%),linear-gradient(120deg,#8FE3DD,#D3F4F1 55%,#FBEFC6)',line=f'M-5 {Y}C500 {Y} 1000 1050 1360 1012C1490 990 1519 960 1519 900',col='#C99A35')}
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1920,'height':1080})
    for k,v in B.items(): g.set_content(v);g.screenshot(path=f'a/bg{k}.jpg',type='jpeg',quality=93)
    def png(svg,name,w,ht):
        svg=re.sub(r'<svg ',f'<svg xmlns="http://www.w3.org/2000/svg" ',svg,1) if 'xmlns' not in svg[:200] else svg
        q=b.new_page(viewport={'width':w,'height':ht});q.set_content(f'<style>body{{margin:0;background:transparent}}svg{{width:{w}px;height:{ht}px;display:block}}</style>'+svg);q.screenshot(path=f'a/{name}.png',omit_background=True);q.close()
    for i,x in enumerate(av): png(x,f'av{i}',400,400)
    for i,x in enumerate(ic): png(x,f'ic{i}',600,420)
    png(mark,'mark',570,636)
    import math
    S=[(190+135*math.cos((i*11%30)/30*2*math.pi-math.pi/2),150+135*math.sin((i*11%30)/30*2*math.pi-math.pi/2)) for i in range(30)]
    for q in (1,10,30):
        n='<svg viewBox="40 0 300 300">'+''.join(f'<line x1="{S[i][0]:.1f}" y1="{S[i][1]:.1f}" x2="{S[j][0]:.1f}" y2="{S[j][1]:.1f}" stroke="#F0D48A" stroke-width="{.7 if q>10 else 1.2}" opacity=".6"/>' for i in range(q) for j in range(i))+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7 if i else 10}" fill="{"#C9F5F0" if i else "#F0D48A"}"/>' for i,(x,y) in enumerate(S[:q]))+'</svg>'
        png(n,f'net{q}',1200,1200)
    fr=re.search(r'<svg viewBox="0 0 84 64".*?</svg>',h,re.S).group(0); png(fr,'frame',840,640)
segno.make('https://cloud-edge.tokyo/lab/',error='m').save('a/qr.png',scale=20,border=2,dark='#05525A')
