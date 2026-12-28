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
def ln(s,x1,y1,x2,y2,c,w=2,dash=None,head=None):
    x1,x2=min(x1,x2),max(x1,x2);flip=y2<y1
    o=s.shapes.add_connector(K.STRAIGHT,I(x1),I(min(y1,y2)),I(x2),I(max(y1,y2)));o.line.color.rgb=rgb(c);o.line.width=Pt(w)
    if flip:o._element.spPr.find(qn('a:xfrm')).set('flipV','1')
    if dash:o.line.dash_style=dash
    if head: e=etree.SubElement(o._element.spPr.find(qn('a:ln')),qn('a:'+head));e.set('type','triangle');e.set('w','med');e.set('len','med')
    return reg(o,'wipe')
def pic(s,f,x,y,w=None,h=None,alt=''):
    o=s.shapes.add_picture(f,I(x),I(y),I(w) if w else None,I(h) if h else None);o._element.nvPicPr.cNvPr.set('descr',alt);return reg(o,'pop')
def slide(n,title,note,box=(.8,.55,11.7,1.6),al=A.LEFT,sp=1.18):
    G()
    s=p.slides.add_slide(lay)
    _,rid=s.part.get_or_add_image_part(f'a/bn{n}.jpg')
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
s=slide(1,[[T('経営者のための',W,50)],[T('AI実装ラボ',GOLD,72)]],'',(.8,1.85,7.2,2.6))
tx(s,.8,4.32,6,1.0,[[('想像の外を',23,W,True,MIN)],[('マーケティングのアイディアに',23,W,True,MIN)]],sp=1.22)
pic(s,'a/mark.png',.8,.55,h=1.02,alt='SANDBOX LABのロゴマーク');tx(s,1.92,.55,5,.56,[[('SANDBOX LAB',28,W,True,EN)]],an=V.MIDDLE,sp=1.0)
tx(s,1.94,1.14,.4,.36,[[('by',14,'D5F4F1')]],an=V.MIDDLE,sp=1.0);pic(s,'a/ce.png',2.28,1.16,h=.33,alt='CLOUD EDGE')
tx(s,.8,5.55,7,.9,[[('経営者同士で アイディアを貸し合い',20,W)],[('自分の仕事に AIを実装していく',20,W)]],sp=1.3)
G(0,'float');pic(s,'a/cube.png',9.896-1.35,3.507-1.45,h=2.9,alt='ゴールドの立方体');G()
ND=[('好きなこと',7.35,4.8,0),('昔の熱中',7.59,1.54,1),('育った土地',12.44,2.21,2),('人とのご縁',12.3,5.44,3)]
for a,x,y,k in ND:
    G(1,'pop',k*350);pic(s,'a/dot.png',x-.3,y-.3,h=.6,alt='')
    G(1,'rise',k*350+120);tx(s,x-1.2,y+(.2 if k in(0,3) else -.62),2.4,.42,[[(a,20,'FBEBB4',True,MIN)]],A.CENTER,V.MIDDLE,1.0)
# 2
s=slide(2,[[T('学んだ 触った　'),T('でも 成果は まだ',DEEP)]],'【約40秒】「AIの動画は見た 話も聞いた 少し触ってもみた。でも売上や仕事は変わっていない。心当たりはありませんか」と問いかけます。相手の手が止まった所を 一つ聞いてください。足りないのは知識ではなく 自分の仕事のどこに入れるかというアイディアです。',(.8,.7,11.7,.9))
N=[('動画を 見た','すごい時代だと分かった'),('話を 聞いた','道具の名前も覚えた'),('触ってみた','面白い でも売上は同じ'),('成果に つながった','多くの人が 手前で止まる')]
for i,(a,b) in enumerate(N):
    x=.8+i*3.05;G(1 if i<2 else 2,'wipe',i*700+450 if i<2 else 0)
    if i<3: ln(s,x+.32,3.62,x+3.05,3.62,TIF if i<2 else 'C99A35',2.5,None if i<2 else D.DASH)
