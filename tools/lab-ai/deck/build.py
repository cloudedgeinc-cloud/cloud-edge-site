from pptx import Presentation
from pptx.util import Inches as I,Pt,Emu
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as M,MSO_CONNECTOR as K
from pptx.enum.text import PP_ALIGN as A,MSO_ANCHOR as V
from pptx.oxml.ns import qn
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from lxml import etree
import copy,re
MIN,SAN,EN='Hiragino Mincho ProN','Hiragino Sans','Georgia'
INK,SUB,DEEP,TIF,GOLD,GT,W='0A2E33','3F5A5E','07686D','0ABAB5','F0D48A','80601A','FFFFFF'
p=Presentation();p.slide_width=I(13.333);p.slide_height=I(7.5)
# テーマ（色と書体）
m=p.slide_masters[0];tp=m.part.part_related_by(RT.THEME);t=tp.blob.decode()
for k,v in dict(dk2='05525A',lt2='EBFAF8',accent1=TIF,accent2='C99A35',accent3=DEEP,accent4='62D5CE',accent5=GOLD,accent6='F2D591').items(): t=re.sub(rf'(<a:{k}>).*?(</a:{k}>)',rf'\1<a:srgbClr val="{v}"/>\2',t,flags=re.S)
for tag,f in(('majorFont',MIN),('minorFont',SAN)): t=re.sub(rf'(<a:{tag}>\s*<a:latin typeface=")[^"]*("[^>]*>\s*<a:ea typeface=")[^"]*',rf'\g<1>{f}\g<2>{f}',t)
t=re.sub(r'<a:font script="Jpan"[^>]*/>','',t).replace('name="Office Theme"','name="SANDBOX LAB"');tp._blob=t.encode()
# 使わないレイアウトを外し タイトルのみを16:9へ
lay=p.slide_layouts[5]
for l in list(p.slide_layouts):
    if l.name!=lay.name: p.slide_layouts.remove(l)
for ph in list(lay.placeholders):
    if ph.placeholder_format.type!=1 and ph.placeholder_format.idx!=0: ph._element.getparent().remove(ph._element)
    else: ph.left,ph.top,ph.width,ph.height=I(.8),I(.55),I(11.7),I(1.6)
for sh in m.placeholders:
    sh.left,sh.width=I(.8),I(11.7)
for ph in list(m.placeholders):
    if ph.placeholder_format.idx in(10,11,12): ph._element.getparent().remove(ph._element)
CUR=None;REG=[]
def G(c=None,e='rise',d=0,step=0):
    global CUR; CUR=None if c is None else [c,e,d,step]
def reg(o,ef=None):
    if CUR: REG.append((o,CUR[0],ef or CUR[1],CUR[2]));CUR[2]+=CUR[3]
    return o
def nx(ms):
    if CUR: CUR[2]+=ms
def rgb(x): return C.from_string(x)
def font(r,sz,col,b=False,f=SAN):
    r.font.size=Pt(sz);r.font.bold=b;r.font.color.rgb=rgb(col);r.font.name=f
    pr=r._r.get_or_add_rPr();pr.set('lang','ja-JP');pr.set('altLang','en-US')
    for tg in('a:ea',):
        e=etree.SubElement(pr,qn(tg));e.set('typeface',MIN if f==EN else f)
def put(tf,lines,al=A.LEFT,sp=1.15,after=0):
    tf.word_wrap=True;tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    for i,L in enumerate(lines):
        q=tf.paragraphs[0] if i==0 else tf.add_paragraph();q.alignment=al;q.line_spacing=sp;q.space_after=Pt(after)
        for a in L: r=q.add_run();r.text=a[0];font(r,*a[1:])
def tx(s,x,y,w,h,lines,al=A.LEFT,an=V.TOP,sp=1.15,name=None,after=0):
    b=s.shapes.add_textbox(I(x),I(y),I(w),I(h));put(b.text_frame,lines,al,sp,after);b.text_frame.vertical_anchor=an
    if name:b.name=name
    return reg(b)
