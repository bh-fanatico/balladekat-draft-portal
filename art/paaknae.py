# PåKnæForGabriel. The first icon; it keeps its own style block instead of save() in common.py.
CSS='''<style>.h{transform-origin:445px 700px;animation:s 5s ease-in-out infinite}.l{transform-box:fill-box;transform-origin:50% 50%;animation:b 5s infinite}.r{transform-origin:622px 575px;animation:w 5s ease-in-out infinite}
@keyframes s{0%,55%,100%{transform:rotate(0)}65%{transform:rotate(-6deg)}75%{transform:rotate(3deg)}85%{transform:rotate(-2deg)}}@keyframes b{0%,40%,44%,100%{transform:scaleY(1)}42%{transform:scaleY(.08)}}@keyframes w{0%,58%,100%{transform:rotate(0)}68%{transform:rotate(24deg)}78%{transform:rotate(-20deg)}88%{transform:rotate(8deg)}}
@media(prefers-reduced-motion:reduce){.h,.l,.r{animation:none}}</style>'''
FACE='M283 330C268 420 268 500 276 560C284 625 318 678 362 708C400 734 450 744 492 728C548 706 592 650 612 590C632 530 646 440 642 340C620 230 560 200 450 200C350 200 300 240 283 330Z'
EARL='M284 398C262 372 226 376 222 420C220 462 232 520 252 536C268 548 280 538 282 520Z'
EARR='M636 480C652 460 672 466 667 502C662 545 646 590 628 600C616 604 608 594 610 580Z'
BACK='M262 420C232 400 232 300 240 240C262 170 330 110 400 104C430 102 446 112 456 128C470 96 500 80 540 88C620 100 700 180 716 250C730 320 722 400 706 420C690 450 668 470 644 474L620 380L300 380Z'
# left and right curtains, parted at (456,128)
HL='M456 126C440 100 392 96 340 120C286 146 246 200 238 250C232 310 234 370 242 396C252 410 268 414 280 408C288 370 296 320 322 276C344 238 384 222 420 216C446 208 460 170 456 126Z'
HR='M456 126C466 94 506 76 556 92C622 112 690 176 710 240C726 296 724 366 716 402C704 408 700 420 690 438C678 458 660 470 644 472C638 440 652 400 646 352C640 306 612 268 566 246C520 226 470 220 462 190C458 170 456 150 456 126Z'
def svg(b,extra=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="150 60 640 700">{CSS}{extra}<g class="h">{b}</g></svg>'
def p(d,**k): return f'<path d="{d}" '+' '.join(f'{a.replace("_","-")}="{v}"' for a,v in k.items())+'/>'
def line(d,c,w,**k): return p(d,fill='none',stroke=c,stroke_width=w,stroke_linecap='round',stroke_linejoin='round',**k)

# C: wobbly adult sci-fi cartoon feel: thin line, pale skin, bulging eyes, scribbled pupils
K='#2a2320';T=dict(stroke=K,stroke_width=6,stroke_linejoin='round',stroke_linecap='round')
star=lambda x,y:f'<g class="l"><path d="M{x-9} {y-3}L{x+8} {y+4}M{x-6} {y+8}L{x+6} {y-8}M{x-1} {y-10}L{x+1} {y+10}M{x-9} {y+4}L{x+9} {y-3}" stroke="{K}" stroke-width="5" stroke-linecap="round"/></g>'
FC='M290 330C274 420 272 500 284 566C294 640 340 700 394 730C440 752 490 744 528 708C580 660 606 600 620 540C636 470 646 410 640 340C616 236 560 200 450 200C350 200 304 240 290 330Z'
import re
def twinkle(*e):
    "A star in each eye, for first place (icon.svg#win)."
    return '<g class="tw">'+''.join(f'<g transform="translate({x+34} {y-42}) scale(.8)"><path class="t{i}" d="M0-92Q12-12 92 0Q12 12 0 92Q-12 12-92 0Q-12-12 0-92Z" fill="#fff" stroke="{K}" stroke-width="7" stroke-linejoin="round"/></g>' for i,(x,y) in enumerate((e[:2],e[2:])))+'</g>'
def moods(x,y,w):
    "Two spare mouths, w wide to each side: a grin (icon.svg#glad) and a sulk (icon.svg#sur)."
    q=lambda d:re.sub(r'(-?[\d.]+),(-?[\d.]+)',lambda m:f'{x+float(m[1])*w:.0f} {y+float(m[2])*w:.0f}',d)
    glad=p(q('M-1,-.2Q0,.22 1,-.2Q.82,.86 0,.86Q-.82,.86 -1,-.2Z'),fill='#7c2b31',**T)+p(q('M-.4,.7Q0,.4 .4,.7Q.2,.84 0,.84Q-.2,.84 -.4,.7Z'),fill='#d9777a')+p(q('M-.93,-.1Q0,.28 .93,-.1Q.88,.12 .78,.22Q0,.5 -.78,.22Q-.88,.12 -.93,-.1Z'),fill='#fffdf4',stroke=K,stroke_width=4)+line(q('M-1.14,-.14Q-1.04,-.3 -.92,-.26M1.14,-.14Q1.04,-.3 .92,-.26'),K,6)
    sur=p(q('M-.8,.42Q-.5,-.2 0,-.2Q.5,-.2 .8,.42Q.4,.16 0,.16Q-.4,.16 -.8,.42Z'),fill='#c9776f',**T)+line(q('M-.9,.52Q-.86,.38 -.74,.36M.9,.52Q.86,.38 .74,.36M-.3,.5Q0,.36 .3,.5'),K,5)
    return f'<g class="glad">{glad}</g><g class="sur">{sur}</g>'
C=(p(BACK,fill='#a08050',**T)+p(EARL,fill='#eebfa0',**T)+line('M262 426C244 418 242 446 256 470',K,5)+p(EARR,fill='#eebfa0',**T)+line('M650 498C650 516 642 532 634 546',K,5)
+p(FC,fill='#f2c8aa',**T)
+p('M456 126C436 96 388 90 336 116C300 130 270 160 258 186L240 184L246 212C234 240 226 262 236 290L222 306L238 326C232 356 236 384 246 400C258 412 270 412 282 404C286 360 300 316 326 278C348 240 384 226 420 216C446 208 460 170 456 126Z',fill='#c2a06a',**T)
+p('M456 126C466 90 510 70 562 90C612 104 650 136 676 168L694 164L696 196C712 222 720 252 718 284L734 300L720 326C726 356 722 384 712 404L718 424L692 432C680 456 662 470 644 472C638 440 652 400 646 352C640 306 612 268 566 246C520 226 470 220 462 190C458 170 456 150 456 126Z',fill='#c2a06a',**T)
+line('M426 138C376 150 320 190 296 260M410 176C376 186 346 204 328 230M492 122C566 130 634 184 662 268M510 164C570 180 620 210 646 262M690 300C696 340 690 380 676 412',K,4.5)
+'<g class="f">'+f'<ellipse cx="380" cy="426" rx="60" ry="57" fill="#fff" stroke="{K}" stroke-width="6"/><ellipse cx="542" cy="444" rx="59" ry="56" fill="#fff" stroke="{K}" stroke-width="6"/>'+star(392,430)+star(546,448)
+line('M338 494Q376 508 414 490M508 508Q546 518 584 502','#c98f72',5)
+line('M324 356C352 338 398 338 430 358M506 370C544 352 594 366 616 390','#86663a',15)
+line('M462 478C446 504 436 526 446 538C458 548 478 546 490 540',K,6)
+'<g class="mo">'+p('M352 584C392 596 420 592 450 602C480 608 510 606 536 596C530 640 500 668 450 670C400 668 362 634 352 584Z',fill='#6e2a30',**T)
+p('M360 588C392 598 420 595 450 605C480 611 508 609 530 601C522 622 490 628 446 626C400 622 370 610 360 588Z',fill='#fffdf4',stroke=K,stroke_width=4)
+line('M392 598L395 617M422 598L423 624M452 606V626M482 609L480 625M508 607L504 619',K,3)+p('M406 654Q448 632 494 654Q474 668 450 668Q424 668 406 654Z',fill='#d9777a')
+line('M340 574Q344 588 356 588M530 598Q542 598 546 586',K,6)+line('M426 706Q444 712 462 706',K,5)+'</g>'+moods(445,618,88)
+'<circle cx="312" cy="604" r="4" fill="#2a2320"/><g class="r"><circle cx="620" cy="598" r="15" fill="none" stroke="#2a2320" stroke-width="12"/><circle cx="620" cy="598" r="15" fill="none" stroke="#e6cf8c" stroke-width="4.500"/></g>')
C+='</g>'+twinkle(380,426,542,444)
UP='<style>.tw{display:none}#win:target .tw{display:inline}.tw path{transform:scale(0);animation:tw 5s ease-in-out infinite}.tw .t1{animation-delay:.25s}@keyframes tw{0%,8%,30%,100%{transform:scale(0) rotate(-40deg)}15%{transform:scale(1) rotate(0)}22%{transform:scale(.55) rotate(25deg)}}@media(prefers-reduced-motion:reduce){.tw path{transform:scale(.7)}}.glad,.sur,#glad:target .mo,#sur:target .mo{display:none}#glad:target .glad,#sur:target .sur{display:inline}#glad:target *,#sur:target *{animation:none}#glad:target .l{translate:0 -8px}#sur:target .l{translate:0 16px}#sur:target .lid{translate:0 14px}#still:target *{animation:none}#up:target .f{transform:translateY(-34px)}#up:target .l{translate:0 -28px}#up:target .lid{translate:0 -44px}</style>'
open('../site/icons/7.svg','w').write(svg(C,UP).replace('<g class="h">','<g id="win"><g id="glad"><g id="sur"><g class="h" id="up">').replace('</g></svg>','</g></g></g></g></svg>').replace('viewBox="150 60 640 700"','id="still" viewBox="111 -28 733 881"'))
