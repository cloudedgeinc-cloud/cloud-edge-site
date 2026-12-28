from lxml import etree
import json
NS='xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
def apply(p,REG):
    for s in p.slides:
        R=[(o,c,e,d) for o,c,e,d in REG if o.part is s.part and c>0]
        if not R: continue
        n=[2]
        def i(): n[0]+=1; return n[0]
        clicks='';bld=''
        for c in sorted({r[1] for r in R}):
            ef=''
            for k,(o,_,e,d) in enumerate(sorted([r for r in R if r[1]==c],key=lambda r:r[3])):
                sp=o.shape_id;isp=o._element.tag.endswith('}sp');T=f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl>'
                B=lambda dur,a:f'<p:cBhvr additive="base"><p:cTn id="{i()}" dur="{dur}" fill="hold"/>{T}<p:attrNameLst><p:attrName>{a}</p:attrName></p:attrNameLst></p:cBhvr>'
                fx=lambda f,dur:f'<p:animEffect transition="in" filter="{f}"><p:cBhvr><p:cTn id="{i()}" dur="{dur}"/>{T}</p:cBhvr></p:animEffect>'
                mv=lambda a,f,t,dur:f'<p:anim calcmode="lin" valueType="num">{B(dur,a)}<p:tavLst><p:tav tm="0"><p:val><p:strVal val="{f}"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="{t}"/></p:val></p:tav></p:tavLst></p:anim>'
                idp=i();vis=f'<p:set><p:cBhvr><p:cTn id="{i()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>{T}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
                pid,sub,body={'fade':(10,0,lambda:fx('fade',500)),'wipe':(22,8,lambda:fx('wipe(left)',600)),
                  'pop':(53,0,lambda:mv('ppt_w','0','#ppt_w',450)+mv('ppt_h','0','#ppt_h',450)+fx('fade',450)),
                  'rise':(42,0,lambda:fx('fade',600)+mv('ppt_x','#ppt_x','#ppt_x',600)+mv('ppt_y','#ppt_y+.06','#ppt_y',600))}[e]
                g=' grpId="0"' if isp else ''
                ef+=f'<p:par><p:cTn id="{idp}" presetID="{pid}" presetClass="entr" presetSubtype="{sub}" fill="hold"{g} nodeType="{"clickEffect" if k==0 else "withEffect"}"><p:stCondLst><p:cond delay="{d}"/></p:stCondLst><p:childTnLst>{vis}{body()}</p:childTnLst></p:cTn></p:par>'
                if isp:
                    filled=o._element.nvSpPr.cNvSpPr.get('txBox')!='1'
                    bld+=f'<p:bldP spid="{sp}" grpId="0"'+(' animBg="1"' if filled else '')+'/>'
            clicks+=f'<p:par><p:cTn id="{i()}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{i()}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{ef}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        cnd=lambda ev:f'<p:cond evt="{ev}" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>'
        x=f'<p:timing {NS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{clicks}</p:childTnLst></p:cTn><p:prevCondLst>{cnd("onPrev")}</p:prevCondLst><p:nextCondLst>{cnd("onNext")}</p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'+(f'<p:bldLst>{bld}</p:bldLst>' if bld else '')+'</p:timing>'
        t=etree.fromstring(x)
        # id は文書順に振り直す
        for k,e in enumerate(t.iter('{http://schemas.openxmlformats.org/presentationml/2006/main}cTn'),1): e.set('id',str(k))
        s._element.append(t)
def stages(REG):
    d={}
    for o,c,e,t in REG: d.setdefault(str(o.part.partname),{})[o.shape_id]=[c,e,t]
    json.dump(d,open('steps.json','w'))
