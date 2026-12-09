import os
FILL='url(#gf)'
man='''<path d="M60 520C70 430 115 350 172 318L168 268C146 246 134 212 134 168C134 104 172 60 224 60C264 60 290 86 294 128C296 142 298 152 300 160C312 176 320 186 322 190C318 196 306 198 300 200C302 206 304 210 300 216C302 224 300 232 294 238C288 250 276 256 266 262L268 296C300 312 350 336 372 380C392 420 396 470 398 520Z"/>'''
woman='''<path d="M80 520C90 440 130 365 178 332L174 285C150 265 138 232 138 190C138 120 176 74 226 74C262 74 286 98 290 134C292 146 294 154 296 162C306 174 312 182 314 186C310 192 300 194 294 196C296 202 298 206 295 211C297 218 295 226 289 232C284 246 274 256 266 262L270 306C300 322 340 342 358 384C374 424 378 476 380 520Z"/><circle cx="176" cy="92" r="36"/><path d="M140 190C128 245 148 285 178 306L190 292C170 262 160 228 164 190Z"/>'''
child='''<circle cx="334" cy="286" r="40"/><path d="M314 316L354 316L358 340L310 340Z"/><path d="M246 520C246 430 280 356 334 336C388 356 420 430 420 520Z"/>'''
father=f'<g transform="translate(-78 0) scale(.92)">{man}</g>'+child
mother=f'<g transform="translate(-78 0) scale(.92)">{woman}</g>'+child
cat='''<path d="M126 150L118 62L186 116Z"/><path d="M274 150L282 62L214 116Z"/><ellipse cx="200" cy="178" rx="84" ry="68"/><path d="M116 520C98 400 128 292 200 262C272 292 302 400 284 520Z"/><path d="M282 505C384 488 398 360 342 318" fill="none" stroke="currentColor" stroke-width="30" stroke-linecap="round"/>'''
dog='''<path d=\"M345 150C348 158 345 168 335 172L300 178C296 190 290 196 282 202C280 215 282 225 288 235C300 260 318 290 326 330C336 380 332 440 330 520L262 520C262 480 258 440 252 410C215 420 175 450 150 520L60 520C60 440 90 370 118 330C140 290 165 250 188 222C192 195 192 165 198 140C212 112 250 108 276 122C296 134 318 140 345 150Z\"/><path d=\"M200 135L212 84L252 120Z\"/><path d=\"M72 512C14 498 4 436 38 396\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"26\" stroke-linecap=\"round\"/>'''
P={'man':(man,'Some light never goes out.'),'woman':(woman,'Memory has its own light.'),'father':(father,'Held once. Remembered always.'),'mother':(mother,'Her light became ours.'),'cat':(cat,'Small paws. Lasting light.'),'dog':(dog,'Still by your side.')}
T='''<!doctype html><meta charset=utf-8><link rel=stylesheet href=../common.css>
<style>
.card{width:794px;height:1123px;background:#fffdf8;color:#1c1608}
.bg{position:absolute;inset:0;background:radial-gradient(75% 55% at 50% 38%,#ffeab8 0,#fff5dc 45%,#fffdf8 100%)}
.sil{position:absolute;color:#f2b632}
.sil svg{display:block;width:100%;height:auto;overflow:visible}
.s1{left:77px;top:170px;width:640px;filter:blur(8px);-webkit-mask-image:linear-gradient(180deg,#000 52%,transparent 84%);mask-image:linear-gradient(180deg,#000 52%,transparent 84%)}
.s2{left:-10px;top:120px;width:814px;filter:blur(70px);opacity:.55;-webkit-mask-image:linear-gradient(180deg,#000 55%,transparent 90%);mask-image:linear-gradient(180deg,#000 55%,transparent 90%)}
.streak{position:absolute;left:-200px;top:520px;width:1200px;height:240px;background:linear-gradient(90deg,transparent,rgba(120,70,0,.10) 45%,transparent);transform:rotate(-24deg);filter:blur(30px)}
.logo{position:absolute;top:70px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:12px;font-size:26px}
.logo img{width:34px;height:34px}.logo b{color:#e0a010}
.cap{position:absolute;left:0;right:0;top:880px;text-align:center;font-family:HG;font-weight:300;font-size:31px;letter-spacing:-.01em;color:#1c1608;line-height:1.3}
.cap em{font-family:LoraI;font-style:italic;color:#c98408}
.mark{position:absolute;left:0;right:0;bottom:62px;text-align:center;font-size:10.5px;color:#8a7a52}
</style>
<div class=card><div class=bg></div>
<div class="sil s2">SVG</div><div class="sil s1">SVG</div><div class=streak></div>
<div class="logo wm"><img src=../logo.svg><span>After<b>glow</b></span></div>
<div class=cap>CAPTION</div>
<div class="mark mono">Light a memory</div>
<div class=grain style="background:url(../grain.svg);opacity:.35"></div></div>'''
for k,(shape,cap) in P.items():
    grp=k in('father','mother')
    vb='-80 0 560 520' if grp else '0 0 400 520'
    svg=f'<svg viewBox="{vb}" fill="currentColor">{shape}</svg>'
    # italic last words
    words=cap.split(' ')
    capH=' '.join(words[:-1])+' <em>'+words[-1]+'</em>' if k in('woman','man','mother','father','cat','dog') else cap
    capH=capH.replace(' ','<br>',1) if False else capH
    h=T.replace('SVG',svg).replace('CAPTION',capH)
    if grp: h=h.replace('.s1{left:77px;top:170px;width:640px','.s1{left:-51px;top:170px;width:896px').replace('.s2{left:-10px;top:120px;width:814px','.s2{left:-173px;top:120px;width:1140px')
    open(f'ps/{k}.html','w').write(h)
