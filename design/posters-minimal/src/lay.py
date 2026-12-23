import asyncio,sys,cv2,numpy as np,os,segno
from playwright.async_api import async_playwright
from dev import *
os.makedirs('v2',exist_ok=True)
segno.make('https://imfaiqahmd.github.io/afterglow/',error='m',micro=False).save('qrc.svg',scale=10,border=3,dark='#0b0a09',light='#efe3c4')
P={'1 Remember':('F_ember','Every memory keeps<br>something <em>glowing.</em>',1.),
'2 Door':('F_door','You still check<br>if their light is <em>on.</em>',1.),
'3 Imprint':('F_pin','It still holds<br>your <em>shape.</em>',1.),
'4 Home':('F_home','Someone left<br>a light <em>on.</em>',1.),
'5 Loved':('F_loved','There is no<br>past <em>tense.</em>',1.),
'6 Geblieben':('F_liebe','Was bleibt,<br>ist <em>Liebe.</em>',1.)}
CSS='''<meta charset=utf-8><link rel=stylesheet href=common.css><style>.card{width:794px;height:%dpx;background:#07070a}.b{position:absolute;left:0;top:0;width:794px;height:%dpx}
.lg{position:absolute;left:56px;top:46px;display:flex;align-items:center;gap:10px;font-size:20px;color:#efe6d2}.lg img{width:27px;height:27px}
.l{position:absolute;left:56px;bottom:56px;font-size:37px;line-height:1.16;font-weight:300;letter-spacing:-.024em;color:#efe6d2}.l em{font-family:LoraI;font-style:italic;font-weight:400;color:#f5bd3c;letter-spacing:-.012em}
.q{position:absolute;right:56px;bottom:56px;width:106px;height:106px}.sc{position:absolute;right:56px;bottom:60px;text-align:right;font-size:14px;line-height:1.45;color:#a89873;font-weight:400}</style>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for k,(f,t,e) in P.items():
            if not os.path.exists(f+'.exr'):print('missing',f);continue
            a=dev(rd(f+'.exr'),e);a=cv2.resize(a.astype(np.float32),(2382,3369),interpolation=cv2.INTER_LANCZOS4)
            if f=='F_home':        # the windows stay razor sharp
                pass
            L=a.max(-1,keepdims=True);u=np.clip((L-.08)/.42,0,1);a=a*(.74+.26*u*u*(3-2*u)) if f in('F_ember','F_loved','F_liebe','F_home') else a
            y=np.linspace(0,1,3369,dtype=np.float32)[:,None,None];sh=1-.55*np.clip((y-.80)/.2,0,1)**1.3;a=a*sh
            if f=='F_home':L=a.max(-1,keepdims=True);a=a*(1+.45*np.clip(1-L/.35,0,1))
            a=np.clip(a+np.random.default_rng(1).normal(0,.0055,(3369,2382,1)),0,1)
            for tall in(0,1):
                H=1123 if not tall else 1262;n=(1262-1123)*3;c=a if not tall else (np.vstack([a,a[::-1][:n]]) if f in('F_pin','F_door') else np.vstack([a,np.repeat(cv2.GaussianBlur(a[-60:].mean(0,keepdims=True).astype(np.float32),(301,1),0),n,0)+np.random.default_rng(2).normal(0,.0055,(n,2382,1))]))
                c=np.clip(c,0,1)
                cv2.imwrite('_b.png',(c[...,::-1]*255+.5).astype(np.uint8));pg=await b.new_page(viewport={'width':794,'height':H},device_scale_factor=3)
                q='<img class=q src=qrc.svg>' if f!='F_home' else '<div class=sc>The light is the code.<br>Scan it.</div>'
                open('_.html','w').write('<!doctype html>'+CSS%(H,H)+f'<div class=card><img class=b src=_b.png><div class="lg wm"><img src=logo.svg><span>After<b>glow</b></span></div><div class=l>{t}</div>{q}</div>')
                await pg.goto('file:///home/claude/posters/_.html');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(250);await pg.screenshot(path=f'v2/{"tall " if tall else "Afterglow poster "}{k}.png');await pg.close()
        await b.close()
asyncio.run(main())
