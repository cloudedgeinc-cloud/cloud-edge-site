from playwright.sync_api import sync_playwright as P
import json,os,mimetypes,re
R='/home/claude/cloud-edge-site'
def run(url,fail):
    log=[]
    def h(r):
        u=r.request.url
        if u.startswith('https://cloud-edge.tokyo'):
            f=R+re.split('[?#]',u[len('https://cloud-edge.tokyo'):])[0]
            if f.endswith('/'):
                return r.fulfill(body=open(f+'index.html',encoding='utf8').read().replace("AI_URL=''",f"AI_URL='{url}'"),content_type='text/html')
            return r.fulfill(path=f,content_type=mimetypes.guess_type(f)[0]) if os.path.exists(f) else r.fulfill(status=404)
        if 'relay.test' in u:
            q=json.loads(r.request.post_data);log.append(q)
            if fail and q['act']!='log': return r.fulfill(body='{"ok":false,"code":"limit"}',headers={'access-control-allow-origin':'*'})
            D={'read':{'type':'夜に考える釣り人','read':'r','traits':[{'t':'a','why':'b'}],'b':[{'w':'夜明けの釣り','why':'静か'},{'w':'間の取り方','why':'x'}]},'idea':{k:'AIの'+k for k in ['usual','jump','mix','title','catch','bridge','product','ai','first','caution','prompt']},'crit':{'voices':[{'who':'お客様','say':'いい'}],'fix':'直す'}}
            return r.fulfill(body=json.dumps({'ok':True,'data':D.get(q['act'])}),headers={'access-control-allow-origin':'*'})
        if 'script.google' in u: log.append({'act':'form','t':r.request.post_data});return r.fulfill(body='ok')
        r.abort()
    g=b.new_page(viewport={'width':390,'height':800},reduced_motion='reduce');er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/*',h);g.goto('https://cloud-edge.tokyo/lab/?ref=k01')
    g.click('[data-c="税理士・会計士"]');g.wait_for_timeout(500);g.click('[data-c="値段で比べられる"]');g.click('[data-d=fwd]');g.click('[data-c="釣り"]')
    while not g.query_selector('[data-c="話しやすい"]'):g.click('[data-d=fwd]')
    g.click('[data-c="話しやすい"]');g.wait_for_timeout(500);g.click('[data-d=read]');g.wait_for_selector('#ic',timeout=20000);t=g.inner_text('#ic h3');g.click('[data-cr]');g.wait_for_selector('text=次の一手')
    g.click('[data-s=ind][data-x="コンサル"]');g.click('[data-s=pos] >> nth=1');g.click('#go');g.click('[data-s=lv] >> nth=1');g.click('[data-s=ai] >> nth=1');g.click('[data-s=paid] >> nth=1');g.click('#go');g.click('[data-s=how] >> nth=1');g.click('[data-s=want] >> nth=0');g.click('#go');g.fill('#f-name','テスト 太郎');g.fill('#f-mail','a@b.co');g.click('[data-s=age][data-x="40代"]');g.select_option('#f-area','長野県');g.click('#go');g.wait_for_timeout(600)
    print(repr(url),'失敗時' if fail else '',t,[q['act'] for q in log],'注意書き',g.is_visible('#ainote'),'番号', '利用記録の番号' in str(log),er)
    return log
with P() as p:
    b=p.chromium.launch();run('',0);l=run('https://relay.test/x',0);print(json.dumps(l[1],ensure_ascii=False));run('https://relay.test/x',1)
