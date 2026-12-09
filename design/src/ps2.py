import sys,os; sys.path.insert(0,'fig')
from f2 import *
fa_arm=L(52,100,88,238,23)+'<ellipse cx="90" cy="254" rx="11" ry="13"/>'
mo_arm=L(38,98,66,200,16)+'<ellipse cx="70" cy="214" rx="9" ry="12"/>'
g_arm=f'<g transform="translate(292 498)">{girl()}'+L(-16,-190,-50,-238,12)+'</g>'
b_arm=f'<g transform="translate(272 498)">{boy()}'+L(-20,-190,-60,-246,13)+'</g>'
F={'man':f'<g transform="translate(230 0)">{man()}</g>',
'woman':f'<g transform="translate(230 0)">{woman()}</g>',
'father':f'<g transform="translate(150 0)">{man(fa_arm)}</g>{g_arm}',
'mother':f'<g transform="translate(150 0)">{woman(mo_arm)}</g>{b_arm}',
'cat':cat,'dog':dog}
C={'man':'Some light never <em>goes out.</em>','woman':'Memory has its <em>own light.</em>','father':'Held once. <em>Remembered always.</em>','mother':'Her light <em>became ours.</em>','cat':'Small paws. <em>Lasting light.</em>','dog':'Still by <em>your side.</em>'}
T='''<!doctype html><meta charset=utf-8><link rel=stylesheet href=../common.css>
<style>
.card{width:794px;height:1123px;background:#07070a}
.halo{position:absolute;left:-100px;top:150px;width:994px;height:900px;background:radial-gradient(50% 50% at 50% 52%,rgba(251,191,36,.30),rgba(251,191,36,.10) 45%,transparent 72%)}
.halo2{position:absolute;left:150px;top:620px;width:494px;height:300px;background:radial-gradient(50% 50% at 50% 50%,rgba(255,226,150,.22),transparent 70%)}
.sil{position:absolute;left:137px;top:200px;width:520px;color:#fbbf24;filter:drop-shadow(0 0 22px rgba(251,191,36,.45))}
.sil svg{display:block;width:100%;height:auto;overflow:visible}
.ground{position:absolute;left:157px;width:480px;top:EYpx;height:2px;background:linear-gradient(90deg,transparent,rgba(251,191,36,.6),transparent)}
.logo{position:absolute;top:70px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:12px;font-size:26px}
.logo img{width:34px;height:34px}
.cap{position:absolute;left:0;right:0;top:850px;text-align:center;font-family:HG;font-weight:300;font-size:33px;letter-spacing:-.01em;color:#f3e2ad;line-height:1.3}
.cap em{font-family:LoraI;font-style:italic;color:#fbbf24}
.mark{position:absolute;left:0;right:0;bottom:62px;text-align:center;font-size:10.5px;color:#8a7a52}
</style><div class=card><div class=halo></div><div class=halo2></div>
<div class=sil><svg viewBox="0 0 460 520" fill="url(#g)"><defs><linearGradient id=g x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#ffe08a"/><stop offset=.55 stop-color="#fbbf24"/><stop offset=1 stop-color="#c98408"/></linearGradient></defs>SVG</svg></div>
<div class=ground></div>
<div class="logo wm"><img src=../logo.svg><span>After<b>glow</b></span></div>
<div class=cap>CAPTION</div>
<div class="mark mono">Light a memory</div>
<div class=grain style="background:url(../grain.svg);opacity:.4"></div></div>'''
os.makedirs('ps',exist_ok=True)
for k,s in F.items():
    # ground y: svg top 215 + 498*(640/460)
    gy=int(200+499*520/460)
    h=T.replace('SVG',s).replace('CAPTION',C[k]).replace('EY',str(gy))
    open(f'ps/{k}.html','w').write(h)
