from playwright.sync_api import sync_playwright as P
from PIL import Image
import os,mimetypes,re
R='/home/claude/cloud-edge-site'
def h(r):
    u=r.request.url
    if u.startswith('https://cloud-edge.tokyo'):
        f=R+re.split('[?#]',u[24:])[0];f+='index.html' if f.endswith('/') else ''
        return r.fulfill(path=f,content_type=mimetypes.guess_type(f)[0]) if os.path.exists(f) else r.fulfill(status=404)
    r.abort()
def sheet(I,f):
    o=Image.new('RGB',(sum(i.width+10 for i in I),max(i.height for i in I)),'#888');x=0
    for i in I:o.paste(i,(x,0));x+=i.width+10
    o.save(f)
with P() as p:
    b=p.chromium.launch()
    for w,H in((390,844),(1280,820)):
        g=b.new_page(viewport={'width':w,'height':H},reduced_motion='reduce');er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/*',h);g.goto('https://cloud-edge.tokyo/lab/');g.wait_for_timeout(300);I=[];J=[]
        def shot(L): g.wait_for_timeout(250);g.screenshot(path='/tmp/z.png');L.append(Image.open('/tmp/z.png').convert('RGB').copy())
        for q in ('#ex','#project','#grow','#play','#session'):
            g.evaluate(f"document.querySelector('{q}').scrollIntoView({{block:'start',behavior:'instant'}})");shot(I)
        g.evaluate("document.querySelector('#ex').scrollIntoView({block:'center',behavior:'instant'})");y=g.evaluate('scrollY')
        for k in('kessan','bot'):
            g.click(f'[data-ex={k}]');shot(J)
            if k=='kessan':
                for t in (700,1400): g.evaluate(f"document.querySelector('#x-kessan .xs').scrollTop={t}");shot(J)
                g.click('#x-kessan [data-y="3"]');print('年',g.get_attribute('#ka','data-y'));g.go_back()
            else: g.keyboard.press('Escape')
            g.wait_for_timeout(400);print(w,k,'閉じた',not g.is_visible(f'#x-{k}'),'位置のずれ',g.evaluate('scrollY')-y,'overflow',repr(g.evaluate('document.documentElement.style.overflow')))
        g.click('[data-ex=bot]');g.click('#x-bot [data-xgo]');g.wait_for_timeout(700);print('試すへ',g.evaluate("Math.round(document.querySelector('#try').getBoundingClientRect().top)"),g.url,er,g.evaluate('document.documentElement.scrollWidth'))
        sheet(I,f'/tmp/a{w}.png');sheet(J,f'/tmp/b{w}.png')
