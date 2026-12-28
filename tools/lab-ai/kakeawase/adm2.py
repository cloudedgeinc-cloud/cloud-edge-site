from playwright.sync_api import sync_playwright as P
MOCK='''const D=new Map(JSON.parse(localStorage.getItem('mdb')||'[]')),SN=[];const push=()=>{localStorage.setItem('mdb',JSON.stringify([...D]));SN.forEach(f=>f({docs:[...D].map(([i,x])=>({id:i,data:()=>x}))}))};
const I=n=>({title:"盆栽の積み立て手帖"+n,catch:"枝を切った日が いちばん大事でした",product:"新しく積み立てを始めた人に 小さな盆栽を渡す　毎月の積み立て日に水やりの便りが届く"+n,bridge:"すぐに結果が出ないものを 信じて待つ気持ちが同じです",mk:"机の上の盆栽を見た人が「それは何」と聞きます",ai:"便りの下書き",first:"鉢を一つ買ってみる",caution:"利益を約束しない"});
let k=0;window.DC={};
window.claude={use:async n=>n=="sample"?{json:async(t,o)=>{(window.PT??=[]).push(t);await new Promise((r,j)=>{setTimeout(r,900);o.signal?.addEventListener('abort',()=>j({code:'x'}))});if(window.FAIL)throw {code:'rate_limited'};if(t.includes("8つ選んで"))return "盆栽 忘れ物センター 寿司職人 怪談".split(' ').map(w=>({w,why:"すぐに結果が出ないものを 待つ所が似ています"}));if(t.includes("いまの仕事")){k++;const cur=I('');return {reply:"枝を切っても幹が残る、という所が効いています。暴落の日を「剪定の日」として前もって暦に入れました。ただ「切る＝売る」と受け取られるので、切るのは枝だけで積み立ては止めない、と札に書きます。",next:["剪定の日を みんなで開く","10年後の姿を 先に見せる"],idea:{...cur,title:"剪定の日",product:"暴落の日は 剪定の日と呼び 枝を一本だけ整える　幹は残り 春に芽が出る"+k}}}return {koho:["x"],ans:[1,2,3].map(i=>({alpha:"盆栽",turn:"ふつうは長期投資が大切と説く　この案は 手入れの楽しさから始める",...I(i)}))}}}:n=="db"?{collection:()=>({limit(){return this},onSnapshot(f){SN.push(f);push()}}),doc:p=>({set:async x=>{D.set(p.split('/')[1],JSON.parse(JSON.stringify(x)));setTimeout(push,30)},delete:async()=>{D.delete(p.split('/')[1]);setTimeout(push,30)}})}:n=="dictation"&&!window.NOMIC?{start:async()=>{},stop:async()=>{},onPartial:f=>DC.p=f,onFinal:f=>DC.f=f,onState:f=>DC.s=f}:null}'''
OLD='''if(!localStorage.getItem('sbx-adm'))localStorage.setItem('sbx-adm',JSON.stringify({a:'金融教育者',al:['盆栽'],res:[{a:'金融教育者',alpha:'盆栽',title:'前の案',catch:'c',product:'p',bridge:'b',mk:'m',ai:'a',first:'f',caution:'c'}],all:[]}))'''
import http.server,threading,functools
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/w/adm');h.log_message=lambda *a:0
s=http.server.ThreadingHTTPServer(('127.0.0.1',8123),h);threading.Thread(target=s.serve_forever,daemon=True).start()
with P() as p:
    b=p.chromium.launch()
    for w,H in((390,844),(1280,860)):
        c=b.new_context(viewport={'width':w,'height':H});g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('https://**',lambda r:r.abort());g.add_init_script(OLD+';'+MOCK);g.goto('http://127.0.0.1:8123/');g.wait_for_timeout(500);sh=lambda n,f=False:g.screenshot(path=f'/tmp/{n}{w}.png',full_page=f)
        print(w,'前の案',g.inner_text('.cd h3'));sh('A')
        g.click('#gz');g.wait_for_timeout(700);sh('B');t=0
        while g.is_disabled('#gz') and t<90:g.wait_for_timeout(100);t+=1
        print('止まるまで',.7+t/10,'秒',g.inner_text('#as'),g.inner_text('#wy'),g.locator('#rl .c').inner_text());g.wait_for_timeout(300);sh('C')
        g.click('#go');g.wait_for_timeout(2200);print(g.locator('.cd').count());sh('D',True)
        g.click('[data-star] >> nth=0');g.wait_for_timeout(300);print('星',g.inner_text('#nf'))
        g.click('[data-open] >> nth=0');g.wait_for_timeout(300);sh('E')
        g.click('#mc');g.evaluate("DC.p({text:'暴落のときは'})");print('声',g.input_value('#t'));g.evaluate("DC.f({text:'暴落のときは枝を切って幹を残す'})");g.evaluate("DC.p({text:'みたいな'})");sh('F');g.evaluate("DC.f({text:'みたいな育て方'})");print(g.input_value('#t'),g.inner_text('#wn'))
        g.click('#sd');g.wait_for_timeout(300);print('考え中',g.locator('#tk').count());g.wait_for_timeout(1500);print('版',g.locator('#vr button').count(),g.inner_text('#wi h3'),'変わった所',g.locator('.nw').count());sh('G',True)
        g.click('[data-hint] >> nth=0');print('提案',g.input_value('#t'));g.evaluate('FAIL=1');g.click('#sd');g.wait_for_timeout(1300);print('失敗時',repr(g.input_value('#t')),g.inner_text('#ts'),g.locator('.me').count());g.evaluate('FAIL=0');g.click('#sd');g.wait_for_timeout(1500);print('版',g.locator('#vr button').count());g.click('#vr button >> nth=0');print(g.inner_text('#wi h3'))
        g.click('[data-do=back]');g.click('[data-tab=log]');g.wait_for_timeout(700);sh('H');print('記録',g.inner_text('#nl'));g.click('[data-tab=fav]');g.wait_for_timeout(700);sh('I');g.click('[data-star]');g.wait_for_timeout(200);print('外す',g.locator('.cd').count(),g.inner_text('#ts'));g.click('#ts button');g.wait_for_timeout(200);print('戻す',g.locator('.cd').count())
        g.reload();g.wait_for_timeout(600);g.click('[data-tab=log]');g.click('.rw button');g.wait_for_timeout(300);print('再読込後のやりとり',g.locator('.me').count(),g.locator('.ay').count());g.click('[data-erase]');g.click('[data-erase]');g.wait_for_timeout(300);print('消す',g.inner_text('#nl'),'|',g.inner_text('#ts'),er,g.evaluate('document.documentElement.scrollWidth'));c.close()
