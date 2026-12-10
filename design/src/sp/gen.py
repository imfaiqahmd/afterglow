import json,random,math,os
S=json.load(open('silhouettes.json'))
LOGO='<img src=../logo.svg>'
P={
 'woman':dict(cap='Every light was once a <em>person.</em>',key='woman2',
   sil=dict(l=110,t=250,w=560),light=(630,345),lr=430,rim='r',rays=0,
   top=['Her laugh is still in the hallway.','Every Sunday is hers.','Call me when you land.'],
   bot=['She hummed while she cooked.','The kitchen still smells of her.','She taught me how to stay.']),
 'man':dict(cap='What we loved,<br>we <em>light.</em>',key='man2',
   sil=dict(l=140,t=235,w=520),light=(165,430),lr=440,rim='l',rays=1,
   top=['Dad jokes included.','We still say it his way.','Home is where he waited.'],
   bot=['He always left the porch light on.','His chair still faces the window.','He never said goodbye. Only “see you.”']),
}
T='''<!doctype html><meta charset=utf-8><link rel=stylesheet href=../common.css>
<style>
.card{width:794px;height:1123px;background:#07070a}
.waves{position:absolute;inset:0;width:100%;height:100%;opacity:.4}
.bloom{position:absolute;border-radius:50%;pointer-events:none}
.fog{position:absolute;pointer-events:none;mix-blend-mode:screen}
.rays{position:absolute;inset:0;pointer-events:none}
.sil{position:absolute;display:block;overflow:visible;z-index:2;-webkit-mask-image:linear-gradient(180deg,#000 0,#000 55%,transparent 78%);mask-image:linear-gradient(180deg,#000 0,#000 55%,transparent 78%)}
.dust{position:absolute;inset:0;pointer-events:none}
.logo{position:absolute;top:66px;left:56px;display:flex;justify-content:flex-start;align-items:center;gap:12px;font-size:26px;z-index:5}
.logo img{width:36px;height:36px}
.cap{position:absolute;left:56px;width:560px;bottom:56px;height:104px;display:flex;align-items:flex-end;font-family:HG;font-weight:300;font-size:48px;letter-spacing:-.03em;line-height:1.08;z-index:5}
.cap em{font-family:LoraI;font-style:italic;font-weight:400;color:#fbbf24;letter-spacing:-.02em}
.q{position:absolute;z-index:4;font-family:LoraI;font-style:italic;font-size:21px;color:#f3e2ad;white-space:nowrap}
.rg{position:absolute;border-radius:50%;border:1px solid rgba(251,191,36,.5);pointer-events:none}
.nd{position:absolute;width:9px;height:9px;margin:-4.5px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff7d6,#fbbf24 65%);box-shadow:0 0 18px 5px rgba(251,191,36,.65)}
.qr{position:absolute;right:56px;bottom:56px;width:104px;height:104px;z-index:5}
.qr .bx{width:104px;height:104px;box-sizing:border-box;padding:9px;border-radius:14px;border:1.5px solid rgba(251,191,36,.55);background:rgba(7,7,10,.6);box-shadow:0 0 40px rgba(251,191,36,.18)}
.qr img{width:100%;height:100%;display:block}
.qr .l{position:absolute;right:0;bottom:116px;white-space:nowrap;text-align:right;line-height:1.7;font-size:9px;color:#fbbf24;letter-spacing:.26em}
.q.r{text-align:right}
</style>
<div class=card>
<svg width=0 height=0 style="position:absolute"><defs>
<filter id=smoke x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type=fractalNoise baseFrequency=".0065 .011" numOctaves=4 seed=SEED/><feColorMatrix color-interpolation-filters="sRGB" values="0 0 0 0 1  0 0 0 0 .8  0 0 0 0 .32  0 0 0 1.5 -.55"/><feGaussianBlur stdDeviation="5"/></filter>
<radialGradient id=fm cx=@LX@ cy=@LY@ r="46%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
<mask id=fmask><rect width=794 height=1123 fill="url(#fm)"/></mask>
</defs></svg>
<img class=waves src=../waves_post_dark.svg>
<div class=bloom style="left:@BLX@px;top:@BLY@px;width:@BLW@px;height:@BLW@px;background:radial-gradient(circle,rgba(255,248,215,.95) 0,rgba(255,226,140,.8) 7%,rgba(251,191,36,.46) 20%,rgba(251,191,36,.16) 40%,rgba(251,191,36,0) 66%)"></div>
<img class=fog src=smoke.png style="left:@FX@px;top:@FY@px;width:1200px;height:1200px;-webkit-mask-image:radial-gradient(circle at @MX@px @MY@px,#000 0,transparent 430px);mask-image:radial-gradient(circle at @MX@px @MY@px,#000 0,transparent 430px);opacity:.55;transform:@FT@">
RAYS
<svg class=sil style="left:SLpx;top:STpx;width:SWpx" viewBox="VB">
<defs><linearGradient id=rim x1=RX1 y1=0 x2=RX2 y2=0><stop offset="0" stop-color="#ffe9a8" stop-opacity=".95"/><stop offset=".45" stop-color="#fbbf24" stop-opacity=".25"/><stop offset="1" stop-color="#fbbf24" stop-opacity="0"/></linearGradient></defs>
<path d="SILD" fill="none" stroke="#fbbf24" stroke-width="12" stroke-opacity=".45" style="filter:blur(10px)"/>
<path d="SILD" fill="#050507" stroke="url(#rim)" stroke-width="3" stroke-linejoin="round" style="filter:blur(.8px)"/>
</svg>
<div class=dust>DUST</div>
<div class="logo wm">LOGO<span>After<b>glow</b></span></div>
RINGS
QUOTES
<div class=qr><div class=bx><img src=qr.svg></div><div class="l mono">Scan to<br>light a memory</div></div>
<div class=cap>CAP</div>
<div class=grain style="background:url(../grain.svg);opacity:.35"></div>
</div>'''
os.makedirs('../../posters-sil',exist_ok=True)
for i,(k,d) in enumerate(P.items()):
    i=i
    random.seed(40+i)
    s=d['sil'];lx,ly=d['light'];lr=d['lr']
    rays=''
    if d['rays']:
        rays=f'<div class=rays style="background:repeating-conic-gradient(from 0deg at {lx}px {ly}px,rgba(255,226,140,.0) 0deg,rgba(255,226,140,.10) 5deg,rgba(255,226,140,0) 10deg);-webkit-mask-image:radial-gradient(circle at {lx}px {ly}px,#000 0,transparent 560px);mask-image:radial-gradient(circle at {lx}px {ly}px,#000 0,transparent 560px);mix-blend-mode:screen"></div>'
    dust=''.join(f'<span style="position:absolute;left:{lx+random.gauss(0,170):.0f}px;top:{ly+random.gauss(0,200):.0f}px;width:{random.choice([1.5,2,2.5,3])}px;height:{random.choice([1.5,2,2.5,3])}px;border-radius:50%;background:#ffe9a8;opacity:{random.uniform(.2,.8):.2f};box-shadow:0 0 6px rgba(251,191,36,.8)"></span>' for _ in range(46))
    rx={'r':('1','0'),'l':('0','1'),'c':('0','1')}[d['rim']]
    fx=lx-600;fy=ly-600
    h=T.replace('@FX@',str(fx)).replace('@FY@',str(fy)).replace('@MX@',str(600)).replace('@MY@',str(600)).replace('@FT@',['none','scaleX(-1)','rotate(90deg)','rotate(180deg)'][i]).replace('SEED',str(7+i)).replace('@LX@',f'{lx/794:.3f}').replace('@LY@',f'{ly/1123:.3f}')
    h=h.replace('@BLX@',f'{lx-lr}').replace('@BLY@',f'{ly-lr}').replace('@BLW@',f'{2*lr}').replace('RAYS',rays).replace('SILD',S[d['key']]['d']).replace('VB',S[d['key']]['vb'])
    h=h.replace('SLpx',f"{s['l']}px").replace('STpx',f"{s['t']}px").replace('SWpx',f"{s['w']}px").replace('RX1',rx[0]).replace('RX2',rx[1])
    h=h.replace('DUST',dust).replace('LOGO',LOGO)
    h=h.replace('CAP','<span>'+d['cap']+'</span>')
    rg=''
    for n,r in enumerate([150,235,330,440,560]):
        rg+=f'<div class=rg style="left:{lx-r}px;top:{ly-r}px;width:{2*r}px;height:{2*r}px;opacity:{[.75,.55,.38,.24,.14][n]}"></div>'
        a=random.uniform(0,6.28);rg+=f'<div class=nd style="left:{lx+r*math.cos(a):.0f}px;top:{ly+r*math.sin(a):.0f}px;opacity:{[1,.9,.7,.5,.35][n]}"></div>'
    qs=''
    for n,t in enumerate(d['top']):  # fades away upwards, right aligned
        qs+=f'<div class="q r" style="right:56px;top:{60+n*34}px;filter:blur({[6,3,.6][n]}px);opacity:{[.35,.55,.85][n]}">“{t}”</div>'
    for n,t in enumerate(d['bot']):
        qs+=f'<div class=q style="left:56px;top:{788+n*42}px;filter:blur({[0,2.4,5.5][n]}px);opacity:{[.95,.6,.35][n]}">“{t}”</div>'
    h=h.replace('RINGS',rg).replace('QUOTES',qs)
    open(f'{k}.html','w').write(h)
