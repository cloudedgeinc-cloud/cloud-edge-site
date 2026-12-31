from playwright.sync_api import sync_playwright as P
import urllib.request as U,json,os,mimetypes,re
R='/home/claude/cloud-edge-site';B='http://127.0.0.1:8124'
def ctx(b,w,h,ua=None,st=False):
    c=b.new_context(viewport={'width':w,'height':h},user_agent=ua,has_touch=bool(ua));g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
    def f(rt):
        u=rt.request.url
        if 'script.google.com' in u:
            r=U.urlopen(U.Request(B,rt.request.post_data.encode()));return rt.fulfill(body=r.read(),headers={'access-control-allow-origin':'*'})
        if u.startswith('https://cloud-edge.tokyo'):
            p=R+re.split('[?#]',u[24:])[0];p+='index.html' if p.endswith('/') else ''
            return rt.fulfill(path=p,content_type=mimetypes.guess_type(p)[0] or 'application/json') if os.path.exists(p) else rt.fulfill(status=404)
        rt.abort()
    g.route('**/*',f)
    if st:g.add_init_script("Object.defineProperty(navigator,'standalone',{get:()=>true})")
    return g,er
IP='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1';S='https://cloud-edge.tokyo/lab/studio/';W='さくらのやま2027'
sh=lambda g,n:g.screenshot(path=n+'.png')
with P() as p:
    b=p.chromium.launch();code=U.urlopen(B+'/start').read().decode()
    g,er=ctx(b,390,844,IP);g.goto(S+'#start='+code);g.wait_for_timeout(300);sh(g,'s1');g.fill('#gw','みじかい');g.click('#gs');g.wait_for_timeout(300);print(g.inner_text('#ge'));g.fill('#gw',W);g.click('#gs');g.wait_for_timeout(400);sh(g,'s2');print('案内',g.inner_text('#gb h2'),g.url)
    a,ea=ctx(b,390,844,IP,True);a.goto(S);a.wait_for_timeout(300);sh(a,'s3');a.fill('#gw','ちがうことば');a.click('#gs');a.wait_for_timeout(300);print(a.inner_text('#ge'));a.fill('#gw',W);a.click('#gs');a.wait_for_timeout(500);print('アプリで開いた',a.is_hidden('#gate'));sh(a,'s4')
    a.fill('#a','保険');a.click('#gz');a.wait_for_function("!document.getElementById('gz').disabled",timeout=20000);print('ガチャ',a.inner_text('#as'),a.inner_text('#wy'))
    a.click('#go');a.wait_for_timeout(700);sh(a,'s5');a.wait_for_selector('.cd',timeout=15000);a.wait_for_timeout(800);print('案',a.locator('.cd').count(),a.inner_text('.cd h3 >> nth=0'));a.screenshot(path='s6.png',full_page=True)
    a.click('[data-star] >> nth=0');a.click('[data-open] >> nth=0');a.fill('#t','枝を切って幹を残す');a.click('#sd');a.wait_for_selector('.ay time',timeout=9000);print('磨く',a.locator('#vr button').count(),a.inner_text('#ts') if a.is_visible('#ts') else '')
    m,em=ctx(b,1280,860);m.goto(S);m.wait_for_timeout(300);m.fill('#gw',W);m.click('#gs');m.wait_for_timeout(900);print('Macで見える',m.inner_text('#nf'),m.inner_text('#nl'));m.click('[data-tab=log]');m.click('.rw button');m.wait_for_timeout(300);print(m.inner_text('.me')[:12],'マイク',m.is_visible('#mc'))
    U.urlopen(B+'/fail1');m.click('[data-do=back]');m.click('[data-tab=now]');m.fill('#a','飲食');m.fill('#b','盆栽');m.click('#go');m.wait_for_timeout(2500);print('失敗',m.inner_text('#msg'));U.urlopen(B+'/fail0')
    m.fill('#b','漫才、怪談');m.click('#go');m.wait_for_selector('.cd',timeout=9000);print('並べる',m.locator('.cd').count(),m.inner_text('#eq'));m.wait_for_timeout(700);sh(m,'s7')
    t,et=ctx(b,390,844,None);t.goto(S);t.fill('#gw',W);t.click('#gs');t.wait_for_selector('.dv');sh(t,'s8');print('3台目',t.inner_text('.bx2').replace('\n',' '));t.click('.dv >> nth=0');t.wait_for_timeout(600);print('入れ替え',t.is_hidden('#gate'))
    a.reload();a.wait_for_timeout(900);print('外れた携帯',a.is_visible('#gate'),a.inner_text('#ge'))
    a.fill('#gw',W);a.click('#gs');a.wait_for_selector('.dv');a.click('.dv >> nth=1');a.wait_for_timeout(900);print('戻る',a.is_hidden('#gate'),a.inner_text('#nf'))
    print(er,ea,em,et,a.evaluate('document.documentElement.scrollWidth'),json.loads(U.urlopen(B+'/state').read())['log'][-2:])
