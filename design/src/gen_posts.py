s=open('carousel.html').read()
head=s.split('<!-- ============ 1')[0]
nf=open('nfc_carousel.html').read()
extra=nf.split('</style>')[0].split('.cardimg{')[1]
head=head.rstrip()[:-len('</style>')]+'\n.cardimg{'+extra+'''
.rings{position:absolute;left:50%;top:50%;border-radius:50%;transform:translate(-50%,-50%)}
.q{font-family:LoraI;font-style:italic;color:#f4f1e8;line-height:1.12;letter-spacing:-.01em}
.chip2{display:inline-flex;align-items:center;gap:16px;font-size:31px;padding:16px 28px 16px 20px;border-radius:99px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}
.chip2 i{width:24px;height:24px;border-radius:50%;border:3px solid #fff;background:var(--c);box-shadow:0 0 18px 4px var(--c)}
.mb{border-radius:44px 44px 12px 44px;border:2px solid rgba(251,191,36,.55);background:linear-gradient(160deg,rgba(251,191,36,.18),rgba(251,191,36,.05));padding:38px 48px;font-weight:400;letter-spacing:-.03em;line-height:1.06;color:#f4f1e8;box-shadow:0 0 70px rgba(251,191,36,.12)}
.sticker{position:absolute;filter:drop-shadow(0 24px 40px rgba(0,0,0,.65)) drop-shadow(0 0 50px rgba(251,191,36,.12))}
</style>
'''
cards=[]
def card(name,cls,inner):
    inner=inner.replace(f'.{cls} .grid',f'#{name} .grid')
    cards.append(f'<div class="card {cls}" id="{name}"><div class=bg></div><div class=grid>{inner}</div><div class=grain style="background:url(grain.svg);opacity:.3"></div></div>')
def rings(n=9,maxr=470):
    o=''
    for k in range(n):
        r=maxr*(k+1)/n
        a=0.55*(1-k/n)**1.4
        o+=f'<div class=rings style="width:{2*r}px;height:{2*r}px;border:1.5px solid rgba(251,191,36,{a:.2f})"></div>'
    return o
def pinorb(col):
    return f'<div class=rings style="width:420px;height:420px;background:radial-gradient(circle,{col}66,transparent 68%)"></div><div class=rings style="width:92px;height:92px;border:3px solid {col};background:radial-gradient(circle,{col} 0 17%,transparent 19%),radial-gradient(circle,{col}55,transparent 70%);box-shadow:0 0 70px 18px {col}55"></div>'
PILL='display:flex;align-items:center;gap:14px;height:96px;padding:0 40px;border-radius:99px;background:radial-gradient(120% 220% at 30% 0%,#fff0b3 0,#fcd34d 38%,#fbbf24 62%,#e89a0c 100%);color:#1a1204;font-weight:600;font-size:34px;box-shadow:0 0 50px rgba(251,191,36,.45)'
JN=[('NEW YORK','15 MIN AGO','40.71° N · 74.00° W','We never finished<br>that game.','#ff8a3d','Friend'),
    ('FRANKFURT','10 MIN AGO','50.11° N · 8.68° E','I found your handwriting in an old book.','#2fd08a','Grandmother'),
    ('OSAKA','2 MIN AGO','34.70° N · 135.50° E','I cooked your recipe.<br>It tasted like home.','#a78bfa','Mother'),
    ('LAHORE','JUST NOW','31.55° N · 74.35° E','I said “see you tomorrow.” I didn’t know.','#fbbf24','Father')]