for i,(a,b) in enumerate(N):
    G(1 if i<3 else 2,'rise',i*700 if i<3 else 400);x=.8+i*3.05;pic(s,f'a/ic{i}.png',x-.05,1.95,h=1.3,alt=a)
    sh(s,M.OVAL,x,3.46,.32,.32,TIF if i<3 else W,None if i<3 else 'C99A35',2.5)
    tx(s,x,4.0,2.9,1,[[(a,23,INK if i<3 else GT,True,MIN)],[(b,16,SUB)]],sp=1.3)
G(3,'fade');o=sh(s,M.ROUNDED_RECTANGLE,2.3,5.12,8.7,1.4,grad=('FFFFFF','FBEBBB',0),line='E0B856',lw=1);o.adjustments[0]=.12
G(3,'rise',150);tx(s,.8,5.16,11.7,1.32,[[('足りないのは AIの知識ではなく',24,INK,True,MIN)],[('自分の仕事に落とし込む アイディア',34,GT,True,MIN)]],A.CENTER,V.MIDDLE)
# 3
s=slide(3,[[T('自分でも 気づかなかった ',INK,34),T('＋α',GT,34),T('を 本業と 掛け合わせる',INK,34)]],'【約50秒】同じ業種の人が同じAIを使えば 出てくる答えも似てきます。差をつくるのは 真ん中のαです。趣味 昔打ち込んだこと 育った土地。仕事と関係ないと思っていたものほど 同業者にはまねできません。相手に「仕事以外で 夢中になったことは何ですか」と聞くと 話が広がります。',(.8,.7,11.7,.9))
G(1);tx(s,.8,1.95,4.6,.5,[[('本業 × AI だけなら',22,SUB,True,MIN)]])
for i in range(6):
    G(1,'pop',250+i*130);o=sh(s,M.OVAL,.85+(i%3)*1.35,2.65+(i//3)*1.35,1.2,1.2,grad=('93AAA8','5A7471',45));put(o.text_frame,[[('会計士×AI',13,W,True)]],A.CENTER,1.0);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False
G(1,'rise',1200);tx(s,.8,5.5,4.6,.6,[[('同じサービスの競合が 増えていく',20,SUB,True,MIN)]])
G(2);sh(s,M.RIGHT_ARROW,5.4,3.6,.75,.6,grad=('F0D48A','C99A35',0))
G(2,'pop',300);sh(s,M.OVAL,6.55,1.85,2.55,2.55,'07838A',alpha=92,name='メインビジネス');G(3,'pop',0);sh(s,M.OVAL,8.1,1.85,2.55,2.55,'62D5CE',alpha=80);G(2,'pop',600);sh(s,M.OVAL,7.32,3.2,2.55,2.55,'E0B856',alpha=82)
G(2,'fade',500);tx(s,6.62,2.5,1.5,.8,[[('メイン',18,W,True,MIN)],[('ビジネス',18,W,True,MIN)]],A.CENTER);G(3,'fade',200);tx(s,9.1,2.3,1.4,.9,[[('α',40,INK,True,EN)]],A.CENTER);G(2,'fade',800);tx(s,7.85,4.75,1.5,.6,[[('AI',30,'3A2A05',True,EN)]],A.CENTER)
G(4,'pop',0);o=sh(s,M.OVAL,8.03,2.98,1.14,1.14,W);put(o.text_frame,[[('あなた',15,DEEP,True)],[('だけ',15,DEEP,True)]],A.CENTER,1.0);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False
G(3,'wipe',500);tx(s,10.95,1.95,1.9,3.6,[[('秘めた興味',20,GT,True,MIN)]]+[[(a,18,INK,True)] for a in('好きなこと','昔の熱中','育った土地','人とのご縁')],sp=1.25,after=9)
G(4,'rise',300);tx(s,6.2,5.9,6.6,.9,[[('AIに 置き換えられないのは 人の熱量',16,SUB,True)],[('あなただけの 仕事とマーケティングになる',23,DEEP,True,MIN)]],sp=1.25)
# 4 事例
s=slide(4,[[T('たとえば '),T('決算書が ',DEEP),T('アートになる',GT)]],'',(.8,.62,11.7,.9))
def blk(y,a,b,g,c,d):
    G(1,'pop',d);o=sh(s,M.ROUNDED_RECTANGLE,.8,y,3.5,.98,grad=g);o.adjustments[0]=.2
    G(1,'fade',d+150);tx(s,.8,y,3.5,.98,[[(a,13,c,True)],[(b,22,c,True,MIN)]],A.CENTER,V.MIDDLE,1.12)
blk(1.95,'メインビジネス','会計士',('0AABA8','05616A',20),W,0)
blk(3.47,'α 秘めた興味','現代アートへの興味',('FBEBB4','E0B856',20),'3A2A05',700)
blk(4.99,'道具','AI',('8FE3DD','3CC4BD',20),INK,1400)
for y,d in((2.93,500),(4.45,1200)): G(1,'fade',d);tx(s,.8,y,3.5,.54,[[('×',24,GT,True,SAN)]],A.CENTER,V.MIDDLE,1.0)
G(2,'wipe');sh(s,M.RIGHT_ARROW,4.52,3.68,.62,.55,grad=('F6E2A4','C99A35',0))
G(2,'pop',250);pic(s,'a/art.png',9.0-1.98,3.98-1.6,w=3.96,alt='決算書から生まれた ストリートアート風の絵')
def pill(cx,cy,n,a,c,d):
    G(c,'pop',d);o=sh(s,M.ROUNDED_RECTANGLE,cx-1.4,cy-.33,2.8,.66,grad=('FFFFFF','E4F7F5',90),line='C99A35',lw=1.5);o.adjustments[0]=.5
    G(c,'fade',d+100);o=sh(s,M.OVAL,cx-1.3,cy-.23,.46,.46,grad=('F2D07A','C08F28',45));put(o.text_frame,[[(str(n),15,W,True)]],A.CENTER,1.0);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False
    G(c,'fade',d+100);tx(s,cx-.76,cy-.3,2.2,.6,[[(a,14,INK,True)]],A.LEFT,V.MIDDLE,1.0)
XL,XR,YT,YB=6.75,11.25,1.98,5.98
pill(XL,YT,1,'決算書を 絵にする',2,600)
G(3,'wipe');ln(s,XL+1.45,YT,XR-1.45,YT,'C99A35',2.5,head='tailEnd');pill(XR,YT,2,'額に入れて 届ける',3,300)
G(3,'fade',900);ln(s,12.2,YT+.4,12.2,YB-.4,'C99A35',2.5,head='tailEnd');pill(XR,YB,3,'自宅で 毎日 目に入る',3,1200)
G(3,'fade',1800);ln(s,XL+1.45,YB,XR-1.45,YB,'C99A35',2.5,head='headEnd');pill(XL,YB,4,'来年は もっといい絵を',3,2100)
G(4,'fade');ln(s,5.8,YT+.4,5.8,YB-.4,'C99A35',2.5,head='headEnd')
G(4,'rise',300);tx(s,.8,6.42,11.7,.45,[[('数字を届ける仕事が ',18,INK,True,MIN),('お客様の一年を 応援する仕事に',20,GT,True,MIN)]],A.CENTER,V.MIDDLE,1.0)
# 5
s=slide(5,[[T('どれほど頭のいい一人も',W,40)]],'【約40秒】一人で考えていると 掛け合わせはゼロです。二人ずつ話すとして 10人なら45通り 30人なら435通りの組み合わせが生まれます（人数×(人数−1)÷2）。自分にないアイディアは 借りればいい。その代わり 自分のアイディアも貸す。先生と生徒に分かれず 全員が考える側に立ちます。')
G(4,'wipe');tx(s,.8,1.25,11.2,.85,[[('みんなのアイディアには 勝てない',42,GOLD,True,MIN)]],name='みんなのアイディアには勝てない')
y=2.45
for kk,(a,b,z) in enumerate((('1人','0',34),('10人','45',54),('30人','435',88))):
    G(kk+1);hh=z/72*1.2;tx(s,.8,y-(z-24)/320,1.5,hh,[[(a,24,W,True,MIN)]],an=V.BOTTOM);tx(s,2.3,y,4.6,hh,[[(b,z,GOLD,True,MIN),(' 通り',22,GOLD,True,MIN)]],an=V.BOTTOM,sp=.95);y+=hh+.12
G();tx(s,.8,6.02,6.2,.4,[[('二人ずつ話したときに 生まれる組み合わせの数',14,'D5F4F1')]])
for kk,q in enumerate((1,10,30)): G(kk+1,'fade',150);reg_pic=s.shapes.add_picture(f'a/net{q}.png',I(7.95),I(2.15),None,I(3.5));reg_pic._element.nvPicPr.cNvPr.set('descr',f'{q}人のつながりの図');reg(reg_pic,'fade' if q<30 else 'pop')
for i,a in enumerate(('借りる','貸す','全員で考える')):
    G(4,'rise',500+i*250);x=(7.3,8.85,10.2)[i];tx(s,x,5.8,2.6,.5,[[(a,22,W,True,MIN)]])
# 6
s=slide(6,[[T('アイディアは 経営者同士の ディスカッションで ',INK,31),T('磨かれる',GT,31)]],'【約50秒】ここが SANDBOX の中心です。たとえば会計士が「決算書を絵にして贈る」という案を出すと 違う業種の人から 使い道 弱点 作り方 最初のお客様まで出てきます。一人の思いつきが 仕事の形になっていきます。※やりとりはイメージです。',(.8,.7,11.7,.9))
o=sh(s,M.OVAL,.85,1.9,3.3,3.3,grad=('0ABAB5','07666C',45),line='C29A3C',lw=6);tx(s,1.05,2.28,2.9,.95,[[('会計士が 出した案',14,GOLD,True)],[('決算アート',27,W,True,MIN)]],A.CENTER,sp=1.1);pic(s,'a/art.png',1.66,3.36,w=1.68,alt='決算書から生まれた絵')
R=[(3,'弁護士','作風の権利は 先に確かめておこう','安心して 売り出せる'),(1,'美容室の経営者','お店にも 飾りたくなる絵がいいな','使い道が 広がる'),(4,'飲食店のオーナー','まず うちの決算で 試してみて','最初の実績が できる')]
for i,(v,a,b,c) in enumerate(R):
    yy=1.72+i*1.13;d=i*650
    G(1,'rise',d);o=sh(s,M.ROUNDED_RECTANGLE,5.05,yy,7.5,.98,grad=('FFFFFF','E6F8F6',0),line='BFE9E5',lw=1);o.adjustments[0]=.5
    G(1,'rise',d);pic(s,f'a/av{v}.png',4.72,yy-.01,h=1.0,alt=a)
    G(1,'rise',d);tx(s,5.95,yy+.02,4.1,.94,[[(a,13,DEEP,True)],[(b,17,INK,True)]],an=V.MIDDLE,sp=1.15)
    G(1,'fade',d+300);tx(s,9.95,yy,2.4,.98,[[(c,17,GT,True,MIN)]],A.RIGHT,V.MIDDLE,1.0)
for i,(v,a) in enumerate(((0,'デザイナー'),(2,'不動産会社の社長'),(5,'研修講師'))):
    x=(4.72,6.42,8.75)[i];G(2,'pop',i*300);pic(s,f'a/av{v}.png',x,5.16,h=.62,alt=a);G(2,'fade',i*300+100);tx(s,x+.7,5.16,1.7,.62,[[(a,13,INK,True)]],an=V.MIDDLE,sp=1.0)
G(2,'rise',1200);tx(s,10.2,5.16,2.35,.62,[[('みんなで 磨き合う',18,GT,True,MIN)]],A.RIGHT,V.MIDDLE,1.0)
G();tx(s,.85,5.36,3.3,.3,[[('やりとりは イメージです',12,SUB)]],A.CENTER)
G(3,'fade');o=sh(s,M.ROUNDED_RECTANGLE,2.3,6.05,8.74,.68,grad=('0A9DA0','05525A',0));o.adjustments[0]=.5
G(3,'rise',150);tx(s,2.3,6.05,8.74,.68,[[('磨いた案を 仲間の前で発表する　',18,W,True,MIN),('ピッチプレゼン',22,GOLD,True,MIN)]],A.CENTER,V.MIDDLE,1.0)
# 7
s=slide(7,[[('SANDBOX PLAY',50,DEEP,True,EN)]],'【約50秒】最初の入口が SANDBOX PLAY です。参加は無料で AIがはじめての方も入れます。前半は主宰の竹田が登壇し 後半は全員が手を動かすワークショップです。帰るときには 明日 自分の会社で試すことが一つ決まっています。',(.8,1.0,8.2,1.0))
o=sh(s,M.ROUNDED_RECTANGLE,.8,.45,2.6,.44,grad=('0AABA8','05616A',0));o.adjustments[0]=.5;put(o.text_frame,[[('だれでも 参加無料',15,W,True)]],A.CENTER,1.0);o.text_frame.vertical_anchor=V.MIDDLE
tx(s,.8,1.98,8.1,1.2,[[('起業家が 転んでも 立ち上がれる 砂場',27,INK,True,MIN)],[('AIを 自分の仕事へ つなげていく',19,DEEP,True,MIN)]],sp=1.28)
for i in range(2): G(2,'wipe',i*900);ln(s,.8+i*4.05+.7,3.95,.8+(i+1)*4.05,3.95,'C99A35',2.5)
for i,(a,b) in enumerate((('主宰の実例を 見る',('紹介動画と ホームページの大枠を','AIで 30分あまりで 作りました')),('全員が 手を動かす',('本業にαを足した案を作り','近くの席と見せ合います')),('一つ 決めて帰る',('AIを 自分の仕事へつなげる','明日の一歩を決めます')))):
    G(1 if i==0 else 2,'rise',0 if i==0 else (i-1)*900+350)
    x=.8+i*4.05;o=sh(s,M.OVAL,x,3.6,.7,.7,grad=('F2D07A','B98A28',45),line='FFFFFF',lw=2.5);put(o.text_frame,[[(str(i+1),22,W,True)]],A.CENTER,1.0);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False
    tx(s,x,4.45,3.95,1.4,[[(a,24,INK,True,MIN)]]+[[(q,16,INK)] for q in b],sp=1.25)
G();o=sh(s,M.ROUNDED_RECTANGLE,8.95,.5,3.6,2.25,grad=('FFFFFF','FBEFC9',60),line='E0B856',lw=1,name='第1回の日程');o.adjustments[0]=.07
tx(s,9.15,.58,3.25,2.1,[[('第1回　2027年',15,DEEP,True)],[('1.26',40,DEEP,True,MIN),(' 火曜 19時から',18,INK,True)],[('会場 先着20名 と オンライン',15,INK,True)],[('登壇 竹田 陽一',15,INK,True),('　CLOUD EDGE 代表',12,INK)]],an=V.MIDDLE,sp=1.2,name='第1回のご案内')
# 8
s=slide(8,[[('SANDBOX SESSION',48,GOLD,True,EN)]],'【約40秒】PLAYの先にあるのが SANDBOX SESSION です。見つけたアイディアを 実際のビジネスの実行につなげる場です。いきなりは申し込めません。PLAYに参加した方の中から ご案内します。だから まずPLAYに来てください とつなげます。',(.8,.8,9.7,1.0))
tx(s,.8,1.85,8,1.3,[[('アイディアを ビジネスの 実行へ',34,W,True,MIN)],[('AIの実装を始めた経営者同士が 本気で議論する場',18,'DDF3F1')]],sp=1.3)
pic(s,'../lab/img/pair.png',10.75,.75,h=3.3,alt='2人の経営者のイラスト')
G(1,'wipe');ln(s,.95,4.2,12.75,4.2,GOLD,2.25)
for i,(a,b) in enumerate((('案を 持ち寄る',('PLAYで見つけた案を','途中のまま出す')),('本気で 議論する',('違う業種の経営者が','意見を出し合う')),('自分の会社で 試す',('小さく始めて','結果を仲間に話す')),('ピッチで 発表する',('投資家から 出資を募る','舞台も これからつくる')))):
    G(1,'rise',250+i*600);x=.8+i*3.05;sh(s,M.OVAL,x,4.05,.3,.3,grad=('FBEBB4','C99A35',45));tx(s,x,4.5,2.9,1.3,[[(a,22,'F6E2A4',True,MIN)]]+[[(q,16,W)] for q in b],sp=1.25)
G(2,'pop');o=sh(s,M.ROUNDED_RECTANGLE,.8,6.05,5.6,.5,grad=('0A8F92','05525A',0),line=GOLD,lw=1.5);o.adjustments[0]=.2;put(o.text_frame,[[('PLAYに参加した方の中から ご案内します',17,'F6E2A4',True)]],A.CENTER,1.0);o.text_frame.vertical_anchor=V.MIDDLE
# 9
s=slide(9,[[T('一人で 考えるのは ここまで',INK,42)],[T('まずは 遊びに来てください',DEEP,42)]],'【約30秒】「こんな方に来てほしいんです」と3つを読み 目の前の方がどれに近いかを聞きます。その場でQRコードを読み取ってもらい 申し込みまで一緒に進めてください。紹介者の欄に ご自分の名前を書いてもらうのを忘れずに。',(.8,.7,8.6,1.7))
for i,a in enumerate(('AIを まだ ほとんど使っていない方','学んだけれど 仕事に 役立てていない方','このままだと AI化に 置いていかれそうな方')):
    G(1,'rise',i*600);y=2.75+i*.68;o=sh(s,M.OVAL,.8,y+.02,.4,.4,grad=('0AABA8','05616A',45));put(o.text_frame,[[('✓',15,W,True)]],A.CENTER,1.0);o.text_frame.vertical_anchor=V.MIDDLE;o.text_frame.word_wrap=False;tx(s,1.4,y,6.5,.45,[[(a,21,INK,True)]],an=V.MIDDLE)
G();pic(s,'../lab/img/team.png',1.0,4.85,h=1.95,alt='6人の経営者のイラスト')
G(2,'pop');o=sh(s,M.ROUNDED_RECTANGLE,8.6,2.5,3.9,3.85,grad=('FFFFFF','F3FBFA',90),line='E0B856',lw=1);o.adjustments[0]=.06
G(2,'pop',250);pic(s,'a/qr.png',9.4,2.65,h=2.3,alt='申し込みページのQRコード');tx(s,8.7,5.02,3.7,1.25,[[('SANDBOX PLAY',24,DEEP,True,EN)],[('参加無料　お申し込みはこちら',15,INK,True)],[('cloud-edge.tokyo/lab',14,SUB)]],A.CENTER,sp=1.2)
NOTES=['映したまま「経営者のための AI実装ラボ」を読む\n今日ご紹介するのは SANDBOX LAB という、経営者のためのAI実装ラボです。想像の外を、マーケティングのアイディアに変えて、自分の仕事に入れていきます。AIの使い方を教える会ではありません。\n▶クリック1（光の軌道に 4つの種が灯る）\n好きなこと、昔の熱中、育った土地、人とのご縁。仕事とは関係ないと思っていたものから、まだ誰も見たことのないアイディアを生み出します。', '▶クリック1（動画 → 話 → 触ってみた が順に出る）\n「AIの動画は見た。話も聞いた。少し触ってもみた。心当たりはありませんか」と問いかける。\n▶クリック2（点線と ？ が出る）\n売上や成果までは つながっていない、という方が多いです。ここで相手の話を一つ聞く。\n▶クリック3（結論が出る）\n足りないのは知識ではなく、自分の仕事のどこに入れるかというアイディアです。', '▶クリック1（会計士×AI が6つ並ぶ）\n会計士がAIで仕事を速くすると、隣の会計士も同じAIで同じことを始めます。同じサービスの競合が増えて、最後は値段で選ばれてしまいます。\n▶クリック2（メインビジネスとAIの円）\nメインビジネスとAI。ここまでは みんな同じです。\n▶クリック3（αの円と 秘めた興味）\nAIに置き換えられないのは、人が持っている熱量です。仕事と関係ないと思っていた興味や経験を、私たちはαと呼びます。「仕事以外で 夢中になったことは何ですか」と聞くと話が広がります。\n▶クリック4（あなただけ）\nこの3つを掛け合わせると、同業者にはまねできない、あなただけの仕事とマーケティングになります。', '会計士の例で、αの使い方を見せます。\n▶クリック1（会計士 × 現代アートへの興味 × AI）\n会計士の仕事に、自分のαである 現代アートへの興味を掛け合わせ、そこにAIを足します。\n▶クリック2（絵が出る）\nすると、お客様から預かった決算書が 一枚のアートに生まれ変わります。\n▶クリック3（2 → 3 → 4 が順に出る）\nその絵を額に入れて届けます。お客様は自宅でその絵を見るたびに「来年はもっと頑張って、もっといい絵を飾れるようになろう」と思います。\n▶クリック4（輪がつながる）\n数字を届ける仕事が、お客様の一年を応援する仕事に変わります。\n※絵は見本です。実際に作るときは、お客様の数字の扱いと 作風の権利を先に確かめます。', '▶クリック1（1人 0通り）\n一人で考えていると、組み合わせはゼロです。\n▶クリック2（10人 45通り）\n二人ずつ話すとして、10人なら45通り。\n▶クリック3（30人 435通り）\n30人なら435通り（人数×(人数−1)÷2）。ここで少し間を置く。\n▶クリック4（みんなのアイディアには 勝てない）\n自分にないアイディアは借りればいい。その代わり、自分のアイディアも貸す。先生と生徒に分かれず、全員が考える側に立ちます。', 'ここが SANDBOX LAB の中心です。さきほどの決算アートの案を、違う業種の経営者同士でディスカッションすると、こうなります。\n▶クリック1（弁護士 → 美容室の経営者 → 飲食店のオーナー が順に出る）\n弁護士が 作風の権利を確かめ、美容室の経営者が お店にも飾りたくなる絵を提案し、飲食店のオーナーが まず自分の決算で試してくれます。\n▶クリック2（ほかの業種の人たち）\nデザイナー、不動産会社の社長、研修講師。業種の違うみんなで話し合うほど、アイディアは磨かれていきます。\n▶クリック3（ピッチプレゼンの帯）\n磨いた案を発表する ピッチプレゼンも行います。\n※やりとりはイメージです。', '最初の入口が SANDBOX PLAY です。サンドボックスとは砂場のこと。起業家が 転んでも立ち上がれる場所、という意味を込めています。だれでも無料で、AIがはじめての方も参加できます。第1回は2027年1月26日 火曜日の19時から、会場とオンラインで開きます。会場は先着20名で、くわしい場所は 申し込んだ方へお知らせします。\n▶クリック1（1 主宰の実例を見る）\nまず主宰の竹田が、自分の会社での実例を見せます。たとえばSANDBOX LABの紹介動画も、ホームページも、竹田がAIを使って、二つ合わせて30分あまりで 大まかな形まで作りました。\n▶クリック2（2 → 3 が順に出る）\n次に全員が手を動かして、本業にαを足した案を作ります。帰るときには、AIを自分の仕事へつなげる一歩が 一つ決まっています。\n※1月26日を過ぎたら、右上の日程を次の回に書き換えてください。', 'PLAYの先にあるのが SANDBOX SESSION です。見つけたアイディアを、実際のビジネスの実行につなげる場です。\n▶クリック1（4つの流れが順に出る）\n案を持ち寄り、違う業種の経営者同士で議論し、自分の会社で試して、結果をまた仲間に話します。その先に、投資家から出資を募るピッチの舞台も、これからつくっていきます。\n▶クリック2（ご案内の枠）\nいきなりは申し込めません。PLAYに参加した方の中からご案内します。だから まずPLAYに来てください、とつなげる。', '▶クリック1（3つが順に出る）\n「こんな方に来てほしいんです」と読み、目の前の方がどれに近いかを聞く。\n▶クリック2（QRコード）\nその場で読み取ってもらい、申し込みまで一緒に進める。ほとんど選ぶだけで、1分ほどです。紹介者の欄に ご自分の名前を書いてもらうのを忘れずに。']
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
