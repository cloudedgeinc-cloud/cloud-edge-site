# 掛け合わせ台　相手の答えを入れ αをタブから一緒に選ぶ形にする（build.py のあとに実行）
import re
F='/home/claude/cloud-edge-site/lab/studio/index.html';s=open(F).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
lab=open('/home/claude/cloud-edge-site/lab/index.html').read()
Q=re.findall(r"\['(pain|love|lost|past|trait)','[^']*','many','([^']*)','([^']*)','([^']*)'\]",lab);assert len(Q)==5
REL='''音楽=ライブ通い,ロック,ジャズ|ギター,DJ,レコード,ラジオパーソナリティ
ライブ=ライブ通い|フェス,ロック,アイドル
映画=映画|短編映画,ドキュメンタリー,映画監督,脚本家
ドラマ=韓国ドラマ,時代劇,刑事ドラマ|脚本家,俳優
漫画=少年漫画,少女漫画|漫画家,イラスト
アニメ=アニメ|声優,フィギュア,コスプレ
ゲーム=ロールプレイングゲーム,対戦ゲーム|レトロゲーム,脱出ゲーム,謎解き
読書=推理小説,歴史小説,SF小説|読書会,古本,書店員,編集者
アート=現代アート|美術館めぐり,画商,学芸員,グラフィティ
写真=写真|フィルムカメラ,カメラマン,工場夜景
お笑い=お笑い,漫才|落語,お笑い芸人,深夜ラジオ
落語=落語|落語家,怪談
野球=野球観戦,草野球|スポーツ実況,スポーツのコーチ,トレーディングカード
サッカー=サッカー観戦,フットサル|スポーツのコーチ,スポーツ実況
ゴルフ=ゴルフ|スポーツのコーチ,ダーツ
テニス=テニス|卓球,バドミントン
格闘技=格闘技観戦,ボクシング|プロレス観戦,空手,大相撲
筋トレ=筋トレ|スポーツのコーチ,ボルダリング
ランニング=ランニング,マラソン|駅伝観戦,トライアスロン
登山=登山,ハイキング|ボルダリング,ソロキャンプ
サーフィン=サーフィン|スノーボード,スケートボード
ヨガ=ヨガ|ピラティス,瞑想
ダンス=ヒップホップダンス,社交ダンス|ダンサー,盆踊り
旅行=国内旅行,海外旅行|ひとり旅,旅行の添乗員,離島めぐり
キャンプ=キャンプ,ソロキャンプ|焚き火,車中泊,BBQ
サウナ=サウナ|銭湯めぐり,瞑想
温泉=温泉めぐり|銭湯めぐり,路線バスの旅
釣り=釣り|漁師,寿司職人
ドライブ=ドライブ|ツーリング,車中泊,レーサー
鉄道=鉄道の旅|鉄道模型,電車の運転士
美術館めぐり=美術館めぐり|博物館めぐり,学芸員,画商
ファッション=古着,帽子|スタイリスト,仕立て屋,ビンテージデニム
古着=古着,ビンテージデニム|目利きの古物商,仕立て屋,アンティーク
スニーカー=スニーカー|靴職人,古着
時計=腕時計|時計職人,アンティーク
車=ドライブ|F1観戦,レーサー,ミニカー
バイク=ツーリング|レーサー,車中泊
インテリア=インテリア|北欧家具,模様替え,照明,建築めぐり
レコード=レコード|DJ,ジャズ,目利きの古物商
カード集め=トレーディングカード|フィギュア,競売人,目利きの古物商
料理=料理|フレンチシェフ,スパイスカレー,発酵食
食べ歩き=ラーメン食べ歩き,カフェめぐり|郷土料理,激辛グルメ,商店街めぐり
お酒=日本酒,ウイスキー,クラフトビール|バーテンダー,杜氏,バーめぐり
ワイン=ワイン|利き酒,フレンチシェフ
コーヒー=コーヒー|バリスタ,カフェめぐり
お菓子=お菓子作り,スイーツめぐり|パティシエ,駄菓子
歴史=日本史,世界史|戦国武将,幕末,考古学者
お城=お城めぐり|戦国武将,宮大工
神社仏閣=神社めぐり,御朱印集め|宮大工,神輿担ぎ
宇宙=宇宙|天体観測,天文学者,SF小説
占い=占い|タロット,手相,占い師
語学=語学|通訳者,外交官,海外旅行
哲学=哲学|瞑想,作家
心理学=心理学|人狼ゲーム,探偵
動物=犬,猫|動物園めぐり,獣医,乗馬
植物=観葉植物,多肉植物|盆栽,庭師,苔
家庭菜園=家庭菜園|農家,ガーデニング
DIY=DIY|木工,大工
手芸=編み物,刺繍|裁縫,アクセサリー作り
陶芸=陶芸|ガラス細工,食器集め
推し活=推し活|アイドル,ライブ通い
お祭り=お祭り|神輿担ぎ,花火師,盆踊り
カラオケ=カラオケ|昭和歌謡,作詞家
ボードゲーム=ボードゲーム|人狼ゲーム,将棋,謎解き
何かを作る=|木工,プラモデル,宮大工,DIY
物を集める=|アンティーク,切手集め,競売人,目利きの古物商
調べものをする=|探偵,新聞記者,考古学者,都市伝説
人と話す=|ラジオパーソナリティ,バーテンダー,落語家
人に教える=|小学校の先生,スポーツのコーチ
体を動かす=|筋トレ,ボルダリング,ダンサー
旅をする=|ひとり旅,バックパッカー,旅行の添乗員
おいしいものを食べる=|寿司,お取り寄せ,寿司職人
部屋を飾る=|インテリア,模様替え,照明,北欧家具
計画を立てる=|手帳,ウェディングプランナー,飲み会の幹事
文章を書く=|日記,短歌,作家,コピーライター
絵を描く=|イラスト,水彩画,漫画家
機械をいじる=|時計職人,ラジコン,ドローン,プログラミング
生き物の世話をする=|熱帯魚,養蜂,獣医,酪農家
一人で考えごとをする=|散歩,哲学,将棋
バスケ=バスケ|スポーツのコーチ,スニーカー
バレー=バレーボール|スポーツのコーチ
卓球=卓球|スポーツのコーチ
水泳=水泳|ダイビング,トライアスロン
陸上=マラソン|駅伝観戦,スポーツのコーチ
武道=柔道,剣道,空手|弓道,力士
吹奏楽=クラシック|指揮者,ジャズ
バンド=ロック,ギター,ドラム|ライブ通い,作詞家
合唱=合唱|指揮者,ミュージカル
演劇=演劇|俳優,脚本家,ミュージカル
美術=油絵,水彩画|画家,美術館めぐり
書道=書道|万年筆,茶道
放送=ラジオパーソナリティ,アナウンサー|スポーツ実況,ポッドキャスト
新聞作り=新聞記者|編集者,カメラマン
受験勉強=|クイズ,小学校の先生
生徒会=|飲み会の幹事,町内会
機械いじり=|時計職人,ラジコン,DIY
アルバイト=|バーテンダー,バリスタ,ホテルマン
営業=|競売人,通訳者,落語家
接客=|客室乗務員,ホテルマン,美容師
留学=海外旅行|通訳者,外交官,バックパッカー
一人旅=ひとり旅|バックパッカー,車中泊
ボランティア=ボランティア|町内会,消防士
家業の手伝い=|農家,杜氏,染物職人
子育て=子育て|保育士,絵本
起業=|副業,投資'''
AL=set(x for x in open('alpha.txt').read().split() if x[0]!='#')
rel={}
for l in REL.split('\n'):
    k,v=l.split('=');a,b=v.split('|');a=[x for x in a.split(',') if x];b=[x for x in b.split(',') if x]
    bad=[x for x in a+b if x not in AL];assert not bad,(k,bad);assert k not in rel,k;rel[k]=1