def sh(s,k,x,y,w,h,fill=None,line=None,lw=1.5,alpha=None,dash=None,grad=None,name=None):
    o=s.shapes.add_shape(k,I(x),I(y),I(w),I(h));o.shadow.inherit=False
    if grad:
        o.fill.gradient();o.fill.gradient_angle=grad[2] if len(grad)>2 else 0
        for g,c in zip(o.fill.gradient_stops,grad[:2]): g.color.rgb=rgb(c)
    elif fill:
        o.fill.solid();o.fill.fore_color.rgb=rgb(fill)
        if alpha is not None: e=etree.SubElement(o._element.spPr.find(qn('a:solidFill'))[0],qn('a:alpha'));e.set('val',str(int(alpha*1000)))
    else:o.fill.background()
    if line:
        o.line.color.rgb=rgb(line);o.line.width=Pt(lw)
        if dash:o.line.dash_style=dash
    else:o.line.fill.background()
    if name:o.name=name
    return reg(o,'pop')
def ln(s,x1,y1,x2,y2,c,w=2,dash=None):
    x1,x2=min(x1,x2),max(x1,x2);flip=y2<y1
    o=s.shapes.add_connector(K.STRAIGHT,I(x1),I(min(y1,y2)),I(x2),I(max(y1,y2)));o.line.color.rgb=rgb(c);o.line.width=Pt(w)
    if flip:o._element.spPr.find(qn('a:xfrm')).set('flipV','1')
    if dash:o.line.dash_style=dash
    return reg(o,'wipe')
def pic(s,f,x,y,w=None,h=None,alt=''):
    o=s.shapes.add_picture(f,I(x),I(y),I(w) if w else None,I(h) if h else None);o._element.nvPicPr.cNvPr.set('descr',alt);return reg(o,'pop')
def slide(n,title,note,box=(.8,.55,11.7,1.6),al=A.LEFT,sp=1.18):
    G()
    s=p.slides.add_slide(lay)
    _,rid=s.part.get_or_add_image_part(f'a/bg{n}.jpg')
    bg=etree.fromstring(f'<p:bg xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><p:bgPr><a:blipFill dpi="0" rotWithShape="1"><a:blip r:embed="{rid}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch></a:blipFill><a:effectLst/></p:bgPr></p:bg>')
    s._element.cSld.insert(0,bg)
    if n>1:
        tr=etree.fromstring('<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="slow"><p:push dir="l"/></p:transition>')
        c=s._element.find(qn('p:clrMapOvr'));c.addnext(tr)
    h=s.shapes.title;h.left,h.top,h.width,h.height=[I(v) for v in box];put(h.text_frame,title,al,sp);h.text_frame.vertical_anchor=V.TOP
    s.notes_slide.notes_text_frame.text=note
    return s
from pptx.enum.dml import MSO_LINE as D
T=lambda a,c=INK,z=40:(a,z,c,True,MIN)
# 1
s=slide(1,[[T('想像の外を',GOLD,58)],[T('マーケティングの',W,58)],[T('アイデアに',W,58)]],'【約30秒】今日ご紹介するのは SANDBOX LAB という 起業家のための取り組みです。AIの使い方を教える会ではありません。AIを自分の仕事に入れるためのアイデアを 起業家同士で出し合う場です。',(.8,1.95,7.2,3.4))
pic(s,'a/mark.png',.8,.62,h=.92,alt='SANDBOXのロゴマーク');tx(s,1.8,.62,6,.92,[[('SANDBOX LAB',28,W,True,EN)],[('起業家のアイデアラボ　by CLOUD EDGE',14,'D5F4F1')]],an=V.MIDDLE)
tx(s,.8,5.6,7,.9,[[('起業家同士で アイデアを貸し合い',20,W)],[('自分の仕事に AIを実装していく',20,W)]],sp=1.3)
cx,cy=10.15,3.55
PL=[(9.95,1.15,'昔の熱中'),(12.0,1.95,'育った土地'),(11.95,5.0,'人とのご縁'),(8.15,1.95,'好きなこと')]
for k,(px,py) in enumerate([q[:2] for q in PL]+[(8.46,5.3)]):
    if k<4: G(1,'wipe',k*350)
    else: G()
    dd=((px-cx)**2+(py-cy)**2)**.5;x0,y0=cx+(px-cx)*1.45/dd,cy+(py-cy)*1.45/dd;ln(s,*((x0,y0,px,py) if x0<px else (px,py,x0,y0)),GOLD,1.5)
