exec(open('/home/claude/tools/ext.py').read().split('with P() as p:')[0])
with P() as p:
    b=p.chromium.launch();I=[]
    for w,job,love in((390,'税理士・会計士','アート'),(390,'介護・福祉','ゲーム'),(1280,'建設・工務店','推し活')):
        g=b.new_page(viewport={'width':w,'height':900},reduced_motion='reduce');er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/*',h);g.goto('https://cloud-edge.tokyo/lab/')
        g.click(f'[data-c="{job}"]');g.wait_for_timeout(500);g.click('[data-c="新しいお客様が増えない"]');g.click('[data-d=fwd]')
        if w==390 and not I: g.locator('#app').screenshot(path='/tmp/z.png');I.append(Image.open('/tmp/z.png').convert('RGB').copy())
        g.click(f'[data-c="{love}"]')
        while g.query_selector('[data-d=fwd]'): g.click('[data-d=fwd]')
        g.click('[data-c="聞き上手"]');g.click('[data-d=read]');g.wait_for_selector('#ic',timeout=15000);g.wait_for_timeout(300)
        g.locator('#ic').screenshot(path='/tmp/z.png');I.append(Image.open('/tmp/z.png').convert('RGB').copy());print(g.inner_text('#ic h3'),er)
    # 組み合わせを総当たりして 変な穴が残らないか
    print(g.evaluate("""()=>{const J=[...document.querySelectorAll('#sv [data-s=ind]')].length;return J}"""))
    sheet(I,'/tmp/o.png')
