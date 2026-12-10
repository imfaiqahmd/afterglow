import re
g=open('gen_posts.py').read()
head_code=g.split("cards=[]")[0]
exec(head_code)   # defines head
def rings(n=9,maxr=470):
    o=''
    for k in range(n):
        r=maxr*(k+1)/n
        a=0.55*(1-k/n)**1.4
        o+=f'<div class=rings style="width:{2*r}px;height:{2*r}px;border:1.5px solid rgba(251,191,36,{a:.2f})"></div>'
    return o
cards=[]
def card(name,inner):
    cards.append(f'<div class="card" id="{name}"><div class=bg></div><div class=grid>{inner}</div><div class=grain style="background:url(grain.svg);opacity:.3"></div></div>')
IMG='../../gallery/img/'
def foot(cap=''):
    return ('<div class=t><div class=pad style="display:flex;align-items:center;justify-content:space-between;padding:0 44px">'
      '<div class="logo wm" style="font-size:38px"><img src=logo.svg><span>After<b>glow</b></span></div>'
      +(f'<div class="mono" style="font-size:15px;color:#a9a597">{cap}</div>' if cap else '')+
      '<div style="font-size:30px;font-weight:500;color:#fbbf24">Link in bio →</div></div></div>')
def photo_post(name,src,w,h,label,head,sub=''):
    ph=round(1008*h/w)
    card(name,f'<style>#{name} .grid{{grid-template-rows:{ph}px 1fr 140px}}</style>'
     f'<div class=t style="background:#000 url({src}) center/100% 100% no-repeat"><div class=pad style="padding:0"></div></div>'
     f'<div class=t><div style="position:absolute;inset:0;background:radial-gradient(60% 80% at 0% 100%,rgba(251,191,36,.12),transparent 70%)"></div><div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 52px"><div class="lab mono">{label}</div><h3 style="font-size:84px;line-height:1.02;margin-top:18px">{head}</h3>'+(f'<p style="font-size:28px;margin-top:16px">{sub}</p>' if sub else '')+'</div></div>'+foot())
photo_post('s01',IMG+'mock-sticker-pole-circle.jpg',1344,756,'Afterglow stickers','Stick a memory<br><em>where it happened.</em>','Scan the QR. The story opens.')
photo_post('s02',IMG+'mock-sticker-pole-rounded.jpg',1344,756,'On the street','Every corner<br><em>holds someone.</em>','A sticker turns a place into a memory.')
photo_post('s03',IMG+'sticker-night-peel.jpg',2400,1500,'Peel · stick · scan','Small enough for<br><em>a lamppost.</em>','Big enough for a whole life.')
photo_post('s04',IMG+'mock-silhouette-lightbox.jpg',1600,1070,'Out in the city','A bus stop.<br><em>A memory.</em>','Posters that send you to the map.')
photo_post('s05',IMG+'mock-silhouette-cat-rain.jpg',1600,1200,'For every bond','Not only<br><em>people.</em>','The ones with paws leave their light too.')
photo_post('s06',IMG+'mock-silhouette-dog-city.jpg',2160,1440,'Walks we still take','Still on<br><em>the same route.</em>','Leave a light where you walked together.')
photo_post('s07',IMG+'remembrance-kit-flatlay.jpg',2400,1800,'Remembrance kit','For the people who<br><em>remember together.</em>','A card, a letter and a private map.')
photo_post('s08',IMG+'remembrance-box-open.jpg',2304,1728,'Remembrance kit','Open it<br><em>together.</em>','Family and friends add their own memories.')
photo_post('s09','../mockups/banner-in-browser.jpg',2400,1650,'On any screen','Open it. <em>Light one.</em>','No app. No sign-up. English and Deutsch.')
# s10 light it up
card('s10','<style>#s10 .grid{grid-template-rows:1fr 150px}</style>'
 '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(55% 45% at 50% 38%,rgba(251,191,36,.22),transparent 70%)"></div>'
 '<div style="position:absolute;inset:0;top:-120px">'+rings(10,560)+'</div>'
 '<div class=rings style="top:36%;width:300px;height:300px;background:radial-gradient(circle at 36% 30%,#fff7d6,#fbbf24 58%,#d98a0b);box-shadow:0 0 140px 50px rgba(251,191,36,.35)"></div>'
 '<svg style="position:absolute;left:50%;top:36%;transform:translate(-50%,-50%)" width=110 height=110 viewBox="0 0 24 24" fill="#1a1204" stroke="#1a1204" stroke-width="1.6" stroke-linejoin="round"><path d="M12 3c3 3.500 5 6 5 9a5 5 0 0 1-10 0c0-1.800.8-3 2-4 .2 1.500.8 2 1.500 2.300C10 8 10.500 5.500 12 3z"/></svg>'
 '<div class=pad><div class="lab mono">Together</div></div>'
 '<div style="position:absolute;left:50px;right:50px;bottom:60px"><div class=q style="font-size:104px;letter-spacing:-.025em">One tap.<br><span style="color:#fbbf24">One more flame.</span></div>'
 '<div style="display:flex;align-items:center;gap:22px;margin-top:34px"><div style="height:84px;padding:0 44px;border-radius:99px;background:radial-gradient(120% 220% at 30% 0%,#fff0b3 0,#fcd34d 38%,#fbbf24 62%,#e89a0c 100%);color:#1a1204;font-weight:600;font-size:30px;display:flex;align-items:center;box-shadow:0 0 40px rgba(251,191,36,.45)">Light it up · 33 lit</div><div style="font-size:26px;color:#a9a597;font-weight:300">Show you were here too.</div></div></div></div>'+foot())
