from playwright.sync_api import sync_playwright as P
from PIL import Image
import os,mimetypes,re
R='/home/claude/cloud-edge-site';sent=[]
def h(r):
    u=r.request.url
    if u.startswith('https://cloud-edge.tokyo'):
        f=R+re.split('[?#]',u[24:])[0];f+='index.html' if f.endswith('/') else ''
        return r.fulfill(path=f,content_type=mimetypes.guess_type(f)[0]) if os.path.exists(f) else r.fulfill(status=404)
    if 'script.google.com' in u: sent.append(r.request.post_data);return r.fulfill(body='ok')
    r.abort()
with P() as p:
    b=p.chromium.launch();I=[]
    for w in (390,1280):
        g=b.new_page(viewport={'width':w,'height':900},reduced_motion='reduce');er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/*',h);g.goto('https://cloud-edge.tokyo/lab/')
        t=lambda k,x:g.click(f'#sv [data-s={k}][data-x="{x}"]')
        g.click('#go');print(g.inner_text('#n2'))
        def shot(): g.wait_for_timeout(500);g.locator('#sv').screenshot(path='/tmp/z.png');I.append(Image.open('/tmp/z.png').convert('RGB').copy())
        t('ind','コンサル');t('pos','個人事業主');shot();g.click('#go');t('lv','ほぼ毎日 仕事で使っている');t('ai','まだ ない');t('ai','ChatGPT');t('ai','Claude');print(g.eval_on_selector_all('#sv [data-s=ai][aria-pressed=true]','e=>e.map(x=>x.dataset.x)'));t('paid','使っている');shot()
        g.click('[data-ft="4"]');g.fill('#f-name','山田');print('苗字だけ',g.evaluate("checks===undefined") if 0 else '');g.fill('#f-name','山田 太郎');g.fill('#f-mail','a@b.co');t('age','40代');g.select_option('#f-area','長野県');g.click('#go');print(g.inner_text('#n2'),'→今のタブ',g.inner_text('[data-ft][aria-selected=true]').replace('\n',''))
        t('how','1月26日 会場で参加');t('want','自分のアイデアを 発表したい');shot();g.click('[data-ft="4"]');shot();g.fill('#f-name','山田');g.click('#go');print('苗字だけ→',g.inner_text('#n2'));g.fill('#f-name','山田 太郎');g.click('#go');g.wait_for_timeout(300);print('300ms',g.is_visible('#ok'),'|',g.inner_text('#n2') if g.is_visible('#n2') else '-','|',g.inner_text('#go') if g.is_visible('#go') else '-');g.wait_for_timeout(3000);print(w,'完了',g.is_visible('#ok'),er,g.evaluate('document.documentElement.scrollWidth'))
    print('送信数',len(sent));I=[I[3],I[7]]
    o=Image.new('RGB',(sum(i.width+10 for i in I),max(i.height for i in I)),'#888');x=0
    for i in I:o.paste(i,(x,0));x+=i.width+10
    o.save('/tmp/o.png')
