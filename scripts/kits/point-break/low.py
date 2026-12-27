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
def suit():
    """the shirtfront as line art, on the same outline as the rendered one"""
    st=f'fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    side='<path d="M-118-316C-190-296-262-268-302-228S-332-160-330-120C-326-20-318 60-322 220L-332 392Q-170 412 0 411"/><path d="M-108-318L-150-306Q-180-250-190-196L-172-178L-252-196Q-236-60-112 130L0 216L-98-150Q-116-240-108-318z" fill="#e9e9ea"/><path d="M-4-240L-66-178L-116-262L-108-318"/>'
    pl=''.join(f'<path d="M{x}-206V{y}" stroke-width="2"/>' for a,y in((24,100),(42,30),(60,-32),(78,-92)) for x in(a,-a))
    return f'<svg viewBox="-357 -376 714 800" width="714" height="800"><g {st}>{side}<g transform="scale(-1 1)">{side}</g>{pl}<path d="M0 216V411"/><path d="M0-240C-30-262-60-282-92-284Q-82-240-92-196C-60-198-30-218 0-240C30-262 60-282 92-284Q82-240 92-196C60-198 30-218 0-240z" fill="{INK}"/><path d="M204 8L308-1V21L204 30z" fill="#fff"/><path d="M214 6L230-22L246-1L254-32L272-2L282-22L298-2" fill="#ffd9b8" stroke-width="4"/></g>'+''.join(f'<circle cy="{y}" r="8" fill="{INK}"/>' for y in(-150,-62,26,114))+f'<circle cx="14" cy="262" r="15" fill="{INK}"/>'+''.join(f'<circle cx="{x}" cy="-250" r="9" fill="#fff" stroke="{INK}" stroke-width="4"/>' for x in(-236,236))+'</svg>'
if __name__=='__main__':
    with Art() as a:a.shot('li-boards',low(),1123,794,1.6,bg='#fff');a.shot('li-tux',suit(),714,800,2,bg='#fff')
