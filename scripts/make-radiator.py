"""Radiator figures for the article on radiators. Run from the project root: python3 scripts/make-radiator.py
Outline after factory drawing "Radiateur Grand Prix 1926, Miramas" (mm): width 350, 320 at the bottom, height 545."""
import math
src=open('scripts/make-graphics.py').read()
exec(src[:src.index('def crown')])          # text(), colours
INK,BLUE,SOFT,PALE,LINE='#15191C','#2F6690','#48535B','#DCE6EC','#B9C3C9'
def outline(ox,oy,k):
    """Closed path, centre line at ox, bottom edge at oy, k px per mm."""
    H,Hs,Rs,W=545,300,300,350; cx=W/2-Rs; d=H-Hs
    Rt=(cx*cx+d*d-Rs*Rs)/(2*d-2*Rs); a=math.atan2(H-Rt-Hs,-cx)
    r=[(160,0),(164,.8),(166.8,3.6),(168,8),(170,50),(172.5,100),(174.2,150),(175,220),(175,300)]
    r+=[(cx+Rs*math.cos(a*t/12),Hs+Rs*math.sin(a*t/12)) for t in range(1,13)]
    b=math.pi/2
    r+=[(Rt*math.cos(a+(b-a)*t/12),H-Rt+Rt*math.sin(a+(b-a)*t/12)) for t in range(1,13)]
    p=r+[(-x,y) for x,y in r[::-1]]
    return 'M'+'L'.join(f'{ox+x*k:.1f} {oy-y*k:.1f}' for x,y in p)+'Z'
def egg(cx,cy,rx,top,bot): # narrow end up
    c=.5523
    return (f'M{cx-rx} {cy}C{cx-rx} {cy-top*c:.1f} {cx-rx*c*.92:.1f} {cy-top} {cx} {cy-top}S{cx+rx} {cy-top*c:.1f} {cx+rx} {cy}'
            f'S{cx+rx*c:.1f} {cy+bot} {cx} {cy+bot}S{cx-rx} {cy+bot*c:.1f} {cx-rx} {cy}Z')
def arrow(x1,y1,x2,y2):
    dx,dy=x2-x1,y2-y1;L=math.hypot(dx,dy);u,v=dx/L*11,dy/L*11
    h=lambda x,y,s:f'M{x} {y}l{s*u-v*.36:.1f} {s*v+u*.36:.1f}l{v*.72:.1f} {-u*.72:.1f}Z'
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{SOFT}" stroke-width="1.6"/><path d="{h(x1,y1,1)}{h(x2,y2,-1)}" fill="{SOFT}"/>'
def doc(w,h,b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#fff"/>{b}</svg>'
# 1: the egg and the cut
e=egg(0,0,118,190,165)
def at(x,b): return f'<g transform="translate({x} 235)">{b}</g>'
cut='<clipPath id="c"><rect x="-200" y="-200" width="400" height="290"/></clipPath>'
fig=at(300,f'<path d="{e}" fill="{PALE}" stroke="{INK}" stroke-width="6"/>')
fig+=at(860,f'{cut}<path d="{e}" fill="none" stroke="{LINE}" stroke-width="3" stroke-dasharray="9 8"/><g clip-path="url(#c)"><path d="{e}" fill="{PALE}" stroke="{INK}" stroke-width="6"/></g><path d="M-99 90H99" stroke="{INK}" stroke-width="6" stroke-linecap="square"/>')
fig+=text('Until 1924: the egg',300,460,26,INK,500,anchor='middle')+text('Type 35: the egg, cut off below',860,460,26,INK,500,anchor='middle')
open('public/figures/radiator-egg.svg','w').write(doc(1160,500,fig))
# 2: the Miramas outline
k=.92;ox,oy=520,585
o=outline(ox,oy,k);yt=oy-545*k;yw=oy-260*k
b=f'<path d="{o}" fill="{PALE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b+=f'<path d="M{ox-175*k} {yw}V{oy}M{ox+175*k} {yw}V{oy}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 6"/>'
b+=arrow(ox-175*k+4,yw,ox+175*k-4,yw)+text('350',ox,yw-12,27,INK,500,anchor='middle')
b+=arrow(ox-160*k,oy+28,ox+160*k,oy+28)+text('320',ox,oy+62,27,INK,500,anchor='middle')
b+=arrow(ox+250,yt,ox+250,oy)+text('545',ox+268,(yt+oy)/2+9,27,INK,500)
b+=f'<path d="M{ox+15} {yt}H{ox+262}M{ox+165} {oy}H{ox+262}" stroke="{LINE}" stroke-width="1.5"/>'
b+=text('Dashed: truly parallel sides',ox-175*k-24,oy-60,22,BLUE,500,anchor='end')
open('public/figures/radiator-miramas.svg','w').write(doc(940,680,b))
