import re,base64
from playwright.sync_api import sync_playwright as P
R='/home/claude/cloud-edge-site/'
s=open(R+'lab/index.html',encoding='utf8').read()
S='M0.0 -200.0L173.2 -100.0L173.2 -19.2L0.0 -119.2ZM0.0 -200.0L-173.2 -100.0L-173.2 -100.0L-68.2 -79.8L0.0 -119.2ZM-173.2 -100.0L-68.2 -79.8L173.2 59.6L173.2 100.0L68.2 79.8L-173.2 -59.6ZM0.0 200.0L173.2 100.0L173.2 100.0L68.2 79.8L0.0 119.2ZM0.0 200.0L-173.2 100.0L-173.2 19.2L0.0 119.2Z'
T='M0 -200L173.2 -100L0 0L-173.2 -100Z';L='M-173.2 -100L0 0L0 200L-173.2 100Z';Q='M173.2 -100L173.2 100L0 200L0 0Z'
V={ # 上面 左面 右面 のS / 溝 上 左 右
'A':(('#FFF1BE','#E9C65E'),('#E3BA4C','#C5952B'),('#B98A28','#8C6414'),('#0A8F8C','#087A78','#06605F')),
'B':(('#FFF1BE','#E9C65E'),('#E3BA4C','#C5952B'),('#B98A28','#8C6414'),('#9BE6E0','#5FCFC8','#38B5AE')),
'C':(('#FFF6D2','#F2D679'),('#EFCB63','#D9AA3C'),('#CFA036','#A97C1E'),('#7A5710','#6B4B0C','#543A08'))}
def cube(k,u,sh=True):
    t,l,r,g=V[k];gr=lambda n,c,a:f'<linearGradient id="{u}{n}" gradientUnits="userSpaceOnUse" x1="{a[0]}" y1="{a[1]}" x2="{a[2]}" y2="{a[3]}"><stop stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}"/></linearGradient>'
    d='<defs>'+gr('t',t,(-60,-200,60,0))+gr('l',l,(-170,-80,0,190))+gr('r',r,(170,-80,20,190))+''.join(f'<clipPath id="{u}c{n}"><path d="{p}"/></clipPath>' for n,p in(('t',T),('l',L),('r',Q)))+(f'<filter id="{u}s" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#043C3E" flood-opacity=".34"/></filter>' if sh else '')+'</defs>'
    return d+f'<g{f" filter=\"url(#{u}s)\"" if sh else ""}>'+''.join(f'<path d="{p}" fill="{c}"/>' for p,c in zip((T,L,Q),g))+''.join(f'<g clip-path="url(#{u}c{n})"><path d="{S}" fill="url(#{u}{n})" stroke="url(#{u}{n})" stroke-width=".8"/></g>' for n in 'tlr')+'</g>'
def icon(k,u): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-307 -307 614 614"><defs><linearGradient id="{u}bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0abab5"/><stop offset="1" stop-color="#7fe0da"/></linearGradient></defs><rect x="-307" y="-307" width="614" height="614" fill="url(#{u}bg)"/>{cube(k,u)}</svg>'
if __name__=='__main__':
    b64=lambda f:'data:image/png;base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
    ce=b64('corporate/img/icon-512.png');now=b64('lab/img/icon-512.png')
    cell=lambda t,h:f'<div class="c"><p>{t}</p><div class="b">{h}</div><div class="r"><div class="s">{h}</div><img class="s" src="{ce}"></div></div>'
    H='<style>*{box-sizing:border-box}body{margin:0;width:1500px;padding:44px;background:#F1F5F5;font-family:"Noto Sans CJK JP","Noto Sans JP",sans-serif;color:#0A2E33}.g{display:grid;grid-template-columns:repeat(4,1fr);gap:28px}p{margin:0 0 16px;font-size:25px;font-weight:700}.b{width:300px;height:300px;border-radius:68px;overflow:hidden;box-shadow:0 18px 40px rgba(0,60,60,.24)}.b svg,.b img,.s svg,.s img{display:block;width:100%;height:100%}.r{display:flex;gap:22px;margin-top:28px}.s{width:92px;height:92px;border-radius:21px;overflow:hidden;box-shadow:0 6px 14px rgba(0,60,60,.2)}</style><div class="g">'+cell('いま（白）',f'<img src="{now}">')+cell('A　溝が深い青緑',icon('A','a'))+cell('B　溝が明るい水色',icon('B','b'))+cell('C　全部ゴールド',icon('C','c'))+'</div>'
    with P() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1500,'height':600});g.set_content(H);g.wait_for_timeout(300);g.screenshot(path='SANDBOX_LAB_gold.png',full_page=True)
