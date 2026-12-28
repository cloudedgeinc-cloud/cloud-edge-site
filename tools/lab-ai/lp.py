import re,json,subprocess
R='/home/claude/cloud-edge-site/lab/';P=R+'index.html'
L=subprocess.check_output(['git','-C','/home/claude/cloud-edge-site','show','27353b7:lab/index.html']).decode()
def r(a,b):
    global L
    assert L.count(a)==1,(L.count(a),a[:90]);L=L.replace(a,b)
# ---- data
def rd(f):
    o={};k=None
    for x in open(f).read().split('\n'):
        if not x.strip():continue
        if '|' in x:o[k].append(x.split('|'))
        else:k=x;o[k]=[]
    return o
A=rd('ai.txt');Y=rd('you.txt')
for k,v in A.items():assert len(v)==2 and all(len(x)==6 for x in v),(k,[len(x) for x in v])
for k,v in Y.items():assert [x[0] for x in v]==list('SMCFK') and all(len(x)==5 for x in v),(k,v)
assert set(A)-set(Y)=={'これから起業'} and len(A)==39-1+0 or print(len(A),len(Y),set(A)^set(Y))
Y['*']=[x.split('|') for x in '''S|仕事の{b}版|うちの仕事が 作品になったら|仕事の一日を聞き取り {b}の形で 1分か1枚の短い作品にして 名刺から見られるようにする|説明より先に 興味を持ってもらえます　見た人が 誰かに見せたくなります
M|{b}の人のための一日|同じ趣味の人から 始める|{b}を楽しむ人だけに向けた 小さなお試しを一日だけ開き 困っていることを聞く|誰に売るかが はっきりします　仲間うちの評判は いちばん早く届きます
C|{b}好きの 目利き便|選んだ理由まで 届きます|{b}で鍛えた目で 仕事に関わる物を一つ選び 理由を書いた紙と一緒に届ける|値段ではなく 目で選ばれます　次は何を選ぶのか 待ってもらえます
F|{b}の席の 試作会|完成する前に 呼びます|{b}を楽しむ席に 作りかけの商品やサービスを一つ置き 正直な感想をもらう|意見をくれた人は 応援してくれます　最初のお客様は この席から生まれます
K|{b}で語る わが仕事|百年前なら この仕事は何と呼ばれたか|仕事の始まりと意味を {b}の目で調べ 人に話したくなる一枚にする|覚えてもらえる自己紹介になります　話すたびに 思い出してもらえます'''.split('\n')]
A['*']=A['これから起業']
open(R+'ideas.js','w').write('// お試しで出す案　業種ごと　AI:AIのα　YOU:あなたのα（まとまりごと）\nwindow.LABX='+json.dumps({'AI':A,'YOU':{k:{x[0]:x[1:] for x in v} for k,v in Y.items()}},ensure_ascii=False,separators=(',',':'))+';\n')
# ---- hero
r('<small>起業家の<wbr>アイディアラボ</small>','')
r('<h1 class="mi"><span class="gs"><span class="nw">想像の外</span>を</span><br><span class="nw">マーケティングの</span><br><span class="nw">アイディアに</span></h1>','<h1 class="mi"><span class="nw">経営者のための</span><br><span class="gs"><span class="nw">AI実装ラボ</span></span></h1><p class="mi ld"><span class="nw">想像の外を</span> <span class="nw">マーケティングの</span><span class="nw">アイディアに</span></p><style>.hero .ld{font-size:clamp(20px,2.3vw,29px);line-height:1.55;margin:12px 0 10px;color:#fff}.hero h1{font-size:clamp(40px,5.6vw,70px)!important}@media(max-width:350px){.hero h1{font-size:35px!important}}</style>')
r('content="想像の外を マーケティングのアイディアに　本業 × あなたらしさ × AI の試し打ちから始まる 起業家の実験室"','content="経営者のための AI実装ラボ　想像の外を マーケティングのアイディアに　起業家同士で AIを自分の仕事に実装していく場"')
r('<title>SANDBOX LAB by CLOUD EDGE</title>','<title>SANDBOX LAB　経営者のための AI実装ラボ</title>')
r('og:title" content="SANDBOX LAB by CLOUD EDGE"','og:title" content="SANDBOX LAB　経営者のための AI実装ラボ"')
L=L.replace('img/ogp-v4.jpg','img/ogp-v5.jpg')
# ---- examples
def ex(a,b,c):return '<ul class="xs3">'+''.join(f'<li><b>{k}</b><span>{v}</span></li>' for k,v in zip(['作ったもの','配ると','本業には'],[a,b,c]))+'</ul>'
W=lambda s:s.replace('_','<wbr>')
i=L.index('<article class="card kx kc"');j=L.index('<article class="card kx kc"',i+5);e=L.index('</article>',j)+10
k1,k2=L[i:j],L[j:e]
def sub1(s,a,b):
    assert s.count(a)==1,(s.count(a),a);return s.replace(a,b)
