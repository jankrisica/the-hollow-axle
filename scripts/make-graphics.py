"""Draws the logo files and the article figures. Run: python3 scripts/make-graphics.py
Text is converted to outlines, so the SVG files need no font. Dimensions in mm."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import math
F='node_modules/@fontsource-variable/jost/files/jost-latin-wght-normal.woff2'
cache={}
def text(s,x,y,size,fill,wght=400,track=0,anchor='start'):
    if wght not in cache: cache[wght]=instantiateVariableFont(TTFont(F),{'wght':wght})
    f=cache[wght];gs=f.getGlyphSet();cm=f.getBestCmap();k=size/f['head'].unitsPerEm
    w=sum(gs[cm[ord(c)]].width*k+track for c in s)-track
    x-={'start':0,'middle':w/2,'end':w}[anchor];out=''
    for c in s:
        g=gs[cm[ord(c)]];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));g.draw(TransformPen(p,(k,0,0,-k,x,y)));out+=p.getCommands();x+=g.width*k+track
    return f'<path fill="{fill}" d="{out}"/>'
INK,BG,BL,SKY='#15191C','#EEF0EF','#2F6690','#9CC4E0'
CL="M-588 -58 L-485 -58 C-400 -58 -330 0 -235 0 L235 0 C330 0 400 -58 485 -58 L588 -58"
BORE="M-545 -58 L-485 -58 C-400 -58 -330 0 -235 0 L235 0 C330 0 400 -58 485 -58 L545 -58"
def crown(cx,cy,k=1):
    p=[('M',-25,-35),('Q',0,-39,25,-35),('Q',31,-34,32,-28),('Q',36,0,32,28),('Q',31,34,25,35),('Q',0,39,-25,35),('Q',-31,34,-32,28),('Q',-36,0,-32,-28),('Q',-31,-34,-25,-35)]
    return ' '.join(a[0]+' '.join(f'{(cx if i%2==0 else cy)+v*k:g}' for i,v in enumerate(a[1:])) for a in p)+'Z'
def window(cx,cy,k=1): return f'M{cx-20.5*k:g} {cy-23.5*k:g}h{41*k:g}v{47*k:g}h{-41*k:g}Z'
def silhouette(ink):
    s=f'<path d="{CL}" stroke="{ink}" stroke-width="36" fill="none"/>'
    for k in(1,-1):
        p=lambda *a:' '.join(f'{k*x} {y}' for x,y in a)
        s+=f'<path fill="{ink}" d="M{p((-286,-50))} Q{p((-280,-16),(-228,-17))} L{p((-228,4))} L{p((-296,-6))}Z"/><rect x="{k*585-15}" y="-82" width="30" height="48" rx="3" fill="{ink}"/>'
    return s
def logo(ink):
    m='<defs><mask id="w" maskUnits="userSpaceOnUse" x="-610" y="-90" width="1220" height="124"><rect x="-610" y="-90" width="1220" height="124" fill="#fff"/>'+''.join(f'<path d="{window(x,-41)}" fill="#000"/>' for x in(-316,316))+'</mask></defs>'
    seats=''.join(f'<path d="{crown(x,-41)}" fill="{ink}"/>' for x in(-316,316))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-610 -90 1220 124" width="1220" height="124"><title>The Hollow Axle</title>{m}<g mask="url(#w)">{silhouette(ink)}{seats}</g>{text("THE HOLLOW AXLE",0,-34,49,ink,400,6,"middle")}</svg>'
def full(ink,acc):
    b=logo(ink).replace('viewBox="-610 -90 1220 124" width="1220" height="124"','viewBox="-610 -90 1220 200" width="1220" height="200"')
    return b.replace('</svg>',text('PREWAR BUGATTI, TYPE 35 ONWARDS',0,92,36,acc,500,11,'middle')+'</svg>')
def seat(cx,cy,k,ink,wall,uid,hole=True):
    s=f'<path d="{crown(cx,cy,k)}" fill="{ink}"/><clipPath id="{uid}"><path d="{window(cx,cy,k)}"/></clipPath><g clip-path="url(#{uid})"><path d="{window(cx,cy,k)}" fill="{wall}"/>'
    if hole:s+=f'<ellipse cx="{cx}" cy="{cy+23*k}" rx="{13.5*k}" ry="{26*k}" fill="{ink}"/>'
    return s+'</g>'
W=lambda n,s:open('public/'+n,'w').write(s+'\n')
W('logo-dark.svg',logo(BG));W('logo-light.svg',logo(INK))
W('logo-full-dark.svg',full(BG,SKY));W('logo-full-light.svg',full(INK,BL))
W('favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80"><rect width="80" height="80" rx="14" fill="#EEF0EF"/>'+seat(40,40,.98,INK,'#7FB2D6','a')+'</svg>')
# --- figure 1: three steps
d='stroke="#15191C" stroke-width="3" fill="none" stroke-linejoin="round"';dash='stroke="#2F6690" stroke-width="2.500" fill="none" stroke-dasharray="11 7"'.replace('2.500','2.5')
def tilted(x,y,a): return f'<g transform="translate({x} {y}) rotate({a})"><path d="{crown(0,0)}" fill="#fff" {d.replace("fill=" + chr(34) + "none" + chr(34),"")}/></g>'
def step(n,y,label,body): return text(str(n),20,y+12,40,BL,600)+f'<g transform="translate(660 {y})">{body}</g>'+text(label,76,y+82,23,'#48535B',400)
s1=f'<path d="M-580 -37.500h40L-480 -23.500H480L540 -37.500h40v75h-40L480 23.500H-480L-540 37.500h-40Z" {d}/><path d="M-580 -14H580M-580 14H580" {dash}/>'.replace('.500','.5')+tilted(-316,-20,-22)+tilted(316,-20,22)
s2=f'<path d="M-594 -23.500H594v47H-594Z" {d}/><path d="M-520 -14H520Q556 -10 556 0T520 14H-520Q-556 10 -556 0T-520 -14Z" {dash}/>'.replace('.500','.5')+tilted(-316,-20,-22)+tilted(316,-20,22)
s3=f'<g transform="translate(0 30)"><path d="{CL}" stroke="{INK}" stroke-width="47" fill="none"/><path d="M-585 -58 L-485 -58 C-400 -58 -330 0 -235 0 L235 0 C330 0 400 -58 485 -58 L585 -58" stroke="#fff" stroke-width="41" fill="none"/>'
s3+=''.join(f'<path transform="translate(0 {o})" d="{BORE}" {dash}/>' for o in(-14,14))
s3+=''.join(f'<path d="{crown(x,-41)}" fill="#fff" {d.replace(chr(102)+"ill="+chr(34)+"none"+chr(34),"")}/><path d="{window(x,-41)}" fill="{BL}" fill-opacity=".18" {d.replace(chr(102)+"ill="+chr(34)+"none"+chr(34),"")}/>' for x in(-316,316))+'</g>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 580"><rect width="1280" height="580" fill="#fff"/>'
svg+=step(1,95,'Forged straight, bored through, seats tilted',s1)+step(2,285,'Ends forged solid',s2)+step(3,475,'Bent: the middle drops and the seats come upright',s3)+'</svg>'
open('sources-private/axle-steps.svg','w').write(svg) # not on the site until its source is known
# --- figure 2: spring seat, with and without the spring
def arm(cx): # tube behind the seat, 2.6 px per mm
    k=2.6;f=lambda X,Y:(cx+(X+316)*k,175+(Y+41)*k)
    a,b,c,e=[f(*q) for q in((-485,-58),(-400,-58),(-330,0),(-235,0))]
    p=lambda q:f'{q[0]:.0f} {q[1]:.0f}'
    return f'<path d="M{cx-250} {f(0,-58)[1]:.0f}L{p(a)}C{p(b)} {p(c)} {p(e)}L{cx+250} {f(0,0)[1]:.0f}" stroke="#C9D3D8" stroke-width="{47*k:.0f}" fill="none"/>'
def panel(cx,spring,uid,t):
    s=f'<clipPath id="p{uid}"><rect x="{cx-250}" y="0" width="500" height="400"/></clipPath><g clip-path="url(#p{uid})">{arm(cx)}</g><path d="{crown(cx,175,2.6)}" fill="none" stroke="#fff" stroke-width="12"/>'+seat(cx,175,2.6,INK,'#7FB2D6',uid,not spring)
    if spring: s+=f'<path d="{window(cx,175,2.6)}" fill="{INK}"/>'+''.join(f'<rect x="{cx-49}" y="{175-57+i*23.4:.1f}" width="98" height="20" fill="{BL}"/>' for i in range(5))
    return s+text(t,cx,432,26,INK,500,0,'middle')
W('figures/spring-seat.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 470"><rect width="1240" height="470" fill="#fff"/>{panel(330,True,"a","With the spring in")}{panel(910,False,"b","With the spring out: the bore shows")}</svg>')