card('jn1','jn','<style>.jn .grid{grid-template-rows:760px 1fr 190px}</style>'
 '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(60% 50% at 50% 45%,rgba(251,191,36,.16),transparent 70%)"></div>'
 '<div style="position:absolute;inset:0">'+rings(10,560)+'</div>'
 '<div class=pin style="--c:#ff8a3d;left:180px;top:210px"></div><div class=pin style="--c:#2fd08a;left:700px;top:160px"></div><div class=pin style="--c:#a78bfa;left:790px;top:480px"></div><div class=pin style="--c:#fbbf24;left:300px;top:520px"></div>'
 '<div class=pad><div class="logo wm"><img src=logo.svg><span>After<b>glow</b></span></div></div><div class=pg><b>01</b> / 05</div></div>'
 '<div class=t><div class=pad style="padding-top:34px"><div class="lab mono">Right now</div><h3 style="font-size:84px;line-height:1.02;margin-top:20px">Somewhere,<br>someone <em>just lit a light.</em></h3></div></div>'
 '<div class=t><div class=pad><div class=sw><div class=dots><i class=on></i><i></i><i></i><i></i><i></i></div><div style="font-size:30px;font-weight:300;color:#cfcabb">Four lights from today. Swipe.</div></div></div></div>')
for i,(city,when,co,txt,col,rel) in enumerate(JN):
    n=i+2; last=i==3
    if last:
        bottom='<div class=t><div class=pad style="display:flex;align-items:center;justify-content:space-between;padding:0 44px"><span class=chip2 style="--c:%s"><i></i>%s</span><span style="font-size:27px;color:#e8e3d3;font-weight:500">Leave yours · <b style=color:#fbbf24>link in bio</b></span></div></div>'%(col,rel)
    else:
        bottom='<div class=t><div class=pad style="display:flex;align-items:center;gap:22px;padding:0 44px"><span class=chip2 style="--c:%s"><i></i>%s</span><span style="font-size:27px;color:#a9a597;font-weight:300">left a light</span></div></div>'%(col,rel)
    fs=86 if len(txt)<45 else 76
    card(f'jn{n}','jn',
     '<style>.jn .grid{grid-template-rows:560px 1fr 190px}</style>'
     f'<div class=t><div style="position:absolute;inset:0;background:radial-gradient(55% 55% at 50% 52%,{col}2e,transparent 70%)"></div>'
     f'<div style="position:absolute;inset:0;top:30px">{rings(8,430)}</div><div style="position:absolute;inset:0;top:30px">{pinorb(col)}</div>'
     f'<div class=pad style="padding:40px 44px"><div class="lab mono" style="color:{col}">{when}</div><div style="font-size:62px;font-weight:700;letter-spacing:.1em;margin-top:12px;color:{col};text-shadow:0 0 36px {col}66">{city}</div></div>'
     f'<div class=pg><b>0{n}</b> / 05</div><div class="mono" style="position:absolute;left:44px;bottom:36px;font-size:17px;color:#8e8a7c;letter-spacing:.2em">{co}</div></div>'
     f'<div class=t><div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 52px"><div class="q" style="font-size:{fs}px">{txt}</div></div></div>'+bottom)
UN=['Happy birthday, Dad.','I still call your number.','I kept your jacket.']
for i,m in enumerate(UN):
    n=i+1
    card(f'un{n}','un','<style>.un .grid{grid-template-rows:210px 1fr 200px}</style>'
     f'<div class=t><div class=pad style="display:flex;align-items:center;gap:26px;padding:0 44px"><div style="width:110px;height:110px;border-radius:50%;border:3px solid #fbbf24;background:rgba(251,191,36,.1);display:flex;align-items:center;justify-content:center;font-size:58px;font-weight:600;color:#fbbf24">D</div><div><div style="font-size:54px;font-weight:500;letter-spacing:-.02em">Dad</div><div style="font-size:26px;color:#a9a597;font-weight:300;margin-top:4px">Last seen 6 months ago</div></div></div><div class=pg><b>0{n}</b> / 04</div></div>'
     '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(60% 50% at 70% 60%,rgba(251,191,36,.12),transparent 70%)"></div><div style="position:absolute;left:44px;right:44px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:flex-end;gap:26px">'
     '<div class="mono" style="font-size:16px;color:#8e8a7c;align-self:center">Typed, never sent</div>'
     f'<div class=mb style="font-size:{104 if len(m)<22 else 92}px">{m}</div></div></div>'
     '<div class=t><div class=pad style="display:flex;align-items:center;justify-content:space-between;padding:0 48px"><div style="font-size:42px;font-weight:300;letter-spacing:-.02em">Not <em style="font-family:LoraI;color:#fbbf24;font-weight:400">delivered.</em></div><div class=dots>'+''.join('<i class=on></i>' if k==i else '<i></i>' for k in range(4))+'</div></div></div>')
