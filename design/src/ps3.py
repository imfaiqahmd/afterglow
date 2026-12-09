import sys,os; sys.path.insert(0,'bust')
from b import *
single={'man':man,'woman':woman,'cat':cat,'dog':dog}
def grp(adult,child): return adult+f'<g transform="translate(660 130) scale(-.8 .8)">{child}</g>'
F={k:(v,'0 0 460 500') for k,v in single.items()}
F['father']=(grp(man,girl),'0 0 760 500'); F['mother']=(grp(woman,boy),'0 0 760 500')
C={'man':'Some light never <em>goes out.</em>','woman':'Memory has its <em>own light.</em>','father':'Held once. <em>Remembered always.</em>','mother':'Her light <em>became ours.</em>','cat':'Small paws. <em>Lasting light.</em>','dog':'Still by <em>your side.</em>'}
T='''<!doctype html><meta charset=utf-8><link rel=stylesheet href=../common.css>
<style>
.card{width:794px;height:1123px;background:#07070a}
.win{position:absolute;left:77px;top:150px;width:640px;height:700px;border-radius:4px;overflow:hidden;background:radial-gradient(70% 60% at 52% 38%,#e8aa2e 0,#a8721a 38%,#4a3010 70%,#17100a 100%)}
.win:after{content:"";position:absolute;inset:0;box-shadow:inset 0 0 90px rgba(7,7,10,.85)}
.sil{position:absolute;left:WLpx;top:TOPpx;width:WWpx;filter:blur(2.2px)}
.sil svg{display:block;width:100%;height:auto;overflow:visible}
.sil2{filter:blur(14px);opacity:.5}
.logo{position:absolute;top:70px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:12px;font-size:26px}
.logo img{width:34px;height:34px}
.cap{position:absolute;left:0;right:0;top:905px;text-align:center;font-family:HG;font-weight:300;font-size:33px;letter-spacing:-.01em;color:#f3e2ad;line-height:1.3}
.cap em{font-family:LoraI;font-style:italic;color:#fbbf24}
.mark{position:absolute;left:0;right:0;bottom:62px;text-align:center;font-size:10.5px;color:#8a7a52}
</style><div class=card><div class=win>
<div class=sil style="opacity:.0"></div>
<div class="sil sil2"><svg viewBox="VB" fill="#07070a">SVG</svg></div>
<div class=sil><svg viewBox="VB" fill="#07070a">SVG</svg></div>
<div class=grain style="background:url(../grain.svg);opacity:.5"></div></div>
<div class="logo wm"><img src=../logo.svg><span>After<b>glow</b></span></div>
<div class=cap>CAPTION</div>
<div class="mark mono">Light a memory</div>
<div class=grain style="background:url(../grain.svg);opacity:.35"></div></div>'''
for k,(s,vb) in F.items():
    wide=vb.startswith('0 0 760')
    w=700 if wide else 540
    wl=-30 if wide else 50
    h=T.replace('VB',vb).replace('SVG',s).replace('CAPTION',C[k]).replace('WL',str(wl)).replace('WW',str(w)).replace('TOP','60' if not wide else '120')
    open(f'ps/{k}.html','w').write(h)