sh(s,M.OVAL,cx-1.45,cy-1.45,2.9,2.9,'055158','A9E8E3',1.75,dash=D.DASH)
tx(s,cx-1.4,cy-.95,2.8,1.9,[[('SNS投稿',18,'CFEBE8')],[('値引き　チラシ',18,'CFEBE8')],[('広告',18,'CFEBE8')],[('想像の内側',14,'A9E8E3')]],A.CENTER,V.MIDDLE,1.3)
for k,(px,py,a) in enumerate(PL):
    G(1,'pop',k*350+200);o=sh(s,M.ROUNDED_RECTANGLE,px-.85,py-.28,1.7,.56,grad=('F6E7B8','E0B856',0));o.adjustments[0]=.5;put(o.text_frame,[[(a,16,'3A2A05',True)]],A.CENTER);o.text_frame.vertical_anchor=V.MIDDLE
G();o=sh(s,M.ROUNDED_RECTANGLE,8.46-.95,5.3-.3,1.9,.6,'05525A',GOLD,2,dash=D.DASH);o.adjustments[0]=.5;put(o.text_frame,[[('まだない答え',16,'F6E2A4',True)]],A.CENTER);o.text_frame.vertical_anchor=V.MIDDLE
# 2
s=slide(2,[[T('学んだ 触った　'),T('でも 成果は まだ',DEEP)]],'【約40秒】「AIの動画は見た 話も聞いた 少し触ってもみた。でも売上や仕事は変わっていない。心当たりはありませんか」と問いかけます。相手の手が止まった所を 一つ聞いてください。足りないのは知識ではなく 自分の仕事のどこに入れるかというアイデアです。',(.8,.7,11.7,.9))
N=[('動画を 見た','すごい時代だと分かった'),('話を 聞いた','道具の名前も覚えた'),('触ってみた','面白い でも売上は同じ'),('成果に つながった','多くの人が 手前で止まる')]
for i,(a,b) in enumerate(N):
    x=.8+i*3.05;G(1 if i<2 else 2,'wipe',i*700+450 if i<2 else 0)
    if i<3: ln(s,x+.32,3.62,x+3.05,3.62,TIF if i<2 else 'C99A35',2.5,None if i<2 else D.DASH)
for i,(a,b) in enumerate(N):
    G(1 if i<3 else 2,'rise',i*700 if i<3 else 400);x=.8+i*3.05;pic(s,f'a/ic{i}.png',x-.05,1.95,h=1.3,alt=a)
    sh(s,M.OVAL,x,3.46,.32,.32,TIF if i<3 else W,None if i<3 else 'C99A35',2.5)
    tx(s,x,4.0,2.9,1,[[(a,23,INK if i<3 else GT,True,MIN)],[(b,16,SUB)]],sp=1.3)
