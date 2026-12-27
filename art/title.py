"""Draws the page title (BALLADEKAT with DRAFT under it) into site/index.html. Run from art/."""
import re
A,L="M6 84L30 8L56 82M16 58L48 54","M14 8L10 80L46 74"
D,T="M12 10L16 82L50 52L42 24L12 12","M4 16L56 10M30 14L27 84"
P={'B':"M12 10L14 82M12 12L42 22L16 44L48 62L14 80",'A':A,'L':L,'D':D,'T':T,
   'E':"M46 12L14 10L10 80L48 78M12 44L40 42",'K':"M12 8L14 84M46 10L14 48L50 82",
   'R':"M14 84L12 10L46 26L14 48L50 82",'F':"M12 84L14 10L48 12M13 46L40 43"}
# The box and the DRAFT row are centred on the ink of BALLADEKAT (x = 331).
X=[22,84,150,202,254,320,384,444,506,572]; TILT=[-3,2,-2,3,-2,2,-3,2,-2,3]
def row(word,xs,y,s): return ''.join(f'<path transform="translate({x} {y+(i%2)*4*s:g}) scale({s}) rotate({TILT[i]} 30 45)" d="{P[c]}"/>' for i,(c,x) in enumerate(zip(word,xs)))
g=row('BALLADEKAT',X,14,1)+row('DRAFT',[232.8+i*40 for i in range(5)],122,.56)
layer=lambda c,w:f'<g stroke="{c}" stroke-width="{w}">{g}</g>'
svg=('<svg viewBox="16 8 630 173" role="img" aria-label="BALLADEKAT DRAFT" fill="none" stroke-linecap="round" stroke-linejoin="round">'
     +layer('#1d4256',20)+layer('#7fcbdc',11)+'</svg>')
p='../site/index.html';s=open(p).read()
s,n=re.subn(r'<h1>.*?</h1>',lambda m:'<h1>'+svg+'</h1>',s,flags=re.S);assert n==1
open(p,'w').write(s)
