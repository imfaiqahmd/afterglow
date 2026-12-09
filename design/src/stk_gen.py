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
css=css.replace('.ring{position:absolute;inset:11px;','.ring{position:absolute;inset:11px;').replace('</style>','.r .ring{display:none}.orb{background:radial-gradient(circle at 38% 30%,rgba(255,244,200,.88),rgba(251,191,36,.78) 58%,rgba(190,125,10,.7))!important;box-shadow:0 0 34px rgba(251,191,36,.45)!important;backdrop-filter:blur(2px)}.orb i{display:none}.orb svg{position:absolute;inset:0;width:100%;height:100%}</style>')
def page(name,cls,body): open(f'stk/{name}.html','w').write(css+f'<div class="st {cls}">{body}<div class=ring></div><div class=grain></div></div>')
Q=lambda l,t,s:f'<div class=qr style="left:{l}px;top:{t}px;width:{s}px;height:{s}px"><img src=../qr-gold.svg></div>'
halo=lambda x,y,s,a=.28:f'<div class=g1 style="left:{x-s/2}px;top:{y-s/2}px;width:{s}px;height:{s}px;background:radial-gradient(circle,rgba(251,191,36,{a}),rgba(251,191,36,0) 68%)"></div>'
veil=lambda x,y,w,h,a=.82:f'<div style="position:absolute;left:{x-w/2}px;top:{y-h/2}px;width:{w}px;height:{h}px;background:radial-gradient(50% 50% at 50% 50%,rgba(7,7,10,{a}) 0,rgba(7,7,10,{a*.75}) 55%,rgba(7,7,10,0) 100%)"></div>'
def orb(s): return f'<div class=orb style="left:{300-s/2}px;top:{300-s/2}px;width:{s}px;height:{s}px"><svg viewBox="0 0 100 100"><path d="M50 22A28 28 0 1 0 78 50" fill="none" stroke="#1a1204" stroke-width="5" stroke-linecap="round" opacity=".9"/><circle cx="50" cy="50" r="9" fill="#1a1204"/></svg></div>'
# circle 1: orb always centred
page('circle-1-pattern','c',halo(300,300,540)+'<img class=bgw src=rings_cc.svg>'+orb(100)+veil(300,120,380,150)+veil(300,480,300,200)+
 '<div class="center line" style="top:78px;font-size:35px">Someone left a<br><em>memory here.</em></div>'+Q(244,412,112)+'<div class="center mono" style="top:540px;font-size:9px">Scan to read it</div>')
page('circle-2-hands','c',halo(300,110,380,.22)+'<div class="g1 gl"></div><img class=hands src=../hands_duo.png><div class="g1 gl2"></div>'+
 '<div class="center line" style="top:300px;font-size:34px">Someone left a <em>memory here.</em></div>'+Q(248,368,104)+'<div class="center mono" style="top:500px">Scan to read it</div>')
def ring(id,r,txt,fs,ls,L,col):
    return f'<defs><path id={id} d="M300 300m-{r} 0a{r} {r} 0 1 1 {2*r} 0a{r} {r} 0 1 1 -{2*r} 0"/></defs><text font-family=PM font-size={fs} letter-spacing={ls} textLength={L} lengthAdjust=spacing fill="{col}"><textPath href="#{id}">{txt}</textPath></text>'
t1='SOMEONE LEFT A MEMORY HERE · SCAN TO OPEN · SOMEONE LEFT A MEMORY HERE · SCAN TO OPEN · '
t2='LIGHT A MEMORY · LEAVE IT ON THE MAP · THEIR LIGHT STILL SHINES · TOGETHER · REMEMBER · ALWAYS · '
t3='WHO DO YOU REMEMBER · WHERE DID IT HAPPEN · WHAT DID THEY LOVE · '
cid=('<svg viewBox="0 0 600 600" style="position:absolute;inset:0">'+ring('c1',252,t1,11.5,5.2,round(2*math.pi*252-4),'#e2d3a4')+ring('c2',216,t2,11,4.6,round(2*math.pi*216-4),'#d6c791')+'</svg>')
page('circle-3-ring-text','c',halo(300,300,500,.3)+'<img class=bgw src=rings_m.svg style="opacity:.55">'+cid+Q(216,216,168))
# rounded
page('rounded-1-pattern','r',halo(300,300,560)+'<img class=bgw src=rings_cc.svg>'+orb(100)+veil(190,505,420,240)+veil(480,505,220,220)+
 '<div class=mono style="position:absolute;left:62px;top:58px"><span style="color:#fbbf24">●</span>&nbsp; Light a memory</div>'+
 '<div class="line" style="position:absolute;left:62px;bottom:78px;font-size:38px;width:330px">Someone left a <em>memory here.</em></div>'+Q(418,434,120)+'<div class=mono style="position:absolute;left:62px;bottom:46px;font-size:9px;line-height:1">Scan to read it</div>')
page('rounded-2-hands','r',halo(300,125,460,.22)+'<img class=bgw src=rings_h.svg><div class="g1 gl"></div><img class=hands src=../hands_duo.png><div class="g1 gl2"></div>'+veil(190,505,420,240,.7)+
 '<div class="line" style="position:absolute;left:62px;bottom:78px;font-size:38px;width:330px">Someone left a <em>memory here.</em></div>'+Q(418,434,120)+'<div class=mono style="position:absolute;left:62px;bottom:46px;font-size:9px;line-height:1">Scan to read it</div>')
page('rounded-3-qr','r',halo(300,330,520,.26)+'<img class=bgw src=rings_m.svg style="top:40px">'+
 '<div class="center line" style="top:62px;font-size:36px">Someone left a <em>memory here.</em></div>'+Q(190,178,220)+'<div class="center mono" style="top:530px">Scan to read it</div>')
