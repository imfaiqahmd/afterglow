import json,random,math,os
S=json.load(open('silhouettes.json'))
LOGO='<img src=../logo.svg>'
P={
 'woman':dict(name='Elena Hartmann',born='14 Mar 1961',died='02 Nov 2026',cap='She became <em>light.</em>',
   sil=dict(l=40,t=120,w=700),light=(520,330),lr=420,rim='r',dot=(560,560),rays=0,box=(0,0)),
 'man':dict(name='Jason Miller',born='03 Jun 1991',died='21 Aug 2026',cap='His light is still <em>on.</em>',
   sil=dict(l=50,t=125,w=720),light=(250,350),lr=430,rim='l',dot=(300,560),rays=1,box=(0,0)),
 'dog':dict(name='Bruno',born='18 Apr 2012',died='09 Oct 2026',cap='Always by your <em>side.</em>',
   sil=dict(l=20,t=95,w=790),light=(300,300),lr=380,rim='c',dot=(330,540),rays=0,box=(0,0)),
 'cat':dict(name='Mimi',born='05 Jul 2010',died='30 Sep 2026',cap='Soft steps, still <em>here.</em>',
   sil=dict(l=20,t=100,w=780),light=(560,470),lr=400,rim='r',dot=(330,540),rays=0,box=(0,0)),
}
T='''<!doctype html><meta charset=utf-8><link rel=stylesheet href=../common.css>
<style>
.card{width:794px;height:1123px;background:#07070a}
.waves{position:absolute;inset:0;width:100%;height:100%;opacity:.4}
.bloom{position:absolute;border-radius:50%;pointer-events:none}
.fog{position:absolute;pointer-events:none;mix-blend-mode:screen}
.rays{position:absolute;inset:0;pointer-events:none}
.sil{position:absolute;display:block;overflow:visible;-webkit-mask-image:linear-gradient(180deg,#000 0,#000 60%,transparent 83%);mask-image:linear-gradient(180deg,#000 0,#000 60%,transparent 83%)}
.dust{position:absolute;inset:0;pointer-events:none}
.logo{position:absolute;top:66px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:12px;font-size:26px;z-index:5}
.logo img{width:36px;height:36px}
.cap{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-family:HG;font-weight:300;font-size:50px;letter-spacing:-.03em;line-height:1;z-index:5}
.cap em{font-family:LoraI;font-style:italic;font-weight:400;color:#fbbf24;letter-spacing:-.02em}
.pop{position:absolute;left:50%;transform:translateX(-50%);top:788px;width:372px;padding:24px 28px 22px;border-radius:24px;border:1.5px solid rgba(251,191,36,.48);background:linear-gradient(160deg,rgba(255,255,255,.10),rgba(255,255,255,.025));-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);box-shadow:0 0 60px rgba(251,191,36,.18),inset 0 1px 0 rgba(255,244,200,.22);z-index:5}
.pop .k{display:flex;align-items:center;gap:10px;font-size:10.5px;color:#fbbf24;letter-spacing:.26em}
.pop .dt{width:8px;height:8px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c9,#fbbf24 60%,#e89a0c);box-shadow:0 0 12px rgba(251,191,36,.9)}
.pop .n{font-weight:300;font-size:40px;letter-spacing:-.03em;margin:12px 0 14px;line-height:1.05;color:#f6f2e6}
.pop .d{display:flex;align-items:center;gap:12px;font-size:11px;color:#cfcab9;letter-spacing:.18em;border-top:1px solid rgba(251,191,36,.28);padding-top:14px}
.pop .d i{flex:1;height:1px;background:linear-gradient(90deg,rgba(251,191,36,.7),rgba(251,191,36,.15))}
.conn{position:absolute;z-index:4;width:1px;background:linear-gradient(180deg,rgba(255,226,140,.0),rgba(255,226,140,.65))}
.pt{position:absolute;z-index:4;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff7d6,#fbbf24 65%);box-shadow:0 0 22px 6px rgba(251,191,36,.7)}
.pt::after{content:"";position:absolute;inset:-9px;border-radius:50%;border:1px solid rgba(251,191,36,.45)}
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
<svg class=sil style="left:SLpx;top:STpx;width:SWpx" viewBox="0 0 1000 1200">
<defs><linearGradient id=rim x1=RX1 y1=0 x2=RX2 y2=0><stop offset="0" stop-color="#ffe9a8" stop-opacity=".95"/><stop offset=".45" stop-color="#fbbf24" stop-opacity=".25"/><stop offset="1" stop-color="#fbbf24" stop-opacity="0"/></linearGradient></defs>
<path d="SILD" fill="none" stroke="#fbbf24" stroke-width="9" stroke-opacity=".5" style="filter:blur(7px)"/>
<path d="SILD" fill="#050507" stroke="url(#rim)" stroke-width="2.4" stroke-linejoin="round"/>
</svg>
<div class=dust>DUST</div>
<div class="logo wm">LOGO<span>After<b>glow</b></span></div>
<div class=conn style="left:DOTXpx;top:DOTYpx;height:CONNHpx"></div><div class=pt style="left:DOTXpx;top:DOTYpx"></div>
<div class=pop><div class="k mono"><span class=dt></span>In loving memory</div><div class=n>NAME</div><div class="d mono"><span>BORN</span><i></i><span>DIED</span></div></div>
<div class=cap>CAP</div>
<div class=grain style="background:url(../grain.svg);opacity:.35"></div>
</div>'''
os.makedirs('../../posters-sil',exist_ok=True)
for i,(k,d) in enumerate(P.items()):
    random.seed(40+i)
    s=d['sil'];lx,ly=d['light'];lr=d['lr']
    rays=''
    if d['rays']:
        rays=f'<div class=rays style="background:repeating-conic-gradient(from 0deg at {lx}px {ly}px,rgba(255,226,140,.0) 0deg,rgba(255,226,140,.10) 5deg,rgba(255,226,140,0) 10deg);-webkit-mask-image:radial-gradient(circle at {lx}px {ly}px,#000 0,transparent 560px);mask-image:radial-gradient(circle at {lx}px {ly}px,#000 0,transparent 560px);mix-blend-mode:screen"></div>'
    dust=''.join(f'<span style="position:absolute;left:{lx+random.gauss(0,170):.0f}px;top:{ly+random.gauss(0,200):.0f}px;width:{random.choice([1.5,2,2.5,3])}px;height:{random.choice([1.5,2,2.5,3])}px;border-radius:50%;background:#ffe9a8;opacity:{random.uniform(.2,.8):.2f};box-shadow:0 0 6px rgba(251,191,36,.8)"></span>' for _ in range(46))
    rx={'r':('1','0'),'l':('0','1'),'c':('0','1')}[d['rim']]
    dx,dy=d['dot']
    ddx=s['l']+dx*s['w']/1000;ddy=s['t']+dy*s['w']/1000
    fx=lx-600;fy=ly-600
    h=T.replace('@FX@',str(fx)).replace('@FY@',str(fy)).replace('@MX@',str(600)).replace('@MY@',str(600)).replace('@FT@',['none','scaleX(-1)','rotate(90deg)','rotate(180deg)'][i]).replace('SEED',str(7+i)).replace('@LX@',f'{lx/794:.3f}').replace('@LY@',f'{ly/1123:.3f}')
    h=h.replace('@BLX@',f'{lx-lr}').replace('@BLY@',f'{ly-lr}').replace('@BLW@',f'{2*lr}').replace('RAYS',rays).replace('SILD',S[k])
    h=h.replace('SLpx',f"{s['l']}px").replace('STpx',f"{s['t']}px").replace('SWpx',f"{s['w']}px").replace('RX1',rx[0]).replace('RX2',rx[1])
    h=h.replace('DUST',dust).replace('LOGO',LOGO).replace('DOTX',f'{ddx:.0f}').replace('DOTY',f'{ddy:.0f}').replace('CONNH',str(max(0,788-int(ddy))))
    h=h.replace('NAME',d['name']).replace('BORN',d['born']).replace('DIED',d['died']).replace('CAP',d['cap'])
    open(f'{k}.html','w').write(h)
