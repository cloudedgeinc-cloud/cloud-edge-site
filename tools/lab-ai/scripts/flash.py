# 回線を遅くして 描画された最初のコマを順に記録する
from playwright.sync_api import sync_playwright as P
from PIL import Image
import io,base64,sys,re,os,mimetypes,time,threading,http.server
R='/home/claude/cloud-edge-site'
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        f=R+s.path.split('?')[0]
        if s.path.startswith('/font.css'): time.sleep(1.2);s.send_response(200);s.send_header('content-type','text/css');s.end_headers();return
        if f.endswith('/'):f+='index.html'
        if not os.path.exists(f): s.send_response(404);s.end_headers();return
        b=open(f,'rb').read();s.send_response(200);s.send_header('content-type',mimetypes.guess_type(f)[0] or 'text/plain');s.end_headers()
        if f.endswith('html'):
            b=re.sub(rb'https://fonts\.googleapis\.com[^"\']*',b'/font.css',b)
            for i in range(0,len(b),6000): s.wfile.write(b[i:i+6000]);s.wfile.flush();time.sleep(.03)
        else: s.wfile.write(b)
v=http.server.ThreadingHTTPServer(('127.0.0.1',8140),H);threading.Thread(target=v.serve_forever,daemon=True).start()
with P() as p:
    b=p.chromium.launch()
    for name in ('初回','再読込'):
        if name=='初回': g=b.new_page(viewport={'width':390,'height':800});c=g.context.new_cdp_session(g);F=[]
        F.clear()
        def fr(e): F.append((time.time(),e['data']));c.send('Page.screencastFrameAck',{'sessionId':e['sessionId']})
        if name=='初回': c.on('Page.screencastFrame',fr);c.send('Page.startScreencast',{'format':'jpeg','quality':60,'everyNthFrame':1});t=time.time();g.goto('http://127.0.0.1:8140/lab/',wait_until='commit')
        else: t=time.time();g.reload(wait_until='commit')
        g.wait_for_timeout(4500)
        out=[];last=None
        for x,d in F:
            i=Image.open(io.BytesIO(base64.b64decode(d))).convert('RGB').resize((195,400));out.append((x-t,i))
        pick=out[:10]+out[10::max(1,len(out)//8)];o=Image.new('RGB',(200*len(pick),400));[o.paste(i,(k*200,0)) for k,(x,i) in enumerate(pick)]
        o.save(f'/tmp/fl_{name}.png');print(name,[round(x,2) for x,_ in pick])