card('un4','un','<style>.un .grid{grid-template-rows:1fr 250px}</style>'
 '<div class=t><div style="position:absolute;inset:0">'+rings(9,640)+'</div><div style="position:absolute;inset:0;background:radial-gradient(50% 40% at 50% 45%,rgba(251,191,36,.18),transparent 70%)"></div>'
 '<div class=pad><div class="logo wm"><img src=logo.svg><span>After<b>glow</b></span></div></div><div class=pg><b>04</b> / 04</div>'
 '<div style="position:absolute;left:50px;right:50px;bottom:64px"><div class=q style="font-size:112px;letter-spacing:-.025em;color:#f4f1e8">Say it<br><span style="color:#fbbf24">somewhere.</span></div><div style="font-size:30px;color:#cfcabb;font-weight:300;margin-top:26px">Put the message on the map. No reply needed.</div></div></div>'
 f'<div class=t><div class=pad style="display:flex;align-items:center;justify-content:space-between;padding:0 44px"><div style="{PILL}">Link in bio</div><div style="font-size:25px;color:#cfcabb;font-weight:300">imfaiqahmd<b style="color:#fbbf24;font-weight:500">.github.io</b>/afterglow</div></div></div>')
card('bd1','bd','<style>.bd .grid{grid-template-columns:1fr 1fr;grid-template-rows:700px 1fr 200px}</style>'
 '<div class=t style="grid-column:1/3"><div style="position:absolute;inset:0;background:radial-gradient(50% 50% at 50% 50%,rgba(251,191,36,.18),transparent 70%)"></div>'
 '<div style="position:absolute;left:50%;top:50%;width:560px;height:520px;transform:translate(-50%,-50%);border-radius:48px;border:2px solid rgba(251,191,36,.35);background:#14141a;box-shadow:0 0 90px rgba(251,191,36,.2);overflow:hidden">'
 '<div style="height:130px;background:linear-gradient(#2b2108,#1d1706);display:flex;align-items:center;justify-content:center"><span class=mono style="font-size:34px;color:#fbbf24;letter-spacing:.5em;padding-left:.5em">March</span></div>'
 '<div style="height:390px;display:flex;align-items:center;justify-content:center;font-size:330px;font-weight:800;letter-spacing:-.05em;color:#f4f1e8;position:relative">14<div style="position:absolute;left:0;right:0;top:50%;height:3px;background:#000"></div></div></div>'
 '<div class=pad><div class="lab mono">A date that stays</div></div></div>'
 '<div class=t style="grid-column:1/3"><div class=pad style="display:flex;align-items:center;padding:0 52px"><div class=q style="font-size:80px">Today would have been Uncle Arthur’s <span style="color:#fbbf24">64th birthday.</span></div></div></div>'
 '<div class=t><div class=pad style="display:flex;align-items:center;padding:0 44px"><span class=chip2 style="--c:#2fd08a"><i></i>Nephew · Jonas</span></div></div>'
 '<div class=t><div class=pad style="display:flex;align-items:center;padding:0 44px"><div class=q style="font-size:42px;line-height:1.15">I wore your<br>watch today.</div></div></div>')
