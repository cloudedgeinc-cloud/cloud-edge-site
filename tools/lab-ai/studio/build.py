import re,json,shutil,os
s=open('adm/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search"[^>]*>\n?','',s)
s=re.sub(r'<title>.*?</title>','''<title>掛け合わせ台</title><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">
<link rel="icon" type="image/png" sizes="32x32" href="icon-g32.png"><link rel="apple-touch-icon" sizes="180x180" href="icon-g180.png"><link rel="manifest" href="app.webmanifest?v=h"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="掛け合わせ台"><meta name="theme-color" content="#FFFFFF">''',s,1)
# 考え方の文は 公開の場所に置かず 中継の側に持たせる
s,n=re.subn(r'const THINK=".*?",JOBS=',"const JOBS=",s,1,re.S);assert n==1
s=s.replace('${THINK}\\n\\n','');assert 'THINK' not in s
# 待っている間の立方体
lab=open('/home/claude/cloud-edge-site/lab/index.html').read()
css=re.search(r'<style>(.*?)</style>',open('/home/claude/out/studio/new.txt').read(),re.S).group(1)
r('<div id="ts" role="status" hidden></div>','<style>'+css+'</style>\n<div id="ts" role="status" hidden></div>')
r('let tt;const toast=',"""const CUBE=(()=>{const D=document.querySelector('.mark g[clip-path] path').getAttribute('d'),A=['#B92A28','#DDB348','.57735 -.28868 0 .5 100 0'],B=['#86171B','#A87C22','.57735 .28868 0 .5 0 0'],C=['#E0564B','#FAE49B','.28868 -.28868 .5 .5 100 100'];return `<div class="cb"><div class="cr">${[A,A,B,B,C,C].map((f,i)=>`<svg class="f${i+1}" viewBox="0 0 100 100"><path fill="${f[0]}" d="M0 0h100v100H0z"/><path transform="matrix(${f[2]})" fill="${f[1]}" d="${D}"/></svg>`).join('')}</div></div>`})();
let tt;const toast=""")
r('<div class="wt"><i></i>','<div class="wt"><div class="sg" aria-hidden="true">${CUBE}</div>')
# AIの呼び出し
a=s.index("const why=e=>({");b=s.index("// ガチャ",a)
s=s[:a]+'''const why=e=>({day:'今日の50回を使いました　明日また使えます',auth:'もう一度 合言葉を入れてください',net:'電波の届く所で もう一度 押してください'}[e?.code]||'AIが混み合っています　少しおいて もう一度 押してください');
const ai=(kind,text,o={})=>window.ST.call('st_ai',{kind,text,first:o.first?1:0},o.signal);
'''+s[b:]
r('const L=await ai(`■ お題','const L=(await ai(\'pick\',`■ お題')
a=s.index("\\n\\n次の形のJSON配列だけを返してください。") if "\\n\\n次の形のJSON配列だけを返してください。" in s else s.index("\\n次の形のJSON配列だけを返してください。")
b=s.index("`);for(const x of Array.isArray(L)",a);s=s[:a]+"`)).l;"+s[b+len("`);"):]
# 掛け合わせる　3案を同時に頼む
a=s.index("try{ctl=new AbortController();\nconst ask=free?");b=s.index("S.res=L.map(x=>item(",a)
s=s[:a]+'''try{ctl=new AbortController();
const sh=[...FAR].sort(()=>Math.random()-.5),K=Math.ceil(NF/3),FM=['お客様に渡す物','お客様が参加する場や催し','お客様が試して遊べるもの'];
const jobs=free?[0,1,2].map(i=>`αはまだ決まっていません。下の一覧から、同業者が思いつかず、それでいて本業のお客様の気持ちと深くつながるものを1つだけ選んで、1案にしてください。表記は変えない。\\n一覧：${sh.slice(i*K,i*K+K).join('、')}\\n企画の形：${FM[i]}`):al.length>1?al.map(x=>`α：「${x}」。このαで1案。`):FM.map((f,i)=>`α：「${al[0]}」。このαで1案。\\n企画の形：${f}\\nこのαの仕掛けのうち${['いちばん知られているもの','やっている人しか知らないもの','時間がたつほど効いてくるもの'][i]}を使う。`);
const R=await Promise.allSettled(jobs.map((j,i)=>ai('idea',`■ お題\\n本業：${S.a}\\n${S.c?`売りたい商品やサービス：${S.c}\\n`:''}${j}\\n${tw&&tw!='ai'?`注文：${tw}\\n`:''}${S.all.length?`すでに出した案。似たものは出さない：${S.all.slice(-14).join(' / ')}\\n`:''}\\nkohoで試験を全部通ったもの、または落ちた所を直したもののうち、いちばん「うわ、面白い」と言われる1つだけを書く。`,{signal:ctl.signal,first:!i}))),L=R.filter(x=>x.value?.title).map(x=>x.value);if(!L.length)throw R[0].reason||{code:'shape'};if(L.length<jobs.length)toast(`${jobs.length}案のうち ${L.length}案が できました`);
'''+s[b:]
r("10案を出して しぼりこんでいます","角度の違う案を出して しぼりこんでいます")
# 磨く
r("const v=await ai(`■ いまの仕事","const v=await ai('polish',`■ いまの仕事")
a=s.index("\\n\\n次の形のJSONだけを返してください。\\n{\"koho\":[\"直し方");b=s.index("`,{signal:ctl.signal,modelTier:'complex'});if(!v?.reply)",a)
s=s[:a]+"`,{signal:ctl.signal,first:1});if(!v?.reply)"+s[b+len("`,{signal:ctl.signal,modelTier:'complex'});if(!v?.reply)"):]
assert 'sample.json' not in s and 'modelTier' not in s
r("本業とαを決めて「掛け合わせる」","本業とαを決めて「掛け合わせる」")
# 合言葉の画面
GATE=open('gate.html').read();r('</head><body>','</head><body>\n'+GATE)
r('</main></div>','<p style="margin-top:56px;text-align:center"><button type="button" class="tx" id="byebye">この機械の登録を外す</button></p></main></div>')
O='/home/claude/cloud-edge-site/lab/studio/';os.makedirs(O+'img',exist_ok=True);open(O+'index.html','w').write(s)
for n in('think','woman','pair'):shutil.copy(f'adm/img/{n}.png',O+'img/')
m=json.load(open(O+'app.webmanifest'));m.update(id='/lab/studio/',start_url='/lab/studio/',display='standalone');open(O+'app.webmanifest','w').write(json.dumps(m,ensure_ascii=False));print(len(s))