k1=sub1(k1,'<p>決算書の<wbr>数字を 一枚の<wbr>絵に<wbr>して 毎年<wbr>届ける</p>',ex(W('決算の_数字を 一枚の_絵にして 毎年 社長に_届ける'),W('社長室に_飾られ 来た人が「これは_何ですか」と_聞く'),W('「面白い_会計士が_いる」と 紹介が_生まれる')).replace('配ると','飾ると'))
k2=sub1(k2,'<span>恋愛相談</span>','<span>恋愛カウンセラー</span>')
k2=sub1(k2,'<h3 class="mi">ドナルド・トランプ 恋愛ボット</h3>','<h3 class="mi">強気な 恋愛相談ボット</h3>')
k2=sub1(k2,'<p>いちばん弱気な<wbr>相談を いちばん強気な<wbr>相手に</p>',ex(W('恋の_悩みを_打ちこむと 強気な_答えが_返ってくる 無料の_ボット'),W('答えが_面白くて 友だちに_画面を_見せたくなる'),W('「本気の_相談は_こちらへ」で カウンセリングの_予約に_つながる')))
k2=k2.replace('ドナルド・トランプ 恋愛ボットを くわしく見る','強気な 恋愛相談ボットを くわしく見る')
k1,k2=k2.replace('--i:1','--i:0'),k1.replace('--i:0','--i:1')
L=L[:i]+k1+k2+L[e:]
r('<section id="ex" style="padding:64px 0 60px">','<style>.xs3{list-style:none;margin:12px 0 22px;display:grid;gap:8px}.xs3 li{display:grid;grid-template-columns:86px minmax(0,1fr);gap:12px;align-items:start;font-size:16px;line-height:1.65}.xs3 b{margin-top:1px;text-align:center;border-radius:99px;background:linear-gradient(100deg,#F6E7B8,#E6C878);color:#3A2A05;font-size:13.5px;line-height:26px}.xs3 li:last-child span{font-weight:700;color:#07666C}</style><section id="ex" style="padding:64px 0 60px">')
i=L.index('id="x-bot"');h=L[i:L.index('</dialog>',i)];n=sub1(h,'<span>恋愛相談</span>','<span>恋愛カウンセラー</span>');n=sub1(n,'ドナルド・トランプ <wbr>恋愛ボット','強気な <wbr>恋愛相談ボット')
n=sub1(n,'<h4 class="mi x4">あなたの','<h4 class="mi x4">恋愛カウンセラーが<wbr>配ると</h4><p class="sub">無料で_だれでも_試せる_ように_します　答えが_面白いので 友だちに_見せたくなり 話題が_広がりやすく_なります　最後に「本気の_相談は_こちらへ」と_添えれば 予約の_入口に_なります</p><h4 class="mi x4">あなたの'.replace('_','<wbr>'))
L=L.replace(h,n)
r('</article></div></div></section><dialog class="xd" id="x-kessan"','</article></div><p class="src exn">広がり方は 考え方の例です　ボットは AIが演じるもので 本人とは 関係ありません</p></div></section><dialog class="xd" id="x-kessan"')
r('お名前は 申し込みをしたときだけ','回数を数えるため IPアドレスを 外部のサービス ipify で確かめ 元に戻せない形にして 30日間だけ覚えます　お名前は 申し込みをしたときだけ')
L=L.replace('img/kessan.jpg','img/kessan-v2.jpg')
_i=L.index('id="x-kessan"');_j=L.index('</dialog>',_i);_h=L[_i:_j];_n=__import__('re').sub(r'作家本人や 絵に<wbr>登場する<wbr>企業とは','作家本人や 実在の<wbr>企業とは',_h);assert _n!=_h;L=L.replace(_h,_n)
L=re.sub(r'const CC=\[\[.*?\]\]',lambda m:'const CC='+open('/home/claude/deck/vo/cc.json').read().replace('SANDBOX LAB は','SANDBOX LABは').rstrip()[:-1]+',[218,"SANDBOX LAB"]]',L,count=1,flags=re.S)
r('LATE=206','LATE=207');r('max="222"','max="223"');r('sandbox_lab.mp4?v=5','sandbox_lab.mp4?v=6');r('video/sandbox_lab_card.mp4','video/sandbox_lab_card.mp4?v=2');r('video/sandbox_lab_loop.mp4','video/sandbox_lab_loop.mp4?v=2');L=L.replace('img/film.jpg','img/film-v2.jpg')
# ---- 実装の見出し
i=L.index('id="grow"');g=L[i:i+900];m=re.search(r'<h2[^>]*>.*?</h2>',g).group(0);print(m)
r(m,re.sub(r'>.*</h2>','><span class="nw">アイディアを</span> <span class="gs nw">会社に</span><wbr><span class="gs nw">実装するまで</span></h2>',m,count=1))
r('アイディアを ビジネスの<wbr>実行につなげる場','アイディアを 自分の会社に<wbr>実装する場')
r('<span class="byai"></span>自分では気づかなかった ＋αと</span> <span class="nw">本業を混ぜた</span> <span class="nw">アイディアが</span> 出てきます','あなたのαで 一つ</span> <span class="nw">AIが持ちこむαで 一つ</span> <span class="nw">2つの案が</span> 出てきます')
r('</head>','<script src="ideas.js?v=3" defer></script></head>')
# ---- 仕組み
S=L.split('\n')
def ix(p):
    a=[i for i,x in enumerate(S) if x.startswith(p)];assert len(a)==1,(p,a);return a[0]
