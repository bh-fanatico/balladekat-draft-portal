# Shared parts for the team icons: head only, thin dark line, big round eyes, no background.
# Each icon is drawn in its own pixel coordinates.
# The box is the head's own edges plus 16% of its height on every side, so nothing is cut off when it sways.
# index.html pulls that margin back in with .hd.
import re
K='#2a2320'
T=dict(stroke=K,stroke_width=6,stroke_linejoin='round',stroke_linecap='round')
def p(d,**k): return f'<path d="{d}" '+' '.join(f'{a.replace("_","-")}="{v}"' for a,v in k.items())+'/>'
def line(d,c=K,w=5,**k): return p(d,fill='none',stroke=c,stroke_width=w,stroke_linecap='round',stroke_linejoin='round',**k)
def star(x,y,s=1): return f'<g class="l"><path transform="translate({x} {y}) scale({s})" d="M-9 -3L8 4M-6 8L6 -8M-1 -10L1 10M-9 4L9 -3" stroke="{K}" stroke-width="5" stroke-linecap="round"/></g>'
def eye(x,y,rx,ry,px,py,s=1): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{K}" stroke-width="6"/>'+star(px,py,s)
def twinkle(*e):
    "A star in each eye, for first place (icon.svg#win)."
    return '<g class="tw">'+''.join(f'<g transform="translate({x+34} {y-42}) scale(.8)"><path class="t{i}" d="M0-92Q12-12 92 0Q12 12 0 92Q-12 12-92 0Q-12-12 0-92Z" fill="#fff" stroke="{K}" stroke-width="7" stroke-linejoin="round"/></g>' for i,(x,y) in enumerate((e[:2],e[2:])))+'</g>'
def moods(x,y,w):
    "Two spare mouths, w wide to each side: a grin (icon.svg#glad) and a sulk (icon.svg#sur)."
    q=lambda d:re.sub(r'(-?[\d.]+),(-?[\d.]+)',lambda m:f'{x+float(m[1])*w:.0f} {y+float(m[2])*w:.0f}',d)
    glad=p(q('M-1,-.2Q0,.22 1,-.2Q.82,.86 0,.86Q-.82,.86 -1,-.2Z'),fill='#7c2b31',**T)+p(q('M-.4,.7Q0,.4 .4,.7Q.2,.84 0,.84Q-.2,.84 -.4,.7Z'),fill='#d9777a')+p(q('M-.93,-.1Q0,.28 .93,-.1Q.88,.12 .78,.22Q0,.5 -.78,.22Q-.88,.12 -.93,-.1Z'),fill='#fffdf4',stroke=K,stroke_width=4)+line(q('M-1.14,-.14Q-1.04,-.3 -.92,-.26M1.14,-.14Q1.04,-.3 .92,-.26'),K,6)
    sur=p(q('M-.8,.42Q-.5,-.2 0,-.2Q.5,-.2 .8,.42Q.4,.16 0,.16Q-.4,.16 -.8,.42Z'),fill='#c9776f',**T)+line(q('M-.9,.52Q-.86,.38 -.74,.36M.9,.52Q.86,.38 .74,.36M-.3,.5Q0,.36 .3,.5'),K,5)
    return f'<g class="glad">{glad}</g><g class="sur">{sur}</g>'
def save(id,box,pivot,body,css='',keys=''):
    style=f'''<style>.h{{transform-origin:{pivot};animation:s 5s ease-in-out infinite}}.l{{transform-box:fill-box;transform-origin:50% 50%;animation:b 5s infinite}}{css}
#still:target *{{animation:none}} /* icon.svg#still holds it still */
/* #win has a glint in the eyes */ .tw{{display:none}}#win:target .tw{{display:inline}}.tw path{{transform:scale(0);animation:tw 5s ease-in-out infinite}}.tw .t1{{animation-delay:.25s}}@keyframes tw{{0%,8%,30%,100%{{transform:scale(0) rotate(-40deg)}}15%{{transform:scale(1) rotate(0)}}22%{{transform:scale(.55) rotate(25deg)}}}}@media(prefers-reduced-motion:reduce){{.tw path{{transform:scale(.7)}}}}
/* #glad and #sur swap the mouth */ .glad,.sur,#glad:target .mo,#sur:target .mo{{display:none}}#glad:target .glad,#sur:target .sur{{display:inline}}#glad:target *,#sur:target *{{animation:none}}#glad:target .l{{translate:0 -8px}}#sur:target .l{{translate:0 16px}}#sur:target .lid{{translate:0 14px}}
/* icon.svg#up looks upwards: face parts, pupils and eyelids move up */
#up:target .f{{transform:translateY(-34px)}}#up:target .l{{translate:0 -28px}}#up:target .lid{{translate:0 -44px}}
@keyframes s{{0%,55%,100%{{transform:rotate(0)}}65%{{transform:rotate(-6deg)}}75%{{transform:rotate(3deg)}}85%{{transform:rotate(-2deg)}}}}@keyframes b{{0%,40%,44%,100%{{transform:scaleY(1)}}42%{{transform:scaleY(.08)}}}}{keys}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'''
    open(f'../site/icons/{id}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" id="still" viewBox="{box}">{style}<g id="win"><g id="glad"><g id="sur"><g class="h" id="up">{body}</g></g></g></g></svg>')

class Scaled:
    "Same parts for a small drawing: scales its coordinates up so the line weight stays the same."
    def __init__(self,f): self.f=f
    def q(self,d): return re.sub(r'-?\d+(\.\d+)?',lambda m:f'{float(m[0])*self.f:.0f}',d)
    def p(self,d,**k): return p(self.q(d),**k)
    def line(self,d,c=K,w=5): return line(self.q(d),c,w)
    def eye(self,x,y,rx,ry,px,py,l,r,skin):
        "Eye with an upper lid from height l (left) to r (right)."
        x,y,px,py,l,r=[v*self.f for v in (x,y,px,py,l,r)]; i=f'c{x:.0f}'
        e=f'cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"'
        return eye(x,y,rx,ry,px,py,1.2)+f'<clipPath id="{i}"><ellipse {e}/></clipPath><g clip-path="url(#{i})"><g class="lid"><path d="M{x-rx-20} {y-ry-90}H{x+rx+20}V{r}L{x-rx-20} {l}Z" fill="{skin}" stroke="{K}" stroke-width="6"/></g></g><ellipse {e} fill="none" stroke="{K}" stroke-width="6"/>'
LID=('.lid{animation:n 5s infinite}','@keyframes n{0%,40%,46%,100%{transform:translateY(0)}43%{transform:translateY(90px)}}')
