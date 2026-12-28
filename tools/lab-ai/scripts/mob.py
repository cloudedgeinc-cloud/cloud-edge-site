exec(open('/home/claude/tools/ext.py').read().split('with P() as p:')[0])
CH='''(root)=>{const W=innerWidth,o=[];for(const e of (root?document.querySelector(root):document.body).querySelectorAll('*')){if(e.closest('svg')&&e.tagName!='svg')continue;const r=e.getBoundingClientRect();if(!r.width||!r.height||getComputedStyle(e).visibility=='hidden')continue;let clip=0;for(let p=e.parentElement;p&&p!=document.body;p=p.parentElement){const c=getComputedStyle(p);if(/auto|scroll|hidden|clip/.test(c.overflowX)){clip=1;break}}if(!clip&&(r.left<-1||r.right>W+1)&&e.id!='th'&&!e.closest('#th'))o.push((e.id||e.className?.baseVal||e.className||e.tagName)+':'+Math.round(r.left)+'〜'+Math.round(r.right));
// 文字が画面端に近すぎないか・箱から文字があふれていないか
if([...e.childNodes].some(n=>n.nodeType==3&&n.data.trim())&&!e.closest('.vh')){const g=document.createRange();g.selectNodeContents(e);const q=g.getBoundingClientRect();if(q.width&&(q.left<10||q.right>W-8)&&!clip)o.push('端に近い '+e.textContent.trim().slice(0,14)+' '+Math.round(q.left)+'〜'+Math.round(q.right));if(e.tagName=='BUTTON'&&e.scrollWidth>e.clientWidth+1)o.push('あふれ '+e.textContent.slice(0,12))}}return [...new Set(o)].slice(0,12)}'''
WR='''()=>[...document.querySelectorAll('main .wrap')].filter(e=>e.offsetWidth).map(e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return [Math.round(r.left+parseFloat(c.paddingLeft)),Math.round(innerWidth-r.right+parseFloat(c.paddingRight))]}).filter(([a,b])=>Math.abs(a-b)>2)'''
with P() as p:
    b=p.chromium.launch();wk=None
    for w,H in((320,568),(375,667),(412,915),(768,1024)):
        g=b.new_page(viewport={'width':w,'height':H},is_mobile=w<900,has_touch=True,device_scale_factor=1);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/*',h);g.goto('https://cloud-edge.tokyo/lab/');g.wait_for_timeout(3100);out={}
        # 一度 下まで流して 動きをすべて出す
        for y in range(0,g.evaluate('document.documentElement.scrollHeight'),int(H*.6)): g.evaluate(f"scrollTo({{top:{y},behavior:'instant'}})");g.wait_for_timeout(45)
        g.wait_for_timeout(700);out['全体']=g.evaluate(CH,None);out['左右の余白の差']=g.evaluate(WR);out['見えない']=g.evaluate("[...document.querySelectorAll('main [data-r],main .tm li,main .jy li')].filter(e=>e.offsetParent&&+getComputedStyle(e).opacity<.9).map(e=>e.textContent.slice(0,12))")
        out['横に動く']=g.evaluate("(scrollTo({left:200,behavior:'instant'}),Math.round(scrollX))")
        for k in('kessan','bot'):
            g.evaluate(f"document.querySelector('[data-ex={k}]').click()");g.wait_for_timeout(900);out[k]=g.evaluate(CH,f'#x-{k}')+g.evaluate(f"(()=>{{const x=document.querySelector('#x-{k} .xs');return x.scrollWidth>x.clientWidth+1?['中が横にずれる']:[]}})()");g.keyboard.press('Escape');g.wait_for_timeout(450)
        q=lambda s:g.evaluate(f"document.querySelector('{s}').click()")
        q('[data-c="介護・福祉"]');g.wait_for_timeout(500)
        for c in('新しいお客様が増えない','ボードゲーム','何かを作る','受験勉強','話しやすい'):
            q(f'[data-c="{c}"]');out['質問']=out.get('質問',[])+g.evaluate(CH,'#app');q('[data-d=fwd],[data-d=read]') if c!='話しやすい' else q('[data-d=read]');g.wait_for_timeout(120)
        g.wait_for_selector('#ic',timeout=9000);g.wait_for_timeout(500);q('[data-cr]');g.wait_for_timeout(1300);out['案']=g.evaluate(CH,'#app')
        for n in range(1,5): q(f'[data-ft="{n}"]');g.wait_for_timeout(60);out[f'フォーム{n}']=g.evaluate(CH,'#sv')
        print(w,'×',H,{k:v for k,v in out.items() if v} or '問題なし',er)
        if w in():
            g.evaluate("scrollTo({top:0,behavior:'instant'})");T=g.evaluate('document.documentElement.scrollHeight');I=[]
            for y in range(0,T,H-70):
                g.evaluate(f"scrollTo({{top:{y},behavior:'instant'}})");g.wait_for_timeout(650);g.screenshot(path='/tmp/z.png');I.append(Image.open('/tmp/z.png').convert('RGB').copy())
            m=len(I)//2+1;sheet(I[:m],f'/tmp/m{w}a.png');sheet(I[m:],f'/tmp/m{w}b.png');print(len(I),'枚')
