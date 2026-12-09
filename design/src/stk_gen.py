import math,random
src=open('assets.py').read()
ns={'math':math,'random':random}
exec(src[src.index('def rings'):src.index('import json')],ns)
exec(src[src.index('def svg'):src.index('fade=')],ns)
rings,svg=ns['rings'],ns['svg']
op=lambda i,n:max(.12,1-.9*(i/n)**1.1)
open('stk/rings_cc.svg','w').write(svg(600,600,rings(300,300,62,16,19,.016,.009,seed=7,opacity_fn=op),'gc',100,0,500,600,1.2))
open('stk/rings_h.svg','w').write(svg(600,600,rings(300,125,50,16,24,.016,.009,seed=5,opacity_fn=op),'gh',100,0,500,600,1.2))
css=open('stk/circle-1-pattern.html').read()
css=css[:css.index('<body>')+6]
css=css.replace('</style>','.r .ring{display:none}.orb{background:radial-gradient(circle at 38% 32%,#fff3c9 0,#fcd34d 38%,#f0a912 72%,#b8760a 100%)!important;box-shadow:inset -6px -8px 18px rgba(120,60,0,.35),0 0 46px rgba(251,191,36,.45)!important}.orb i{display:none}.orb img{position:absolute;inset:18%;width:64%;height:64%}.bgw{-webkit-mask-image:radial-gradient(closest-side at var(--mx,50%) var(--my,50%),#000 30%,rgba(0,0,0,.55) 60%,transparent 98%);mask-image:radial-gradient(closest-side at var(--mx,50%) var(--my,50%),#000 30%,rgba(0,0,0,.55) 60%,transparent 98%)}</style>')
def page(name,cls,body): open(f'stk/{name}.html','w').write(css+f'<div class="st {cls}">{body}<div class=ring></div><div class=grain></div></div>')
Q=lambda l,t,s:f'<div class=qr style="left:{l}px;top:{t}px;width:{s}px;height:{s}px"><img src=../qr-gold.svg></div>'
halo=lambda x,y,s,a=.28:f'<div class=g1 style="left:{x-s/2}px;top:{y-s/2}px;width:{s}px;height:{s}px;background:radial-gradient(circle,rgba(251,191,36,{a}),rgba(251,191,36,0) 68%)"></div>'
veil=lambda x,y,w,h,a=.82:f'<div style="position:absolute;left:{x-w/2}px;top:{y-h/2}px;width:{w}px;height:{h}px;background:radial-gradient(50% 50% at 50% 50%,rgba(7,7,10,{a}) 0,rgba(7,7,10,{a*.75}) 55%,rgba(7,7,10,0) 100%)"></div>'
def orb(s): return f'<div class=orb style="left:{300-s/2}px;top:{300-s/2}px;width:{s}px;height:{s}px"><img src=../logo_dark.svg></div>'
# circle 1: orb always centred
page('circle-1-pattern','c',halo(300,300,540)+'<img class=bgw src=rings_cc.svg>'+orb(100)+veil(300,120,380,150)+veil(300,480,300,200)+
 '<div class="center line" style="top:78px;font-size:35px">Someone left a<br><em>memory here.</em></div>'+Q(244,412,112)+'<div class="center mono" style="top:540px;font-size:9px">Scan to read it</div>')
page('circle-2-hands','c',halo(300,110,380,.22)+'<div class="g1 gl"></div><img class=hands src=../hands_duo.png><div class="g1 gl2"></div>'+
 '<div class="center line" style="top:290px;font-size:35px">Someone left a<br><em>memory here.</em></div>'+Q(248,386,104)+'<div class="center mono" style="top:504px;font-size:9px">Scan to read it</div>')
def ring(id,r,txt,fs,ls,L,col):
    return f'<defs><path id={id} d="M300 300m-{r} 0a{r} {r} 0 1 1 {2*r} 0a{r} {r} 0 1 1 -{2*r} 0"/></defs><text font-family=PM font-size={fs} letter-spacing={ls} textLength={L} lengthAdjust=spacing fill="{col}"><textPath href="#{id}">{txt}</textPath></text>'
mem=["Sunday kitchen, radio on","He never let anyone leave hungry","Still hear him laughing","She taught me to stay calm","Thank you for everything, Mama","Late night talks, endless coffee","Always the first to help","Her garden in June","Dad's terrible jokes","The song they loved","Walks by the river","Home smelled like cinnamon","Someone left a memory here","Light a memory"]
import random as _r
def fill(n,off):
    out='';i=off
    while True:
        p=mem[i%len(mem)].upper()+' · '
        if len(out)+len(p)>n*1.04: break
        out+=p;i+=1
    return out
def tring(id,r,fs,ls,col,off):
    L=2*math.pi*r-3;n=int(L/(fs*0.6+ls))
    return ring(id,r,fill(n,off),fs,ls,round(L),col)
rs=[(268,10.5,3.2,'#e6d7a8',0),(242,10,3.0,'#d2c293',3),(216,9.5,2.8,'#bcab7b',6),(190,9,2.6,'#9a8c63',9),(164,8.5,2.4,'#7a6e4d',12)]
cid='<svg viewBox="0 0 600 600" style="position:absolute;inset:0">'+''.join(tring('c%d'%i,*p) for i,p in enumerate(rs))+'</svg>'
page('circle-3-ring-text','c',halo(300,300,500,.3)+'<img class=bgw src=rings_m.svg style="opacity:.25">'+cid+Q(222,222,156))
# rounded
page('rounded-1-pattern','r',halo(300,300,560)+'<img class=bgw src=rings_cc.svg>'+orb(100)+veil(190,505,420,240)+veil(480,505,220,220)+
 '<div class=mono style="position:absolute;left:62px;top:58px"><span style="color:#fbbf24">●</span>&nbsp; Light a memory</div>'+
 '<div class="line" style="position:absolute;left:62px;bottom:78px;font-size:38px;width:330px">Someone left a <em>memory here.</em></div>'+Q(418,434,120)+'<div class=mono style="position:absolute;left:62px;bottom:46px;font-size:9px;line-height:1">Scan to read it</div>')
page('rounded-2-hands','r',halo(300,125,460,.22)+'<img class=bgw src=rings_h.svg style="--my:21%"><div class="g1 gl"></div><img class=hands src=../hands_duo.png><div class="g1 gl2"></div>'+veil(190,505,420,240,.7)+
 '<div class="line" style="position:absolute;left:62px;bottom:78px;font-size:38px;width:330px">Someone left a <em>memory here.</em></div>'+Q(418,434,120)+'<div class=mono style="position:absolute;left:62px;bottom:46px;font-size:9px;line-height:1">Scan to read it</div>')
page('rounded-3-qr','r',halo(300,330,520,.26)+'<img class=bgw src=rings_m.svg style="top:40px">'+
 '<div class="center line" style="top:62px;font-size:36px">Someone left a <em>memory here.</em></div>'+Q(190,178,220)+'<div class="center mono" style="top:530px">Scan to read it</div>')
