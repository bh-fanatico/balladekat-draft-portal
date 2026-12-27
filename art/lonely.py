from common import *
# Cigarette in the corner of the mouth.
S='#e9bd9a';H='#33291f'
def lid(x,y,rx,ry,l,r):
    i=f'c{x}'
    return f'<clipPath id="{i}"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/></clipPath><g clip-path="url(#{i})"><g class="lid"><path d="M{x-rx-20} {y-ry-90}H{x+rx+20}V{r}L{x-rx-20} {l}Z" fill="#dba681" stroke="{K}" stroke-width="6"/></g></g><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{K}" stroke-width="6"/>'
b=p('M112 392C84 366 52 380 56 428C60 480 80 530 104 540C120 544 128 534 128 516Z',fill=S,**T)+line('M100 414C76 402 72 432 88 470')
b+=p('M530 384C558 354 594 366 592 416C590 470 568 524 542 536C526 540 518 530 516 512Z',fill=S,**T)+line('M546 404C570 392 574 424 558 462')
b+=p('M112 330C100 420 106 510 124 580C146 650 200 720 262 752C304 770 346 768 388 748C450 712 498 646 516 572C532 500 538 410 528 330C500 190 140 190 112 330Z',fill=S,**T)
# very short hair with a straight hairline
b+=p('M108 400C92 330 92 250 128 196C170 130 250 98 330 102C420 104 496 144 526 214C548 270 546 340 532 400C520 390 514 366 510 340C506 306 496 280 478 258C420 232 230 230 166 262C146 284 136 310 132 342C128 368 120 390 108 400Z',fill=H,**T)
b+=line('M176 214L188 190M222 188L232 164M274 176L280 150M328 174L330 148M380 180L374 154M428 194L418 170M468 218L456 194M200 232L210 214M250 210L256 194M304 206L306 188M356 208L352 190M406 218L398 200M136 260L148 238M508 268L498 244','#6b5a48',5)
b+='<g class="f">'
b+=eye(224,424,64,58,236,432,1.25)+lid(224,424,64,58,392,406)+eye(418,424,62,57,420,432,1.25)+lid(418,424,62,57,406,390)
b+=line('M172 494Q222 512 268 492M372 492Q420 510 466 490','#bf8a66',5)
b+=p('M146 356C180 330 236 336 288 362C296 370 294 384 282 384C232 366 188 362 150 374C142 372 140 362 146 356Z',fill=H,**T)+p('M500 344C464 320 404 330 354 360C346 368 348 382 360 382C410 362 456 354 496 364C504 360 506 350 500 344Z',fill=H,**T)
b+=line('M318 440C304 478 290 504 296 522C308 540 332 532 342 540C358 542 372 532 370 512',K,6)
b+='<g class="mo">'
b+=line('M250 616C296 626 350 622 396 600M396 600Q406 594 408 584',K,6)+line('M286 646Q324 656 358 642M306 706Q326 712 346 704','#bf8a66',5)
b+='</g>'+moods(330,622,70)
# cigarette in the corner of the smile
b+='<g class="cig">'+p('M284 612L288 632L150 668L144 648Z',fill='#fff',**T)+p('M284 612L288 632L244 643L239 624Z',fill='#e0a050',**T)+p('M160 644L166 664L150 668L144 648Z',fill='#ff6a2b',**T)
b+='<g class="smoke">'+line('M136 640C96 620 128 590 92 566C64 546 92 520 60 498','#a39ca6',9)+'</g></g>'
b+='</g>'
b+=twinkle(224,424,418,424)
b=f'<g transform="rotate(-8 320 430)">{b}</g>'
save(8,'-54 -9 753 882','330px 770px',b,'.lid{animation:n 5s infinite}.smoke path{stroke-dasharray:150 60;animation:m 5s linear infinite}','@keyframes n{0%,40%,46%,100%{transform:translateY(0)}43%{transform:translateY(80px)}}@keyframes m{to{stroke-dashoffset:-210}}')
