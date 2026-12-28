exec(open('/home/claude/tools/ext.py').read().split('with P() as p:')[0])
import sys
with P() as p:
    b=p.chromium.launch()
    for w,H in((390,760),(1280,800)):
        g=b.new_page(viewport={'width':w,'height':H},is_mobile=w<500,has_touch=w<500);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/*',h);g.goto('https://cloud-edge.tokyo/corporate/');g.wait_for_timeout(3800)
        for y in range(0,g.evaluate('document.documentElement.scrollHeight'),500): g.evaluate(f"scrollTo({{top:{y},behavior:'instant'}})");g.wait_for_timeout(60)
        g.wait_for_timeout(900);I=[]
        def at(q,o=70):
            g.evaluate(f"(()=>{{const e=document.querySelector('{q}').getBoundingClientRect();scrollTo({{top:scrollY+e.top-{o},behavior:'instant'}})}})()");g.wait_for_timeout(500);g.screenshot(path='/tmp/z.png');I.append(Image.open('/tmp/z.png').convert('RGB').copy())
        for q in('.tr','.co','.co2','.imp','.gc','.gq','.vo'): at(q)
        sheet(I,f'/tmp/c{w}.png');I=[]
        for i in range(4):
            g.evaluate(f"(()=>{{const e=document.querySelectorAll('[data-beat]')[{i}].getBoundingClientRect(),d=document.querySelector('.dgw').getBoundingClientRect(),m={'(48+d.height+innerHeight)/2' if w<500 else 'innerHeight/2+24'};scrollTo({{top:scrollY+e.top+e.height/2-m,behavior:'instant'}})}})()");g.wait_for_timeout(500);g.screenshot(path='/tmp/z.png');I.append(Image.open('/tmp/z.png').convert('RGB').copy())
        sheet(I,f'/tmp/d{w}.png');print(w,er,g.evaluate('document.documentElement.scrollWidth'),'図の高さ',g.evaluate("document.querySelector('.dgw').offsetHeight"))