def st(path,w,x,y,rot): return f'<img class=sticker src="../stickers/{path}" style="width:{w}px;left:{x}px;top:{y}px;transform:rotate({rot}deg)">'
card('sk1','sk','<style>.sk .grid{grid-template-columns:1fr 1fr;grid-template-rows:640px 1fr 190px}</style>'
 '<div class=t style="grid-column:1/3"><div style="position:absolute;inset:0;background:radial-gradient(60% 55% at 50% 50%,rgba(251,191,36,.16),transparent 70%)"></div>'
 +st('circle/sticker-circle-2-hands.png',470,60,60,-8)+st('circle/sticker-circle-3-ring-text.png',470,470,170,7)+
 '<div class=pad><div class="lab mono">Afterglow stickers</div></div></div>'
 '<div class=t style="grid-column:1/3"><div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 52px"><h3 style="font-size:92px;line-height:1.02;margin:0">Leave a light<br><em>where it happened.</em></h3><p style="font-size:30px;margin-top:24px">A sticker with a QR code that opens a memory.</p></div></div>'
 '<div class=t><div class=pad style="display:flex;align-items:center;padding:0 44px"><div class="logo wm" style="font-size:40px"><img src=logo.svg><span>After<b>glow</b></span></div></div></div>'
 '<div class=t><div class=pad style="display:flex;align-items:center;justify-content:center;padding:0 30px"><div style="font-size:32px;font-weight:500">Link in bio <b style="color:#fbbf24">→</b></div></div></div>')
card('qt1','qt','<style>.qt .grid{grid-template-rows:1fr 190px}</style>'
 '<div class=t><div style="position:absolute;inset:0;top:-80px">'+rings(12,720)+'</div><div class=rings style="top:42%;width:260px;height:260px;background:radial-gradient(circle at 38% 32%,#fff7d6,#fbbf24 58%,#d98a0b);box-shadow:0 0 120px 40px rgba(251,191,36,.35)"></div>'
 '<div class=pad><div class="logo wm"><img src=logo.svg><span>After<b>glow</b></span></div></div>'
 '<div style="position:absolute;left:50px;right:50px;bottom:62px"><div class=q style="font-size:94px;letter-spacing:-.025em">The people we miss<br>don’t need a monument.<br><span style="color:#fbbf24">Just a light.</span></div></div></div>'
 '<div class=t><div class=pad style="display:flex;align-items:center;justify-content:space-between;padding:0 44px"><div class="mono" style="font-size:18px;color:#a9a597">Light a memory · Leave it on the map</div><div style="font-size:30px;font-weight:500;color:#fbbf24">Link in bio</div></div></div>')
card('sg1','sg','<style>.sg .grid{grid-template-rows:1fr 500px}</style>'
 '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 0%,rgba(251,191,36,.12),transparent 70%)"></div>'
 '<div class=pad style="display:flex;flex-direction:column;justify-content:center"><div class="lab mono">Music</div><h3 style="font-size:132px;line-height:1;margin-top:30px">What song<br><em>brings them back?</em></h3></div></div>'
 '<div class=t><div class=pad style="padding:44px"><div style="height:100%;border-radius:36px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);padding:36px;display:flex;gap:36px;align-items:center">'
 '<div style="width:280px;height:280px;border-radius:32px;background:#d3425f;display:flex;align-items:center;justify-content:center;flex:none"><i style="width:150px;height:150px;border-radius:50%;background:#1e1a3a;display:block"></i></div>'
 '<div style="flex:1;min-width:0"><div style="font-size:26px;color:#1ed760;font-weight:600">● Spotify</div><div style="font-size:56px;font-weight:500;letter-spacing:-.02em;margin-top:10px;line-height:1.05">The song they loved</div><div style="font-size:28px;color:#a9a597;font-weight:300;margin-top:10px">Tell us in the comments</div>'
 '<div style="height:8px;border-radius:4px;background:rgba(255,255,255,.18);margin-top:34px;position:relative"><div style="position:absolute;left:0;top:0;bottom:0;width:38%;border-radius:4px;background:#fff"></div></div></div></div></div></div>')
open('posts.html','w').write(head+'\n'.join(cards))
print(len(cards))