G(3);tx(s,.8,5.2,11.7,1.35,[[('足りないのは AIの知識ではなく',24,INK,True,MIN)],[('自分の仕事に落とし込む アイデア',34,GT,True,MIN)]],A.CENTER,V.MIDDLE)
# 3
s=slide(3,[[T('自分でも 気づかなかった ',INK,34),T('＋α',GT,34),T('を 本業と 掛け合わせる',INK,34)]],'【約50秒】同じ業種の人が同じAIを使えば 出てくる答えも似てきます。差をつくるのは 真ん中のαです。趣味 昔打ち込んだこと 育った土地。仕事と関係ないと思っていたものほど 同業者にはまねできません。相手に「仕事以外で 夢中になったことは何ですか」と聞くと 話が広がります。',(.8,.7,11.7,.9))
G(1);tx(s,.8,1.95,4.6,.5,[[('本業 × AI だけなら',22,SUB,True,MIN)]])
for i in range(6):
    G(1,'pop',250+i*130);o=sh(s,M.OVAL,.85+(i%3)*1.35,2.65+(i//3)*1.35,1.2,1.2,'6F8987');put(o.text_frame,[[('会計士×AI',13,W,True)]],A.CENTER);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False
G(1,'rise',1200);tx(s,.8,5.5,4.6,.6,[[('同じサービスの競合が 増えていく',20,SUB,True,MIN)]])
G(2);sh(s,M.RIGHT_ARROW,5.4,3.6,.75,.6,grad=('F0D48A','C99A35',0))
G(2,'pop',300);sh(s,M.OVAL,6.55,1.85,2.55,2.55,'07838A',alpha=92);G(3,'pop',0);sh(s,M.OVAL,8.1,1.85,2.55,2.55,'62D5CE',alpha=80);G(2,'pop',600);sh(s,M.OVAL,7.32,3.2,2.55,2.55,'E0B856',alpha=82)
G(2,'fade',500);tx(s,6.62,2.5,1.5,.8,[[('メイン',18,W,True,MIN)],[('ビジネス',18,W,True,MIN)]],A.CENTER);G(3,'fade',200);tx(s,9.1,2.3,1.4,.9,[[('α',40,INK,True,EN)]],A.CENTER);G(2,'fade',800);tx(s,7.85,4.75,1.5,.6,[[('AI',30,'3A2A05',True,EN)]],A.CENTER)
G(4,'pop',0);o=sh(s,M.OVAL,8.03,2.98,1.14,1.14,W);put(o.text_frame,[[('あなた',15,DEEP,True)],[('だけ',15,DEEP,True)]],A.CENTER,1.0);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False
G(3,'wipe',500);tx(s,10.95,1.95,1.9,3.6,[[('秘めた興味',20,GT,True,MIN)]]+[[(a,18,INK,True)] for a in('好きなこと','昔の熱中','育った土地','人とのご縁')],sp=1.25,after=9)
G(4,'rise',300);tx(s,6.2,5.9,6.6,.9,[[('AIに 置き換えられないのは 人の熱量',16,SUB,True)],[('あなただけの 仕事とマーケティングになる',23,DEEP,True,MIN)]],sp=1.25)
# 4
s=slide(4,[[T('どれほど頭のいい一人も',W,40)]],'【約40秒】一人で考えていると 掛け合わせはゼロです。二人ずつ話すとして 10人なら45通り 30人なら435通りの組み合わせが生まれます（人数×(人数−1)÷2）。自分にないアイデアは 借りればいい。その代わり 自分のアイデアも貸す。先生と生徒に分かれず 全員が考える側に立ちます。')
G(4,'wipe');tx(s,.8,1.25,8.5,.85,[[('みんなのアイデアには 勝てない',42,GOLD,True,MIN)]],name='みんなのアイデアには勝てない')
y=2.45
for kk,(a,b,z) in enumerate((('1人','0',34),('10人','45',54),('30人','435',88))):
    G(kk+1);hh=z/72*1.2;tx(s,.8,y,1.5,hh,[[(a,24,W,True,MIN)]],an=V.BOTTOM);tx(s,2.3,y,4.6,hh,[[(b,z,GOLD,True,EN),(' 通り',22,GOLD,True,MIN)]],an=V.BOTTOM,sp=.95);y+=hh+.12
G();tx(s,.8,6.02,6.2,.4,[[('二人ずつ話したときに 生まれる組み合わせの数',14,'D5F4F1')]])
for kk,q in enumerate((1,10,30)): G(kk+1,'fade',150);reg_pic=s.shapes.add_picture(f'a/net{q}.png',I(7.95),I(2.15),None,I(3.5));reg_pic._element.nvPicPr.cNvPr.set('descr',f'{q}人のつながりの図');reg(reg_pic,'fade' if q<30 else 'pop')
for i,a in enumerate(('借りる','貸す','全員で考える')):
    G(4,'rise',500+i*250);x=(7.3,8.85,10.2)[i];tx(s,x,5.8,2.6,.5,[[(a,22,W,True,MIN)]])
# 5
s=slide(5,[[T('アイデアは 経営者同士の ディスカッションで ',INK,32),T('固まる',GT,32)]],'【約50秒】ここが SANDBOX の中心です。たとえば会計士が「決算書を絵にして贈る」という案を出すと 違う業種の人から 使い道 弱点 作り方 最初のお客様まで出てきます。一人の思いつきが 仕事の形になっていきます。※やりとりはイメージです。',(.8,.7,11.7,.9))
o=sh(s,M.OVAL,5.12,2.25,3.1,3.1,grad=('0ABAB5','07666C',45),line='C29A3C',lw=6);tx(s,5.3,2.62,2.74,.95,[[('会計士が 出した案',14,GOLD,True)],[('決算アート',26,W,True,MIN)]],A.CENTER,sp=1.1);pic(s,'a/frame.png',6.0,3.75,h=1.02,alt='決算書から生まれた絵')
R=[('工務店の社長','引き渡しの日にも 贈れそう','使い道が 広がる'),('美容室の経営者','赤字の年は 飾りたくないかも','弱点が 見つかる'),('印刷会社の社長','額に入れるまで うちで受けます','一緒に組む仲間が できる'),('弁護士','作風の権利は 先に確かめよう','安心して 売り出せる'),('飲食店のオーナー','まず うちの決算で 試してみて','最初の実績が できる'),('研修講師','社員に話す台本も 付けよう','売り方が 決まる')]
for i,(a,b,c) in enumerate(R):
    G(1 if i<3 else 2,'rise',(i%3)*650);L=i<3;yy=1.85+(i%3)*1.5;ax=3.95 if L else 8.5;pic(s,f'a/av{i}.png',ax,yy,h=.9,alt=a)
    ln(s,4.88 if L else 8.3-.12,yy+.45,5.1 if L else 8.47,yy+.45,'C29A3C',2) if i%3==1 else None
    tx(s,.55 if L else 9.55,yy-.08,3.25,1.2,[[(a,14,DEEP,True)],[(b,16,INK,True)],[(c,15,GT,True,MIN)]],A.RIGHT if L else A.LEFT,sp=1.22)
G();tx(s,.8,6.2,11.7,.35,[[('やりとりは イメージです',12,SUB)]],A.CENTER)
# 6
s=slide(6,[[('SANDBOX PLAY',50,DEEP,True,EN)]],'【約50秒】最初の入口が SANDBOX PLAY です。参加は無料で AIがはじめての方も入れます。前半は主宰の竹田が登壇し 後半は全員が手を動かすワークショップです。帰るときには 明日 自分の会社で試すことが一つ決まっています。',(.8,1.0,8.2,1.0))
o=sh(s,M.ROUNDED_RECTANGLE,.8,.45,2.6,.44,DEEP);o.adjustments[0]=.5;put(o.text_frame,[[('だれでも 参加無料',15,W,True)]],A.CENTER);o.text_frame.vertical_anchor=V.MIDDLE
tx(s,.8,2.1,7.5,.7,[[('砂場で遊ぶように AIを 自分の仕事へ',28,INK,True,MIN)]])
for i in range(2): G(2,'wipe',i*900);ln(s,.8+i*4.05+.7,3.95,.8+(i+1)*4.05,3.95,'C99A35',2.5)
for i,(a,b) in enumerate((('主宰の話を 聞く',('AIで何ができるようになったか','自分の会社での実例で話します')),('全員が 手を動かす',('本業にαを足した案を作り','近くの席と見せ合います')),('一つ 決めて帰る',('自分の会社の どの仕事に入れるか','明日の一歩を決めます')))):
    G(1 if i==0 else 2,'rise',0 if i==0 else (i-1)*900+350)
    x=.8+i*4.05;o=sh(s,M.OVAL,x,3.6,.7,.7,W,'C99A35',2.25);put(o.text_frame,[[(str(i+1),26,GT,True,EN)]],A.CENTER);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False
    tx(s,x,4.45,3.95,1.4,[[(a,24,INK,True,MIN)]]+[[(q,16,INK)] for q in b],sp=1.25)
G();o=sh(s,M.ROUNDED_RECTANGLE,8.95,.5,3.6,2.25,W,alpha=72,name='第1回の日程');o.adjustments[0]=.07
tx(s,9.15,.58,3.25,2.1,[[('第1回　2027年',15,DEEP,True)],[('1.26',44,DEEP,True,EN),(' 火曜 19時から',18,INK,True)],[('会場 先着20名 と オンライン',15,INK,True)],[('登壇 竹田 陽一',15,INK,True),('　CLOUD EDGE 代表',12,INK)]],an=V.MIDDLE,sp=1.2,name='第1回のご案内')
# 7
s=slide(7,[[('SANDBOX SESSION',48,GOLD,True,EN)]],'【約40秒】PLAYの先にあるのが SANDBOX SESSION です。見つけたアイデアを 実際のビジネスの実行につなげる場です。いきなりは申し込めません。PLAYに参加した方の中から ご案内します。だから まずPLAYに来てください とつなげます。',(.8,.8,9.7,1.0))
tx(s,.8,1.85,8,1.3,[[('アイデアを ビジネスの 実行へ',34,W,True,MIN)],[('AIの実装を始めた経営者同士が 本気で議論する場',18,'DDF3F1')]],sp=1.3)
pic(s,'../lab/img/pair.png',10.75,.75,h=3.3,alt='2人の経営者のイラスト')
G(1,'wipe');ln(s,.95,4.2,12.75,4.2,GOLD,2.25)
for i,(a,b) in enumerate((('案を 持ち寄る',('PLAYで見つけた案を','途中のまま出す')),('本気で 議論する',('違う業種の経営者が','意見を出し合う')),('自分の会社で 試す',('小さく始めて','結果を仲間に話す')),('ピッチで 発表する',('投資家から出資を募る','舞台も これからつくる')))):
    G(1,'rise',250+i*600);x=.8+i*3.05;sh(s,M.OVAL,x,4.05,.3,.3,GOLD);tx(s,x,4.5,2.9,1.3,[[(a,22,'F6E2A4',True,MIN)]]+[[(q,16,W)] for q in b],sp=1.25)
G(2,'pop');o=sh(s,M.ROUNDED_RECTANGLE,.8,6.05,5.6,.5,None,GOLD,1.5);o.adjustments[0]=.2;put(o.text_frame,[[('PLAYに参加した方の中から ご案内します',17,'F6E2A4',True)]],A.CENTER);o.text_frame.vertical_anchor=V.MIDDLE
# 8
s=slide(8,[[T('一人で 考えるのは ここまで',INK,42)],[T('まずは 遊びに来てください',DEEP,42)]],'【約30秒】「こんな方に来てほしいんです」と3つを読み 目の前の方がどれに近いかを聞きます。その場でQRコードを読み取ってもらい 申し込みまで一緒に進めてください。紹介者の欄に ご自分の名前を書いてもらうのを忘れずに。',(.8,.7,8.6,1.7))
for i,a in enumerate(('AIを まだ ほとんど使っていない','学んだけれど 仕事に入っていない','このままだと 置いていかれそう')):
    G(1,'rise',i*600);y=2.75+i*.68;o=sh(s,M.OVAL,.8,y+.02,.4,.4,DEEP);put(o.text_frame,[[('✓',15,W,True)]],A.CENTER);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False;tx(s,1.4,y,6.5,.45,[[(a,21,INK,True)]],an=V.MIDDLE)
G();pic(s,'../lab/img/team.png',1.0,4.85,h=1.95,alt='6人の経営者のイラスト')
G(2,'pop');o=sh(s,M.ROUNDED_RECTANGLE,8.6,2.5,3.9,3.85,W);o.adjustments[0]=.06
G(2,'pop',250);pic(s,'a/qr.png',9.4,2.65,h=2.3,alt='申し込みページのQRコード');tx(s,8.7,5.02,3.7,1.25,[[('SANDBOX PLAY',24,DEEP,True,EN)],[('参加無料　お申し込みはこちら',15,INK,True)],[('cloud-edge.tokyo/lab',14,SUB)]],A.CENTER,sp=1.2)
NOTES=['映したまま「想像の外を マーケティングのアイデアに」を読む\n今日ご紹介するのは SANDBOX LAB という、起業家のためのアイデアラボです。AIの使い方を教える会ではありません。\n▶クリック1（4つの種が 円の外へ飛び出す）\n円の中は、みんながすぐ思いつく案です。その外側にある 好きなこと、昔の熱中、育った土地、人とのご縁。そこからアイデアを出し合います。', '▶クリック1（動画 → 話 → 触ってみた が順に出る）\n「AIの動画は見た。話も聞いた。少し触ってもみた。心当たりはありませんか」と問いかける。\n▶クリック2（点線と ？ が出る）\n「でも、売上や仕事は変わりましたか」。ここで相手の話を一つ聞く。\n▶クリック3（結論が出る）\n足りないのは知識ではなく、自分の仕事のどこに入れるかというアイデアです。', '▶クリック1（会計士×AI が6つ並ぶ）\n会計士がAIで仕事を速くすると、隣の会計士も同じAIで同じことを始めます。同じサービスの競合が増えて、最後は値段で選ばれてしまいます。\n▶クリック2（メインビジネスとAIの円）\nメインビジネスとAI。ここまでは みんな同じです。\n▶クリック3（αの円と 秘めた興味）\nAIに置き換えられないのは、人が持っている熱量です。仕事と関係ないと思っていた興味や経験を、私たちはαと呼びます。「仕事以外で 夢中になったことは何ですか」と聞くと話が広がります。\n▶クリック4（あなただけ）\nこの3つを掛け合わせると、同業者にはまねできない、あなただけの仕事とマーケティングになります。', '▶クリック1（1人 0通り）\n一人で考えていると、組み合わせはゼロです。\n▶クリック2（10人 45通り）\n二人ずつ話すとして、10人なら45通り。\n▶クリック3（30人 435通り）\n30人なら435通り（人数×(人数−1)÷2）。ここで少し間を置く。\n▶クリック4（みんなのアイデアには 勝てない）\n自分にないアイデアは借りればいい。その代わり、自分のアイデアも貸す。先生と生徒に分かれず、全員が考える側に立ちます。', 'ここが SANDBOX LAB の中心です。たとえば会計士が「決算書の数字を一枚の絵にして、毎年届ける」という案を出したとします。\n▶クリック1（左の3人）\n工務店の社長が 使い道を広げ、美容室の経営者が 弱点に気づき、印刷会社の社長が 一緒に組もうと言ってくれます。\n▶クリック2（右の3人）\n弁護士が 安心して売り出すための確認を、飲食店のオーナーが 最初の実績を、研修講師が 売り方を出してくれます。一人の思いつきが、仕事の形になっていきます。\n※やりとりはイメージです。', '最初の入口が SANDBOX PLAY です。だれでも無料で、AIがはじめての方も参加できます。第1回は2027年1月26日 火曜日の19時から、会場とオンラインで開きます。会場は先着20名で、くわしい場所は 申し込んだ方へお知らせします。\n▶クリック1（1 主宰の話を聞く）\nまず主宰の竹田が、AIで何ができるようになったかを、自分の会社の実例で話します。\n▶クリック2（2 → 3 が順に出る）\n次に全員が手を動かして、本業にαを足した案を作ります。帰るときには、自分の会社のどの仕事に入れるかが 一つ決まっています。\n※1月26日を過ぎたら、右上の日程を次の回に書き換えてください。', 'PLAYの先にあるのが SANDBOX SESSION です。見つけたアイデアを、実際のビジネスの実行につなげる場です。\n▶クリック1（4つの流れが順に出る）\n案を持ち寄り、違う業種の経営者同士で議論し、自分の会社で試して、結果をまた仲間に話します。その先に、投資家から出資を募るピッチの舞台も、これからつくっていきます。\n▶クリック2（ご案内の枠）\nいきなりは申し込めません。PLAYに参加した方の中からご案内します。だから まずPLAYに来てください、とつなげる。', '▶クリック1（3つが順に出る）\n「こんな方に来てほしいんです」と読み、目の前の方がどれに近いかを聞く。\n▶クリック2（QRコード）\nその場で読み取ってもらい、申し込みまで一緒に進める。ほとんど選ぶだけで、1分ほどです。紹介者の欄に ご自分の名前を書いてもらうのを忘れずに。']
for sl,t in zip(p.slides,NOTES): sl.notes_slide.notes_text_frame.text=t
p.core_properties.title='SANDBOX LAB 紹介資料';p.core_properties.author='株式会社 CLOUD EDGE'
for sl in p.slides:
    for e in sl._element.iter(qn('a:effectRef')): e.set('idx','0')
for part in (p.part.package,p.part):
    for rid,r in list(part._rels.items()):
        if r.reltype.endswith(('/thumbnail','/printerSettings')): part._rels.pop(rid)
import anim
anim.apply(p,REG)
import sys
p.save('SANDBOX_LAB.pptx')
anim.stages(REG)