voc=[x for k,_,o,_ in Q if k in('love','lost','past') for x in o.split(' ') if x[0]!='#'];miss=[x for x in voc if x not in rel];assert not miss,miss
SAME={'ライブ':'ライブ通い','温泉':'温泉めぐり','鉄道':'鉄道の旅','時計':'腕時計','カード集め':'トレーディングカード','お城':'お城めぐり','神社仏閣':'神社めぐり','バレー':'バレーボール','一人旅':'ひとり旅'}
L=[]
for l in REL.split('\n'):
    k,v=l.split('=');a,b=[[x for x in y.split(',') if x] for y in v.split('|')]
    e=[x for x in a if x==k or SAME.get(k)==x];L.append(k+'='+','.join(e)+'|'+','.join([x for x in a if x not in e]+b))
REL='\n'.join(L)
JS_Q='const PQ=['+','.join(f"['{k}','{dict(love='好きなこと',lost='夢中なこと',past='昔の経験',trait='人柄',pain='困りごと')[k]}','{t}','{o}','{e}']" for k,t,o,e in sorted(Q,key=lambda x:['love','lost','past','trait','pain'].index(x[0])))+"],REL=Object.fromEntries('"+REL.replace('\n',';')+"'.split(';').map(l=>{const[k,v]=l.split('='),[a,b]=v.split('|').map(x=>x.split(',').filter(Boolean));return[k,[a,b]]}));"
# ---- 画面
a=s.index('<div class="st"><section class="pn">');b=s.index('<svg viewBox="0 0 1440 110"',a)
s=s[:a]+'''<div class="sx"><section><div class="sh"><h2 class="mi"><i>1</i>相手のこと</h2><button type="button" class="ln" id="p1t" aria-expanded="true">たたむ</button></div><p class="mi sm" id="p1s" hidden></p>
<div id="p1"><div class="ut"><button type="button" class="tx" data-do="lab">LABの答えを読みこむ</button><button type="button" class="tx" data-do="fresh">新しい相手にする</button></div><div id="lp" hidden></div>
<div class="ff"><div><label for="nm">呼び名　なくても大丈夫</label><input class="fi s" id="nm" maxlength="30" placeholder="例 工務店の田中さん" autocomplete="off"></div><div><label for="a">本業</label><input class="fi" id="a" maxlength="60" placeholder="例 弁護士" autocomplete="off" enterkeyhint="next"><button type="button" class="ln" data-pan="a" aria-expanded="false">一覧から選ぶ</button></div></div><div id="pan" hidden></div>
<label for="c" style="margin-top:18px">売りたい商品や サービス</label><input class="fi s" id="c" maxlength="200" placeholder="例 初心者向けの積み立て講座" autocomplete="off">
<div class="qt" id="qt" role="tablist" aria-label="相手への質問"></div><div id="qb"></div></div></section>
<section><div class="sh"><h2 class="mi"><i>2</i>αを 一緒に決める</h2></div><div class="at" id="at" role="tablist" aria-label="αの選び方"></div><div id="ab"></div>
<div id="gp" hidden><div class="reel" id="rl" role="status" aria-label="ガチャの結果"></div><button type="button" class="go gz" id="gz">ガチャを回す</button><p id="wy">相手の答えと本業から 合いそうなαを AIが選びます</p></div>
<label for="b" style="margin-top:20px">自分で打ちこむ</label><input class="fi s" id="b" maxlength="60" placeholder="例 盆栽" autocomplete="off" enterkeyhint="done"></section></div>
<div class="eq"><div class="ey"><p class="mi" id="eq"></p><div id="as"></div><div id="mxs" role="group" aria-label="αの掛け方" hidden><button type="button" data-mx="0">別々に 1案ずつ</button><button type="button" data-mx="1">全部を混ぜて 3案</button></div></div><button type="button" class="go" id="go">掛け合わせる</button><p id="msg" role="status"></p></div></div>
'''+s[b:]
CSS='''<style id="v2">
body .hero{background:#fff}html body{background:#fff}.hero{padding-bottom:clamp(50px,7vw,90px)}
.sx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.12fr);gap:clamp(28px,4vw,56px);align-items:start}.sx>section{border-top:3px solid #D3AE57;padding-top:18px}.sx label{display:block;font-weight:700;color:var(--gold);font-size:15px}
.sh{display:flex;align-items:center;justify-content:space-between;gap:12px}.sh h2{font-size:clamp(23px,2.6vw,30px)}.sh h2 i{font:600 1.25em/1 "Cormorant Garamond",serif;color:var(--rd);margin-right:12px}.sm{font-size:18px;margin-top:8px}.ut{display:flex;flex-wrap:wrap;gap:0 22px}.ut .tx{padding-inline:0}.ff{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:22px;margin-top:8px}.ff .fi.s{min-height:54px}
#pan,body #pan{box-shadow:none;border:1px solid #E9D6A4;border-radius:12px;margin-top:10px}
.qt,.at,.ct2{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:24px;border-bottom:1px solid var(--line)}.qt button,.at button{position:relative;padding:8px 0 12px;font-weight:700;font-size:16px;color:var(--sub)}.qt [aria-selected=true],.at [aria-selected=true]{color:var(--ink);box-shadow:inset 0 -3px 0 var(--rd)}.at button{font-size:17px}
.bg{display:inline-grid;place-items:center;min-width:22px;height:22px;padding:0 6px;margin-left:6px;border-radius:99px;background:var(--rd);color:#fff;font:700 13px/1 "Noto Sans JP",sans-serif}
.bg.kn{background:#F6E6B8;color:#5B4308;font-size:12px}.qh{margin:16px 0 4px;font-size:18px}.gn{margin:14px 0 7px;font-size:14px;font-weight:700;color:var(--gold)}.cs{display:flex;flex-wrap:wrap;gap:8px}#qb .fi{margin-top:12px}
.ct2{gap:8px;border:0;margin-top:16px}.ct2 button{padding:5px 14px;border-radius:99px;box-shadow:inset 0 0 0 1px #DFCB99;font-size:15px;font-weight:700;color:var(--moss)}.ct2 [aria-selected=true]{background:#2B2118;color:#fff;box-shadow:none}#ab>.cs{margin-top:16px}
.ch.hm{border:2px solid var(--rd);padding-left:12px;font-weight:700}.ch em{font-style:normal;font-size:12px;font-weight:700;line-height:1;margin-right:7px;padding:3px 6px;border-radius:5px;background:var(--rd);color:#fff}.ch.nr{border-style:dashed;border-color:#C99A35}.ch.nr em{background:#F6E6B8;color:#5B4308}body .ch[aria-pressed=true]{border:2px solid #A67E28}.ch[aria-pressed=true]:after{content:"✓";margin-left:7px;font-weight:700}
.mn{display:grid;grid-template-columns:118px minmax(0,1fr);gap:6px 16px;padding:14px 0;border-bottom:1px solid var(--line)}.mn dt small{display:block;color:var(--sub);font-size:13px}.mn dt{font-weight:700;line-height:1.5}.mn dd{margin:0}.lg{display:flex;flex-wrap:wrap;gap:4px 18px;margin-top:14px;font-size:14px;color:var(--sub)}.lg b{color:var(--rd)}.lg b+b,.lg .n{color:#7A5A12}.rf{margin-top:14px;font-size:15px;color:var(--sub)}.rf b{color:var(--ink)}
.li button{display:block;width:100%;text-align:left;padding:12px 2px;border-bottom:1px solid var(--line);font-weight:700;line-height:1.55}.li small{display:block;font-weight:500;color:var(--sub);font-size:14px}#lp{border-left:3px solid var(--rd);padding-left:16px;margin:8px 0 18px;max-height:340px;overflow:auto}#gp{margin-top:18px}
body .eq{position:sticky;bottom:0;z-index:6;margin-top:30px;padding:14px 0 max(14px,env(safe-area-inset-bottom));background:#fff;border-top:2px solid #D3AE57;gap:10px 26px}.ey{flex:1 1 300px}#eq{font-size:clamp(18px,2vw,25px)}#as{margin-top:8px}body #as button small{font-size:12px;font-weight:700;margin-right:6px;opacity:.85}body #as button.me1{background:var(--rd);color:#fff}body #as button.me1:after{color:#fff}
#mxs{display:flex;flex-wrap:wrap;gap:4px 18px;margin-top:2px}#mxs[hidden]{display:none}#mxs button{font-size:15px;font-weight:700;color:var(--sub);display:flex;align-items:center;gap:7px}#mxs button:before{content:"";width:16px;height:16px;border-radius:50%;border:2px solid #C99A35}#mxs [aria-pressed=true]{color:var(--ink)}#mxs [aria-pressed=true]:before{background:var(--rd);box-shadow:inset 0 0 0 3px #fff}#msg:empty{display:none}
@media(max-width:900px){.sx{grid-template-columns:minmax(0,1fr)}}@media(max-width:560px){.ff{grid-template-columns:minmax(0,1fr);gap:16px}.mn{grid-template-columns:minmax(0,1fr)}.mn dt small{display:inline;margin-right:8px}.qt,.at{gap:4px 18px}.qt button{font-size:15px}.hero h1{margin:16px 0 20px}body .eq{padding-top:10px}#eq{display:none}#as{margin:0;flex-wrap:nowrap!important;overflow-x:auto;scrollbar-width:none}#as button{flex:none}.eq .go{min-height:54px}.ey{flex-basis:100%}}
</style>
'''
r('<div id="top"><header class="hero">',CSS+'<div id="top"><header class="hero">')
# ---- 動き
r('let S={a:','let PP=null;'+JS_Q+'''
// 相手の答え　p 選んだもの　po 自分の言葉　hers 本人が選んだα　near それに近いα
const CAT=[];for(const x of ALPHA.split(' '))x[0]=='#'?CAT.push([x.slice(1),[]]):CAT.at(-1)[1].push(x);
const JC=CAT.filter(c=>/職業$/.test(c[0])),HC=CAT.filter(c=>!/職業$/.test(c[0])),P0=()=>({pain:[],love:[],lost:[],past:[],trait:[]}),spl=t=>String(t||'').split(/[、,，\\n／]/).map(x=>x.trim()).filter(Boolean);
const marks=()=>{const h=new Map,n=new Map;for(const k of['love','past','lost']){for(const w of S.p[k])for(const x of REL[w]?.[0]||[])h.has(x)||h.set(x,w);for(const w of k=='lost'?[]:spl(S.po[k]))h.has(w)||h.set(w,w)}for(const k of['love','past','lost'])for(const w of S.p[k])for(const x of REL[w]?.[1]||[])h.has(x)||n.has(x)||n.set(x,w);return{h,n}};
const from=(x,m=marks())=>m.h.has(x)||S.p.love.includes(x)||S.p.past.includes(x)?'本人':m.n.has(x)?'近い':x==S.gl?'ガチャ':'こちら';
const ptext=()=>{const L=PQ.map(([k,n])=>{const v=[...S.p[k],...spl(S.po[k])];return v.length?n+'：'+v.join('・'):''}).filter(Boolean);if(S.po.own)L.push('自分の言葉：'+S.po.own);return L.length?`■ 目の前の相手（この人の仕事に使う企画です）\\n<回答>\\n${L.join('\\n')}\\n</回答>\\nこの人だから語れること、続けられることが伝わる企画にする。困っていることに効かせる。答えに無い経験や出来事は作らない。\\n`:''};
const why2=x=>{const m=marks(),f=from(x,m);return f=='本人'?`本人が選んだ「${m.h.get(x)||x}」`:f=='近い'?`本人が選んだ「${m.n.get(x)}」に近いもの`:f=='ガチャ'?'ガチャで出たもの':'竹田さんが相手を見て選んだもの'};
const chip=(x,m)=>{const f=from(x,m),c=f=='本人'?' hm':f=='近い'?' nr':'';return `<button type="button" class="ch${c}" data-al="${esc(x)}" aria-pressed="${S.al.includes(x)}">${c?`<em>${f}</em>`:''}${esc(x)}</button>`};
const groups=(o,f)=>{let h='',n=0;for(const x of o.split(' '))if(x[0]=='#'){h+=(n?'</div>':'')+`<p class="gn">${x.slice(1)}</p><div class="cs">`;n=1}else{if(!n){h+='<div class="cs">';n=1}h+=f(x)}return h+'</div>'};
function persona(){const k=S.pq,q=PQ.find(x=>x[0]==k),n=x=>S.p[x].length+spl(S.po[x]).length;$('qt').innerHTML=PQ.map(([i,t])=>`<button type="button" role="tab" data-pq="${i}" aria-selected="${i==k}">${t}${n(i)?`<span class="bg">${n(i)}</span>`:''}</button>`).join('');
$('qb').innerHTML=`<p class="mi qh">${q[2]}</p>`+groups(q[3],x=>`<button type="button" class="ch" data-pc="${x}" aria-pressed="${S.p[k].includes(x)}">${x}</button>`)+`<input class="fi s" id="po" maxlength="200" placeholder="${q[4]}" aria-label="${q[1]}を自分の言葉で" value="${esc(S.po[k])}" autocomplete="off">`;
const s=[S.nm,S.a,...S.p.love.slice(0,3)].filter(Boolean);$('p1s').textContent=s.join('　')||'まだ入っていません';wr($('qb'))}
function alpha(){const m=marks(),t=S.at2,hn=m.h.size,cnt=c=>c[1].filter(x=>from(x,m)=='本人').length,nr=c=>c[1].some(x=>m.n.has(x));$('at').innerHTML=[['me','本人のα',S.p.love.length+S.p.past.length+S.p.lost.length+spl(S.po.love).length+spl(S.po.past).length+spl(S.po.lost).length],['hb','趣味',HC.reduce((a,c)=>a+cnt(c),0)],['jb','職業',JC.reduce((a,c)=>a+cnt(c),0)],['gc','ガチャ',0]].map(([i,n,c])=>`<button type="button" role="tab" data-at="${i}" aria-selected="${i==t}">${n}${c?`<span class="bg">${c}</span>`:''}</button>`).join('');
$('gp').hidden=t!='gc';const LG='<p class="lg"><span><b>本人</b>　相手がチェックしたところ</span><span><b class="n">近い</b>　そこから広げられるもの</span></p>';let h='';
if(t=='me'){const rows=[];for(const[k,n]of[['love','好きなこと'],['past','昔の経験'],['lost','夢中になること']]){for(const w of S.p[k]){const[a,b]=REL[w]||[[],[]],raw=k!='lost'&&!a.length?[w]:[];rows.push([n,w,[...raw,...a,...b]])}const o=spl(S.po[k]);if(o.length)rows.push([n,'自分の言葉',o])}
h=rows.length?LG+'<dl>'+rows.map(([n,w,L])=>`<div class="mn"><dt><small>${n}</small>${esc(w)}</dt><dd class="cs">${L.map(x=>chip(x,m)).join('')}</dd></div>`).join('')+'</dl>':'<p class="rf">「1 相手のこと」で 好きなことなどを選ぶと ここに並びます　趣味と職業のタブからは いつでも選べます</p>';
const rf=[['人柄',[...S.p.trait,...spl(S.po.trait)]],['困っていること',[...S.p.pain,...spl(S.po.pain)]],['自分の言葉',spl(S.po.own)]].filter(x=>x[1].length);h+=rf.map(([n,L])=>`<p class="rf"><b>${n}</b>　${esc(L.join('・'))}</p>`).join('')}
else if(t=='hb'){const c=HC.find(c=>c[0]==S.hc)||HC.find(cnt)||HC.find(nr)||HC[0];h=`<div class="ct2" role="tablist" aria-label="趣味の種類">${HC.map(x=>`<button type="button" role="tab" data-hc="${x[0]}" aria-selected="${x==c}">${x[0]}${cnt(x)?`<span class="bg">${cnt(x)}</span>`:nr(x)?'<span class="bg kn">近い</span>':''}</button>`).join('')}</div>${m.h.size+m.n.size?LG:''}<div class="cs">${c[1].map(x=>chip(x,m)).join('')}</div>`}
else if(t=='jb')h=(m.h.size+m.n.size?LG:'')+JC.map(c=>`<p class="gn">${c[0]}</p><div class="cs">${c[1].map(x=>chip(x,m)).join('')}</div>`).join('');
$('ab').innerHTML=h;wr($('ab'))}
const split2=(t,k)=>{const V=PQ.find(x=>x[0]==k)[3].split(' ').filter(x=>x[0]!='#').sort((a,b)=>b.length-a.length),o=[];t=String(t||'');while(t){const w=V.find(x=>t==x||t.startsWith(x+'・'));if(w){o.push(w);t=t.slice(w.length+1)}else{const i=t.indexOf('・');t=i<0?'':t.slice(i+1)}}return o};
async function people(){const e=$('lp');if(!e.hidden){e.hidden=true;return}e.hidden=false;e.innerHTML='<p class="rf">読みこんでいます</p>';try{PP=await window.ST.call('st_people',{});e.innerHTML=PP.length?'<p class="rf">新しい順です　お名前は出ません　時刻と仕事で見分けてください</p><div class="li">'+PP.map((x,i)=>`<button type="button" data-pp="${i}">${esc(x.job||'仕事は未記入')}<small>${esc(x.at)}　${esc([x.love,x.past].filter(Boolean).join('・').split('・').slice(0,5).join('・'))}</small></button>`).join('')+'</div>':'<p class="rf">まだ LABで答えた人がいません</p>'}catch(x){e.innerHTML=`<p class="rf">${esc(why(x))}</p>`}}
const snap=()=>JSON.parse(JSON.stringify({a:S.a,c:S.c,nm:S.nm,p:S.p,po:S.po,al:S.al,gl:S.gl||''})),put2=o=>{Object.assign(S,o);for(const i of['a','c','nm'])$(i).value=S[i]||'';$('b').value=S.b='';S.hc='';persona();chips();save()};
const ALL=()=>{persona();chips();save()};
let S={nm:'',p:P0(),po:{},pq:'love',at2:'me',hc:'',mx:0,a:''')
r("'sbx-adm',JSON.stringify({a:S.a,","'sbx-adm',JSON.stringify({nm:S.nm,p:S.p,po:S.po,pq:S.pq,at2:S.at2,hc:S.hc,mx:S.mx,a:S.a,")
# 選んだαの欄
a=s.index("function chips(){");b=s.index("const eq=()=>",a)
s=s[:a]+'''function chips(){const m=marks();$('as').innerHTML=S.al.map((x,i)=>{const f=from(x,m);return `<button type="button"${f=='本人'?' class="me1"':''} data-rm="${i}" aria-label="${esc(x)}を外す"><small>${f}</small>${esc(x)}</button>`}).join('');$('b').placeholder=S.al.length?'もう一つ 足す':'例 盆栽';$('mxs').hidden=S.al.length<2;document.querySelectorAll('[data-mx]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.mx==+!!S.mx));alpha();eq()}
'''+s[b:]
r("S.al.length<5)S.al.push(x);chips()}","!S.al.includes(x)){if(S.al.length<5)S.al.push(x);else toast('αは 5つまでです')}chips()}")
r("if(!S.al.includes(x)&&!S.al.includes(x)){","if(!S.al.includes(x)){")
# 一覧は 本業だけに使う
r("(k=='a'?JOBS:ALPHA)","JOBS");r("${k=='a'?S.a==x:S.al.includes(x)}","${S.a==x}")
r("else if(d.v){if($('pan').dataset.k=='a'){S.a=$('a').value=d.v}else if(S.al.includes(d.v))S.al=S.al.filter(x=>x!=d.v);else add(d.v);chips();fillPan();save()}","""else if(d.v){S.a=$('a').value=d.v;pan('a');ALL()}
else if(d.al){if(S.al.includes(d.al)){S.al=S.al.filter(x=>x!=d.al);chips()}else add(d.al);save();document.querySelector(`[data-al="${CSS.escape(d.al)}"]`)?.focus({preventScroll:true})}
else if(d.pc){const L=S.p[S.pq];S.p[S.pq]=L.includes(d.pc)?L.filter(x=>x!=d.pc):[...L,d.pc];ALL();document.querySelector(`[data-pc="${CSS.escape(d.pc)}"]`)?.focus({preventScroll:true})}
else if(d.pq){S.pq=d.pq;persona();save()}else if(d.at){if(!gz){S.at2=d.at;alpha();save()}}else if(d.hc){S.hc=d.hc;alpha();save()}else if(d.mx){S.mx=+d.mx;chips();save()}
else if(b.id=='p1t'){const h=$('p1').hidden=!$('p1').hidden;$('p1s').hidden=!h;b.textContent=h?'開く':'たたむ';b.setAttribute('aria-expanded',!h)}
else if(d.do=='lab')people();else if(d.do=='fresh'){const o=snap();put2({a:'',c:'',nm:'',p:P0(),po:{},al:[],gl:''});toast('新しい相手にしました',()=>put2(o))}
else if(d.pp){const x=PP[+d.pp],o=snap(),p=P0();for(const k in p)p[k]=split2(x[k],k);$('lp').hidden=true;put2({a:x.job,c:'',nm:'',p,po:x.own?{own:x.own}:{},al:[],gl:'',at2:'me'});toast('LABの答えを読みこみました',()=>put2(o))}""")
r("S.al.splice(+d.rm,1);chips();if(!$('pan').hidden)fillPan();save()","S.al.splice(+d.rm,1);chips();save()")
r("if(!$('pan').hidden)fillPan();$('gz').textContent","$('gz').textContent")
r("for(const i of 'abc')$(i).addEventListener(","$('nm').addEventListener('input',e=>{S.nm=e.target.value;save()});$('qb').addEventListener('input',e=>{if(e.target.id!='po')return;S.po[S.pq]=e.target.value;save()});$('qb').addEventListener('change',e=>{if(e.target.id=='po')setTimeout(ALL,180)});\nfor(const i of 'abc')$(i).addEventListener(")
r("for(const i of 'abc')$(i).value=S[i]||'';chips();","S.p=Object.assign(P0(),S.p);S.po??={};for(const i of['a','b','c','nm'])$(i).value=S[i]||'';persona();chips();")
# ガチャ　相手の答えも見る
r("async function pick(job){S.pl??={};const P=S.pl[job]??=[];","const pk=j=>j+'|'+JSON.stringify([S.p,S.po]);\nasync function pick(job){S.pl??={};const P=S.pl[pk(job)]??=[];")
r("S.pl??={};const P=S.pl[job]??=[];let ready","S.pl??={};if(Object.keys(S.pl).length>8)S.pl={};const P=S.pl[pk(job)]??=[];let ready")
r("`■ お題\\n本業：${job}\\n下の一覧","`■ お題\\n本業：${job}\\n${ptext()}${ptext()?'この人の答えの組み合わせから、つながりを説明できるものを優先する。本人がすでに選んだものは避け、本人が思いつかないものにする。\\n':''}下の一覧")
# 掛け合わせる
r("α：「${x}」。このαで1案。`)","α：「${x}」（${why2(x)}）。このαで1案。`)")
r("α：「${al[0]}」。このαで1案。","α：「${al[0]}」（${why2(al[0])}）。このαで1案。")
r(":al.length>1?al.map(",":mix?FM.map(f=>`α：${al.map(x=>`「${x}」（${why2(x)}）`).join('と')}。全部のαの仕掛けを1つの企画に溶かして1案。どれか1つを抜くと成り立たない形にし、並べただけにしない。\\n企画の形：${f}`):al.length>1?al.map(")
r("al=free?[]:S.al;","al=free?[]:S.al,mix=!free&&al.length>1&&!!S.mx,who=ptext()?{nm:S.nm,t:ptext()}:null;")
r("`■ お題\\n本業：${S.a}\\n${S.c?","`■ お題\\n本業：${S.a}\\n${ptext()}${S.c?")
r("alpha:String(x.alpha||al[0]||'').slice(0,40)","who,alpha:String(mix?al.join('＋'):x.alpha||al[0]||'').slice(0,60)")
r("{id:uid(),a:x.a,alpha:x.alpha,","{id:uid(),a:x.a,alpha:x.alpha,who:x.who||null,")
r('<p class="fx">${esc(it.a)} × ${esc(it.alpha)} × AI</p>','<p class="fx">${it.who?.nm?esc(it.who.nm)+\'　\':\'\'}${esc(it.a)} × ${esc(it.alpha)} × AI</p>')
r("\\nα：${x.alpha}\\nいまの案：","\\nα：${x.alpha}\\n${x.who?.t||''}いまの案：")
r("αは 打ちこんでも ガチャで決めても大丈夫です　1つなら3案　並べると それぞれ1案出ます","相手と話しながら αを選んでください　1つなら3案　並べると それぞれ1案か 混ぜて3案を選べます")
# 本業は 一覧にない仕事も書ける
a=s.index('<div class="ff">');b=s.index('<div id="pan" hidden></div>',a)
s=s[:a]+'''<label for="a" style="margin-top:10px">本業　<span class="fr">どんな仕事でも そのまま書けます</span></label><div class="jw"><input class="fi" id="a" maxlength="60" placeholder="ここに書く　例 弁護士" autocomplete="off" enterkeyhint="done"></div><button type="button" class="ln" data-pan="a" aria-expanded="false">一覧から選ぶ</button>'''+s[b:]
r('<label for="c" style="margin-top:18px">','<label for="nm" style="margin-top:18px">呼び名　なくても大丈夫</label><input class="fi s" id="nm" maxlength="30" placeholder="例 工務店の田中さん" autocomplete="off"><label for="c" style="margin-top:18px">')
r('.ut{display:flex','.fr{color:var(--rd);font-size:15px}.jw{margin:8px 0 4px;background:#F1F2F4;border-radius:10px 10px 0 0;padding:4px 14px 0}.jw #a::placeholder{color:#6B6250}#pan .ow{flex-wrap:nowrap;align-items:flex-end;gap:12px}#pan .ow .fi{flex:1;min-width:0;font-weight:700}#pan .ow .ch{flex:none;background:var(--rd);border-color:var(--rd);color:#fff;font-weight:700}.ut{display:flex')
r("let h='',o=0;for(const x of JOBS","let h=`<p>一覧にない仕事は ここに書く</p><div class=\"ow\"><input class=\"fi s\" id=\"aw\" maxlength=\"60\" aria-label=\"一覧にない仕事\" placeholder=\"例 犬の訓練士\" autocomplete=\"off\" enterkeyhint=\"done\" value=\"${JOBS.split(' ').includes(S.a)?'':esc(S.a)}\"><button type=\"button\" class=\"ch\" data-do=\"aw\">決める</button></div>`,o=0;for(const x of JOBS")
r("$('nm').addEventListener('input',","const awOk=()=>{const v=$('aw').value.trim();if(!v){$('aw').focus();return}S.a=$('a').value=v;pan('a');ALL()};$('pan').addEventListener('keydown',e=>{if(e.target.id=='aw'&&e.key=='Enter'&&!e.isComposing){e.preventDefault();awOk()}});\n$('nm').addEventListener('input',")
r("else if(d.do=='lab')people();","else if(d.do=='aw')awOk();else if(d.do=='lab')people();")
# 名前は IDEA BOX（2027-01-02 竹田さんが決定 前の名前は 掛け合わせ台）
s=s.replace('掛け合わせ台','IDEA BOX')
i=s.index('</svg>',s.index('<div class="br en">'));k=s.index('</div>',i);assert 'SANDBOX LAB' in s[i:k],s[i:k];s=s[:i]+s[i:k].replace('SANDBOX LAB','IDEA BOX')+s[k:]
import json
M=F.replace('index.html','app.webmanifest');m=json.load(open(M));m.update(name='IDEA BOX',short_name='IDEA BOX');open(M,'w').write(json.dumps(m,ensure_ascii=False))
open(F,'w').write(s);print(len(s))
