exec(open('/home/claude/tools/ext.py').read().split('with P() as p:')[0])
with P() as p:
    b=p.chromium.launch()
    for w,H in((390,760),(1280,800)):
        g=b.new_page(viewport={'width':w,'height':H});g.route('**/*',h);g.goto('https://cloud-edge.tokyo/lab/');g.wait_for_timeout(3200);g.mouse.move(w/2,H/2)
        y=g.evaluate("document.querySelector('.pin').getBoundingClientRect().top+scrollY");g.evaluate(f"scrollTo({{top:{y}-innerHeight*.8,behavior:'instant'}})");g.wait_for_timeout(300);L=[];I=[];last=None;stuck=0
        for n in range(16):
            g.mouse.wheel(0,70);g.wait_for_timeout(110);t,k,e=g.evaluate("[Math.round(document.querySelector('.jp1').getBoundingClientRect().top),document.querySelector('#nl').textContent,document.querySelector('.pin').classList.contains('end')]")
            if last is not None and t==last: stuck+=1
            last=t;L.append(f'{t}:{k}{"★" if e else ""}')
            if n%3==2: g.screenshot(path='/tmp/z.png');I.append(Image.open('/tmp/z.png').convert('RGB').resize((int(w*420/H),420)))
        print(w,'止まった回数',stuck,'場面の高さ',g.evaluate("Math.round(document.querySelector('.pin').offsetHeight/innerHeight*100)"),'%',L);sheet(I,f'/tmp/p{w}.png')
