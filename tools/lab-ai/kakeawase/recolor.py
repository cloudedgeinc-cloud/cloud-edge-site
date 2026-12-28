import re,colorsys
def mk(T,sat=1.0,li=1.0):
    def f(r,g,b):
        h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255)
        if not(150<=h*360<=205 and s>.12):return r,g,b
        # 元の色みの差は残したまま 中心だけ移す
        H=(T+(h*360-180)*.6)%360
        l2=l*li if l<.6 else l
        return tuple(round(x*255) for x in colorsys.hls_to_rgb(H/360,min(1,l2),min(1,s*sat)))
    return f
def css(t,f):
    def hx(m):
        v=m.group(1);v=''.join(c*2 for c in v) if len(v)==3 else v
        return '#%02X%02X%02X'%f(*[int(v[i:i+2],16) for i in(0,2,4)])
    t=re.sub(r'#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})(?![0-9A-Za-z_-])',hx,t)
    return re.sub(r'rgba\((\d+),(\d+),(\d+),',lambda m:'rgba(%d,%d,%d,'%f(*map(int,m.groups())),t)
