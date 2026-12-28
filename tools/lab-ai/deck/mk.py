import sys,base64;sys.path.insert(0,'/home/claude/logo');import gold
from playwright.sync_api import sync_playwright as P
R='/home/claude/cloud-edge-site/lab/img/'
b=base64.b64encode(open(R+'ogp-gold.jpg','rb').read()).decode()
with P() as p:
    B=p.chromium.launch();g=B.new_page(viewport={'width':570,'height':636})
    g.set_content(f'<style>body{{margin:0}}</style><svg width="570" height="636" viewBox="-190 -212 380 424">{gold.cube("B","m",False)}</svg>');g.screenshot(path='a/mark.png',omit_background=True)
    g=B.new_page(viewport={'width':1200,'height':630})
    g.set_content(f'<body style="margin:0;width:1200px;height:630px;position:relative;background:url(data:image/jpeg;base64,{b})"><div style="position:absolute;left:0;top:396px;width:640px;height:150px;background:#fff"></div><div style="position:absolute;left:70px;top:398px;font:700 44px/60px \'Noto Serif CJK JP\';color:#0A2E33;white-space:nowrap"><span style="color:#8F6B17">想像の外を</span><br>マーケティングのアイデアに</div></body>');g.wait_for_timeout(500);g.screenshot(path=R+'ogp-v3.jpg',type='jpeg',quality=93)