# s11 bilingual
card('s11','<style>#s11 .grid{grid-template-rows:1fr 1fr 140px}</style>'
 '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(60% 70% at 100% 0%,rgba(251,191,36,.14),transparent 70%)"></div><div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 52px"><div class="lab mono">Deutsch</div><div class=q style="font-size:96px;margin-top:20px;letter-spacing:-.02em">Erinnerungen<br>brauchen <span style="color:#fbbf24">keine Übersetzung.</span></div></div></div>'
 '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(60% 70% at 0% 100%,rgba(251,191,36,.14),transparent 70%)"></div><div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 52px"><div class="lab mono">English</div><div class=q style="font-size:96px;margin-top:20px;letter-spacing:-.02em">Memories don’t<br>need <span style="color:#fbbf24">translating.</span></div></div></div>'+foot('EN · DE'))
# s12 finish sentence
card('s12','<style>#s12 .grid{grid-template-rows:1fr 150px}</style>'
 '<div class=t><div style="position:absolute;inset:0;top:60px">'+rings(11,640)+'</div><div style="position:absolute;inset:0;background:radial-gradient(50% 40% at 50% 45%,rgba(251,191,36,.16),transparent 70%)"></div>'
 '<div class=pad><div class="lab mono">Finish the sentence</div></div>'
 '<div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center"><div class=q style="font-size:230px;letter-spacing:-.03em;color:#fbbf24">I still</div><div style="font-size:92px;color:#f4f1e8;letter-spacing:.14em;margin-top:10px;font-weight:300">. . .</div></div>'
 '<div style="position:absolute;left:50px;right:50px;bottom:56px;text-align:center;font-size:34px;color:#cfcabb;font-weight:300">Write yours in the comments. Or on the map.</div></div>'+foot())
# s13 bus stop portrait
card('s13','<style>#s13 .grid{grid-template-columns:1fr 1fr;grid-template-rows:742px 1fr 140px}</style>'
 '<div class=t style="background:#000 url(../../gallery/img/poster-bus-stop.jpg) center/100% 100% no-repeat"></div>'
 '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(70% 60% at 100% 100%,rgba(251,191,36,.14),transparent 70%)"></div><div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 40px"><div class="lab mono">While you wait</div><h3 style="font-size:78px;line-height:1.02;margin-top:20px">Wait for<br>the bus.<br><em>Remember<br>someone.</em></h3></div></div>'
 '<div class=t style="grid-column:1/3"><div class=pad style="display:flex;align-items:center;padding:0 52px"><div style="font-size:46px;color:#cfcabb;font-weight:300;line-height:1.3">Posters that turn a quiet moment into <b style="color:#fbbf24;font-weight:500">a place on the map.</b></div></div></div>'
 +foot().replace('<div class=t>','<div class=t style="grid-column:1/3">',1))
open('singles.html','w').write(head+'\n'.join(cards))
print(len(cards))
