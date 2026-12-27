"""Line art for the low-ink pages."""
from tex import *
from scenes_shape import hw
def low():
    W,H=232,726;out=''
    pat=[('#ffd21f','JOHNNY UTAH'),('#bfe0ea','BODHI'),('#f4b9ae','TYLER'),('#f3ecda','EX-PRESIDENTS')]
    for i,(c,t) in enumerate(pat):
        x0=40+127+i*262;P=[(hw(k/80)*W/2,21+k/80*H) for k in range(81)];d='M'+'L'.join(f'{x0+x:.1f} {y:.1f}' for x,y in P)+'L'+'L'.join(f'{x0-x:.1f} {y:.1f}' for x,y in reversed(P))+'z'
        out+=f'<clipPath id="c{i}"><path d="{d}"/></clipPath><path d="{d}" fill="#fff"/><g clip-path="url(#c{i})"><rect x="{x0-120}" y="0" width="240" height="150" fill="{c}"/><rect x="{x0-120}" y="{668}" width="240" height="90" fill="{c}"/><path d="M{x0-120} 150h240M{x0-120} 668h240" stroke="{INK}" stroke-width="4"/></g><path d="M{x0} 21V170M{x0} 650V747" stroke="{INK}" stroke-width="3"/><path d="{d}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><text x="{x0}" y="409" transform="rotate(-90 {x0} 409)" text-anchor="middle" dominant-baseline="central" font-family="Anton" font-size="{66 if i<3 else 58}" fill="#fff" stroke="{INK}" stroke-width="3">{t}</text>'
    return f'<svg viewBox="0 0 1123 794" width="1123" height="794">{out}</svg>'
if __name__=='__main__':
    with Art() as a:a.shot('li-boards',low(),1123,794,1.6,bg='#fff')