a=ix('// 案を組み立てる部品');b=ix('const AL=')
S[a:b]=['''// まとまり　S 見る聞く　M 動く出かける　C 集める育てる　F 味わう集まる　K 知る
const GK={'見る・聞く':'S','体を動かす':'M','出かける':'M','集める・身につける':'C','育てる・作る':'C','食べる・飲む':'F','人と楽しむ':'F','知る':'K'},BG={};{let g;for(const x of Q[2][4].split(' '))x[0]=='#'?g=GK[x.slice(1)]:BG[x]=g}
Object.assign(BG,{バスケ:'M',バレー:'M',卓球:'M',水泳:'M',陸上:'M',武道:'M',一人旅:'M',吹奏楽:'S',バンド:'S',合唱:'S',演劇:'S',美術:'S',放送:'S',書道:'C',機械いじり:'C'});''']
a=ix('const AL=');b=ix('const KINDP=');del S[a:b]
a=ix('const grpOf=');b=ix('function readMe');S[a:b]=['''// AIにつながらないときの案　業種ごとに書き下ろしたものから選ぶ
const X=()=>window.LABX||{AI:{},YOU:{}},JB=t=>X()[t][sel('job')[0]]||X()[t]['*'];
const mkAi=n=>{const v=JB('AI')[n%2];return {src:'ai',a:A(),b:v[0],title:v[1],catch:v[2],product:v[3],bridge:v[4],mk:v[5]}};
const mkYou=b=>{const v=JB('YOU')[BG[b]||'C'].map(s=>s.replaceAll('{b}',b));return {src:'you',a:A(),b,title:v[0],catch:v[1],product:v[2],bridge:'',mk:v[3]}};''']
a=ix("function readMe")
x='\n'.join(S[a:ix('const $=')])
x=x[:x.index('function voices')]
old=re.search(r" let b=\[\.\.\.L.*?\n.*?\n const by.*?push\(o\)|",x)
p=x.index(' let b=[');x=x[:p]+''' let b=[...L,...P.filter(x=>!L.includes(x)&&BG[x])];const ex=!b.length;if(ex)b=own.length?own:['音楽','写真','旅行'];
 // 選んだ順に ただし見せ方の違うものが先に並ぶように散らす
 const by={};b.forEach(x=>(by[BG[x]||'C']??=[]).push(x));const o=[];while(Object.values(by).some(v=>v.length))for(const v of Object.values(by))if(v.length)o.push(v.shift());
 return {type,read:(r.length?r.join('　')+'　':'')+'どれも 同業者は持っていない あなただけの材料です',traits:tr,b:o.slice(0,10).map(w=>({w,why:''}))}}
'''
S[a:ix('const $=')]=x.split('\n')
s='\n'.join(S)
def q(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
q("K='sbx-6'","K='sbx-7'")
q("n:0,out:0,q:{},t:{},op:{},me:null,sig:'',b:'',list:[],cur:null","n:0,out:0,q:{},t:{},op:{},me:null,sig:'',b:'',pairs:[],pi:0")
q("uid:'',lab:[],spin:0","uid:'',spin:0")
q("if(v&&v.lab)S=Object.assign(S,v);else for(const k of []){const o=JSON.parse(localStorage.getItem(k)),L=o&&(o.lab||o.saved);if(L&&L.length){S.lab=L;break}}","if(v&&v.pairs)S=Object.assign(S,v)")
a=s.index('// AIへの指示');b=s.index('const limit=');s=s[:a]+'''const cut=(x,n)=>String(x??'').slice(0,n),arr=x=>Array.isArray(x)?x:[];
const SRC={you:'あなたのα',ai:'AIのα'},txt=x=>`${x.a} × ${x.b} × AI（${SRC[x.src]}）\\n【${x.title}】${x.catch}\\n\\nお客様に渡すもの\\n${x.product}${x.bridge?`\\n\\nなぜ面白いのか\\n${x.bridge}`:''}\\n\\nお客様が増える理由\\n${x.mk}`;
const cp=(t,m,n='note')=>{const o=$(n);(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>o.textContent=m,()=>o.textContent='コピーできませんでした　文章を長押しして 選んでください')};
'''+s[b:]
i=s.index('let sample=null,busy=false');j=s.index('\n',i);s=s[:i]+"let busy=false,tm=0;"+s[j:]
a=s.index('function outv()');b=s.index('// 言葉の途中で');s=s[:a]+'''function outv(){const m=S.me,P=S.pairs[S.pi];return `${m?`<div class="who"><div><p class="eb" style="color:#F0D48A">答えから見えた あなたのα</p><p class="mi wt">${esc(m.type)}</p><p>${esc(m.read)}</p></div><img src="img/man.png" alt=""></div>`:''}<div id="idea">${busy?wait(busy):P?`<div class="duo" id="ic" tabindex="-1">${P.map((x,i)=>card(x,i)).join('')}</div>`:''}</div>${!busy&&S.pairs.length>1?`<div class="act"><button type="button" class="tl" data-d="flip">${S.pi?'1回目の案を 見る':'2回目の案を 見る'}</button></div>`:''}${m&&!busy&&left()?`<div class="bz"><p class="mi m24">もう1回 試せます　掛けたいαを 選んでください</p><div class="chs">${m.b.map((b,i)=>i>7||S.pairs.flat().some(x=>x.b==b.w)?'':`<button type="button" class="ch" data-b="${i}">${esc(b.w)}</button>`).join('')}</div><p class="sub" style="margin-top:10px">AIのαも 新しいものに変わります</p></div>`:''}${!busy&&P?`<div class="nxt"><p class="mi m24">この案を 仲間の前に 出してみませんか</p><p>${left()?'':'お試しは ここまでです　'}出た案は そのまま申し込みに付きます　PLAYで 使える形に近づけましょう</p><div class="act"><a class="bt gd" href="#join">この案を PLAYに持ち込む</a></div></div>${left()?'<button type="button" class="tl" data-d="edit">答えを直す</button>':''}`:''}`}
function card(x,i){return `<article class="card du ${x.src}"><div class="dt"><p class="dl">${SRC[x.src]}<small>${x.src=='you'?'答えから 選びました':'AIが 持ちこみました'}</small></p><p class="fx"><span>${esc(x.a)}</span><i>×</i><span>${esc(x.b)}</span><i>×</i><span>AI</span></p><h3 class="mi">${esc(x.title)}</h3><p class="mi ct">${esc(x.catch)}</p></div><dl>${x.turn?`<div><dt>売り方の角度</dt><dd>${esc(x.turn)}</dd></div>`:''}<div><dt>お客様に渡すもの</dt><dd>${esc(x.product)}</dd></div>${x.bridge?`<div><dt>なぜ面白いのか</dt><dd>${esc(x.bridge)}</dd></div>`:''}<div><dt>お客様が増える理由</dt><dd>${esc(x.mk)}</dd></div></dl><button type="button" class="tl" data-cp="${i}">この案をコピー</button></article>`}
'''+s[b:]
a=s.index('async function spin(b)');b=s.index('// 申し込み　答えと案は');s=s[:a]+'''// 1回で2案　あなたのα と AIのα
const FL=['title','catch','turn','product','bridge','mk'],fit=(v,src,b)=>({src,a:A(),b:cut(v.alpha||b,24),...Object.fromEntries(FL.map(k=>[k,cut(v[k],300)]))});
async function spin(b){if(busy||!left())return;busy='あなたの答えを つなげています';S.out=1;draw();to($('app'));const t=prof(),n=S.spin,ip=AI_URL?await myip():'';let P=null,stop='';
 if(!S.me||S.sig!=t){let m=null;if(AI_URL)try{const r=await limit(relay('read',{ip}),50);m={type:cut(r.type,40),read:cut(r.read,300),traits:[],b:arr(r.b).slice(0,10).map(x=>({w:cut(x?.w,20),why:cut(x?.why,120)})).filter(x=>x.w)};if(!m.b.length)m=null}catch(e){if(e?.code=='limit')stop=1}S.me=m||readMe();S.sig=t}
 const had=S.pairs.flat().map(x=>x.b);S.b=b||(S.me.b.find(x=>!had.includes(x.w))||S.me.b[0]).w;busy=`${A()}に 掛け合わせています`;draw();
 if(AI_URL&&!stop)try{const r=await limit(relay('pair',{ip,b:S.b,why:(S.me.b.find(x=>x.w==S.b)||{}).why||'',n,prev:S.pairs.flat().map(x=>x.b+'「'+x.title+'」')}),70);if(r?.you?.title&&r?.ai?.title)P=[fit(r.you,'you',S.b),fit(r.ai,'ai','')]}catch(e){if(e?.code=='limit')stop=1}else if(!AI_URL)await new Promise(r=>setTimeout(r,calm?100:1300));
 if(stop){S.spin=MAX;busy=false;if(!S.pairs.length)S.out=0;draw();$('note').textContent='お試しは お一人2回までです　続きは SANDBOX PLAYで 一緒に考えましょう';return}
 if(!P){P=[mkYou(S.b),mkAi(n)];if(AI_URL)relay('log',{b:S.b,n,pair:P}).catch(()=>{})}
 S.pairs.push(P);S.pi=S.pairs.length-1;S.spin++;busy=false;draw();to($('idea'));$('ic')?.focus({preventScroll:true})}
// 回数はIPアドレスごとにも数える　中継側では 元に戻せない形に変えて保存する
const myip=()=>limit(fetch('https://api.ipify.org?format=json').then(r=>r.json()).then(j=>String(j.ip||'')),4).catch(()=>'');
'''+s[b:]
q("mine=()=>S.lab.filter(x=>S.list.some(y=>y.title==x.title&&y.b==x.b)).reverse()","mine=()=>S.pairs.flat()")
q("AI_URL&&S.list.length&&","AI_URL&&S.pairs.length&&")
q("`【案】${x.a}×${x.b}×AI","`【${SRC[x.src]}の案】${x.a}×${x.b}×AI")
q("else if(d.cr)crit(+d.cr)","else if(d.cp)cp(txt(S.pairs[S.pi][d.cp]),'コピーしました')")
a=s.index(" else if(d.d=='next')spin()");b=s.index("document.addEventListener('input'",a);s=s[:a]+" else if(d.d=='flip'){S.pi=+!S.pi;draw();to($('idea'))}});\n"+s[b:]
i=s.index("if(S.cur){const c=");j=s.index("if(S.out&&!S.cur)S.out=0;",i);s=s[:i]+"if(S.out&&!S.pairs.length)S.out=0;S.pi=Math.min(S.pi,Math.max(0,S.pairs.length-1));"+s[j+len("if(S.out&&!S.cur)S.out=0;"):]
q("const $=i=>document.getElementById(i)","const $=i=>document.getElementById(i)")
q("name=0","name=0",0)
i=s.index('<style>.hd .bt{white-space:nowrap}');s=s[:i]+'<style>.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;margin-top:26px;align-items:stretch}.du{overflow:hidden;display:flex;flex-direction:column;padding-bottom:12px;animation:qi .6s ease-out}.du.ai{animation-delay:.12s;animation-fill-mode:backwards}.dt{padding:22px clamp(18px,2.6vw,30px) 20px;background:linear-gradient(135deg,#FFF6DA,#F3DFA4)}.du.ai .dt{background:linear-gradient(135deg,#0A9DA0,#05525A);color:#fff}.dl{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 12px;font-weight:700;font-size:19px;margin-bottom:10px}.dl small{font-weight:500;font-size:14px}.dt .fx{color:#6B4E10;font-size:15px}.dt .fx i{color:#8F6B17}.du.ai .fx,.du.ai .fx i{color:#F6E2A4}.dt h3{font-size:clamp(27px,3.2vw,38px);line-height:1.4;margin:4px 0}.dt .ct{font-size:18px;line-height:1.6}.du dl{display:block;margin:0;padding:6px clamp(18px,2.6vw,30px) 10px}.du dl>div{margin-top:14px}.du dl>div+div{border-top:1px solid var(--line)}.du dt{border:0}.du dl>div:last-child dd{font-weight:700;color:#07666C}.du>.tl{margin:auto 0 0 clamp(8px,1.8vw,20px);align-self:flex-start}@media(max-width:820px){.duo{grid-template-columns:minmax(0,1fr)}}#try .who img{width:clamp(64px,8vw,92px);margin-bottom:-70px}.exn{margin-top:22px}</style>'+s[i:]
q("document.querySelectorAll('.byai').forEach(e=>e.textContent='AIが ')","")
q("sp:/Mobi","pass:new URLSearchParams(location.search).get('pass')||'',sp:/Mobi")
J=[x for x in re.search(r"'(#つくる.*?)'",s).group(1).split(' ') if x[0]!='#'];print('業種の抜け',[x for x in J if x not in A or (x not in Y and x!='これから起業')],len(J));assert all(all(f.strip() and '{' not in f.replace('{b}','') for f in x) for d in (A,Y) for v in d.values() for x in v)
open(P,'w').write(s);print(len(s),len(open(R+'ideas.js').read()))
# ---- AI中継をつなぐ
s=open(P).read()
def z(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
z("const AI_URL='';","const AI_URL='%s';"%open('/home/claude/w/ai_url.txt').read().strip())
z("b:cut(v.alpha||b,24)","b:cut(src=='you'?b:v.alpha,24)")
z("busy=`${A()}に 掛け合わせています`","busy=`${A()}に 掛け合わせています${AI_URL?'　30秒ほど お待ちください':''}`")
z("busy='あなたの答えを つなげています'","busy='あなたの答えを つなげています'+(AI_URL?'　AIが 10個の案から選ぶので 全部で40秒ほどかかります':'')")
open(P,'w').write(s)
# 会場用リンクで開いたときは 回数を別に数える（自宅で試した人も 会場で試せる）
s=open(P).read()
z("K='sbx-7',","K=/[?&]pass=./.test(location.search)?'sbx-7v':'sbx-7',")
open(P,'w').write(s)
# 終了時刻は21時（12/29 竹田さん決定）
s=open(P).read()
z('<p class="mi">19時から\u3000会場と<wbr>オンライン</p>','<p class="mi">19時〜21時\u3000会場と<wbr>オンライン</p>')
z('第1回\u30001月26日（火）19時から<small>','第1回\u30001月26日（火）19時〜21時<small>')
z('SANDBOX PLAY 第1回は 1月26日（火）19時からです','SANDBOX PLAY 第1回は 1月26日（火）19時〜21時です')
open(P,'w').write(s)
