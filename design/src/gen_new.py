g=open('gen_posts.py').read()
exec(g.split("cards=[]")[0])
def rings(n=9,maxr=470,c='251,191,36'):
    o=''
    for k in range(n):
        r=maxr*(k+1)/n; a=0.55*(1-k/n)**1.4
        o+=f'<div class=rings style="width:{2*r}px;height:{2*r}px;border:1.5px solid rgba({c},{a:.2f})"></div>'
    return o
cards=[]
def card(name,inner,cls=''):
    cards.append(f'<div class="card {cls}" id="{name}"><div class=bg></div><div class=grid>{inner}</div><div class=grain style="background:url(grain.svg);opacity:.3"></div></div>')
def foot(mid=''):
    return ('<div class=t><div class=pad style="display:flex;align-items:center;justify-content:space-between;padding:0 44px">'
      '<div class="logo wm" style="font-size:38px"><img src=logo.svg><span>After<b>glow</b></span></div>'
      +(f'<div class="mono" style="font-size:15px;color:#a9a597">{mid}</div>' if mid else '')+
      '<div style="font-size:30px;font-weight:500;color:#fbbf24">Link in bio →</div></div></div>')
GOLDGLOW=lambda x,y:f'<div style="position:absolute;inset:0;background:radial-gradient(55% 45% at {x}% {y}%,rgba(251,191,36,.16),transparent 70%)"></div>'
# n01 things you can leave
items=[('A name','M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0'),('A street','M5 21L9 3M19 21L15 3M12 6v3M12 12v3M12 18v3'),('A song','M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0z'),('A recipe','M4 10h16v6a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4zM2 10h20M8 6c0-1 1-1 1-2M12 6c0-1 1-1 1-2M16 6c0-1 1-1 1-2'),('A sentence','M4 20l1-4L16.500 4.500a2.100 2.100 0 0 1 3 3L8 19z'),('A laugh','M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM8 14c1 2 2.500 3 4 3s3-1 4-3M9 9.500v.5M15 9.500v.5')]
tiles=''.join(f'<div class=t><div class=pad style="display:flex;flex-direction:column;justify-content:space-between;padding:34px 36px"><svg width=58 height=58 viewBox="0 0 24 24" fill="none" stroke="#fbbf24" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg><div style="font-size:46px;font-weight:500;letter-spacing:-.02em">{t}</div></div></div>' for t,p in items)
card('n01','<style>#n01 .grid{grid-template-columns:1fr 1fr;grid-template-rows:390px 1fr 1fr 1fr 130px}</style>'
 '<div class=t style="grid-column:1/3">'+GOLDGLOW(0,0)+'<div class=pad style="display:flex;flex-direction:column;justify-content:center"><div class="lab mono">On the map</div><h3 style="font-size:92px;line-height:1.02;margin-top:18px">What can you<br><em>leave behind?</em></h3></div></div>'+tiles+foot().replace('<div class=t>','<div class=t style="grid-column:1/3">',1))
# n02 coordinates
card('n02','<style>#n02 .grid{grid-template-rows:1fr 380px 140px}</style>'
 '<div class=t><div style="position:absolute;inset:0;top:-60px">'+rings(10,600)+'</div>'
 '<div class=pad><div class="lab mono">Every memory has coordinates</div></div>'
 '<div style="position:absolute;left:50px;right:50px;top:50%;transform:translateY(-52%)"><div style="font-size:164px;font-weight:200;letter-spacing:-.05em;line-height:.96;color:#f4f1e8">48.8584° N<br><span style="color:#fbbf24">2.2945° E</span></div></div></div>'
 '<div class=t><div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 52px"><div class="mono" style="font-size:16px;color:#8e8a7c;margin-bottom:22px">Paris, France · June 2021</div><div class=q style="font-size:70px">“Under the Eiffel Tower where we promised forever.”</div></div></div>'+foot())
# n03 memory colours
cols=[('#ff6b57','Mother'),('#6f8cff','Father'),('#2fd08a','Friend'),('#a78bfa','Mentor'),('#ff8a3d','Cousin'),('#fbbf24','Teacher')]
ct=''.join(f'<div class=t><div style="position:absolute;inset:0;background:radial-gradient(70% 55% at 50% 38%,{c}33,transparent 70%)"></div><div class=rings style="top:38%;width:190px;height:190px;border:4px solid {c};background:radial-gradient(circle,{c} 0 14%,transparent 16%),radial-gradient(circle,{c}66,transparent 70%);box-shadow:0 0 90px 22px {c}44"></div><div style="position:absolute;left:0;right:0;bottom:34px;text-align:center;font-size:42px;font-weight:500;letter-spacing:-.01em">{n}</div></div>' for c,n in cols)
card('n03','<style>#n03 .grid{grid-template-columns:1fr 1fr;grid-template-rows:260px 1fr 1fr 1fr 130px}</style>'
 '<div class=t style="grid-column:1/3"><div class=pad style="display:flex;flex-direction:column;justify-content:center"><div class="lab mono">Relations</div><h3 style="font-size:78px;margin-top:14px">Every bond has <em>a colour.</em></h3></div></div>'+ct+foot().replace('<div class=t>','<div class=t style="grid-column:1/3">',1))
# n04 clocks
def clock(h,m):
    import math
    ah=math.radians((h%12+m/60)*30-90); am=math.radians(m*6-90)
    hx,hy=150+70*math.cos(ah),150+70*math.sin(ah); mx,my=150+105*math.cos(am),150+105*math.sin(am)
    ticks=''.join(f'<line x1="{150+128*math.cos(math.radians(i*30))}" y1="{150+128*math.sin(math.radians(i*30))}" x2="{150+140*math.cos(math.radians(i*30))}" y2="{150+140*math.sin(math.radians(i*30))}" stroke="#a9a597" stroke-width="3"/>' for i in range(12))
    return f'<svg width=300 height=300 viewBox="0 0 300 300"><circle cx=150 cy=150 r=146 fill="none" stroke="rgba(251,191,36,.45)" stroke-width="2"/>{ticks}<line x1=150 y1=150 x2="{hx}" y2="{hy}" stroke="#f4f1e8" stroke-width="9" stroke-linecap="round"/><line x1=150 y1=150 x2="{mx}" y2="{my}" stroke="#fbbf24" stroke-width="6" stroke-linecap="round"/><circle cx=150 cy=150 r=10 fill="#fbbf24"/></svg>'
cl=[('LAHORE','05:00',5,0),('BERLIN','01:00',1,0),('NEW YORK','19:00',7,0),('TOKYO','09:00',9,0)]
clt=''.join(f'<div class=t>{GOLDGLOW(50,45)}<div style="position:absolute;left:0;right:0;top:44px;display:flex;justify-content:center">{clock(h,m)}</div><div style="position:absolute;left:0;right:0;bottom:36px;text-align:center"><div style="font-size:60px;font-weight:300;letter-spacing:-.02em">{t}</div><div class=mono style="font-size:16px;color:#fbbf24;margin-top:8px">{n}</div></div></div>' for n,t,h,m in cl)
card('n04','<style>#n04 .grid{grid-template-columns:1fr 1fr;grid-template-rows:250px 1fr 1fr 130px}</style>'
 '<div class=t style="grid-column:1/3"><div class=pad style="display:flex;flex-direction:column;justify-content:center"><div class="lab mono">All at the same moment</div><h3 style="font-size:76px;margin-top:14px">Someone is thinking <em>of someone.</em></h3></div></div>'+clt+foot().replace('<div class=t>','<div class=t style="grid-column:1/3">',1))
# n05 which place
card('n05','<style>#n05 .grid{grid-template-rows:1fr 420px 140px}</style>'
 '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 30%,rgba(251,191,36,.18),transparent 70%)"></div>'
 '<div class=pad><div class="lab mono">A question</div></div>'
 '<div class=pin style="--c:#fbbf24;left:50%;top:150px;margin-left:-32px;transform:scale(1.6)"></div>'
 '<div style="position:absolute;left:50px;right:50px;bottom:60px"><div class=q style="font-size:112px;letter-spacing:-.025em">Which place would<br>you <span style="color:#fbbf24">pin first?</span></div></div></div>'
 '<div class=t><div class=pad style="padding:44px;display:flex;flex-direction:column;gap:18px;justify-content:center">'
 +''.join(f'<div style="display:flex;align-items:center;gap:26px;height:96px;border-radius:99px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);padding:0 34px;font-size:40px"><span class=mono style="font-size:18px;color:#fbbf24">0{i+1}</span>{t}</div>' for i,t in enumerate(['A kitchen','A street corner','A beach, a bench, a hospital waiting room…']))+'</div></div>'+foot('Tell us in the comments'))
# n06 say their name
card('n06','<style>#n06 .grid{grid-template-rows:1fr 140px}</style>'
 '<div class=t><div style="position:absolute;inset:0;top:30px">'+rings(13,740)+'</div><div style="position:absolute;inset:0;background:radial-gradient(40% 35% at 50% 50%,rgba(251,191,36,.2),transparent 70%)"></div>'
 '<div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center"><div class=q style="font-size:170px;letter-spacing:-.03em;color:#f4f1e8;line-height:1">Say<br>their name<br><span style="color:#fbbf24">today.</span></div><div style="font-size:32px;color:#a9a597;font-weight:300;margin-top:46px">Out loud. Once. That’s enough.</div></div></div>'+foot())
# n07 two maps
card('n07','<style>#n07 .grid{grid-template-columns:1fr 1fr;grid-template-rows:230px 760px 1fr 130px}</style>'
 '<div class=t style="grid-column:1/3"><div class=pad style="display:flex;flex-direction:column;justify-content:center"><div class="lab mono">Two kinds of map</div><h3 style="font-size:80px;margin-top:14px">Shared, <em>or just yours.</em></h3></div></div>'
 '<div class=t style="background:#07070a url(map_dark.jpg) -600px -120px/2000px auto"><div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(6,6,8,.97) 0,rgba(6,6,8,.4) 50%,rgba(6,6,8,.2))"></div><div class=pad style="padding:34px 36px"><div class="lab mono">Worldwide</div></div><div style="position:absolute;left:36px;right:36px;bottom:36px"><h3 style="font-size:50px;margin:0">The world map</h3><p style="font-size:25px;margin-top:10px">Anyone can light a memory.</p></div></div>'
 '<div class=t><div class=feat style="position:absolute;inset:10px;border-radius:32px;border:2px solid rgba(251,191,36,.85);background:radial-gradient(90% 80% at 100% 100%,rgba(251,191,36,.22),transparent 70%);box-shadow:0 0 50px rgba(251,191,36,.2)"></div><div class=pad style="padding:44px 46px"><div class="lab mono">Private</div></div><div style="position:absolute;left:46px;right:36px;bottom:44px"><h3 style="font-size:50px;margin:0">A Memory Circle</h3><p style="font-size:25px;margin-top:10px">Only your people.</p></div><div style="position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center">'+''.join(f'<i style="width:96px;height:96px;border-radius:50%;border:6px solid #15130c;margin-left:-22px;background:{c}"></i>' for c in ['#2fd08a','#6f8cff','#a78bfa','#ff6b57'])+'</div><div style="position:absolute;right:40px;top:40px;width:84px;height:84px;border-radius:26px;background:linear-gradient(135deg,#fcd34d,#d98a0b);display:flex;align-items:center;justify-content:center"><svg width=42 height=42 viewBox="0 0 24 24" fill="none" stroke="#1a1204" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2.500"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></div></div>'
 '<div class=t><div class=pad style="display:flex;align-items:center;justify-content:center;padding:0 30px"><div style="font-size:30px;color:#cfcabb;font-weight:300;text-align:center;line-height:1.35">See everyone’s lights,<br>and add yours.</div></div></div>'
 '<div class=t><div class=pad style="display:flex;align-items:center;justify-content:center;padding:0 30px"><div style="font-size:30px;color:#cfcabb;font-weight:300;text-align:center;line-height:1.35">Share by link or QR.<br>Comments live here.</div></div></div>'+foot().replace('<div class=t>','<div class=t style="grid-column:1/3">',1))
# n08 songs time machines
card('n08','<style>#n08 .grid{grid-template-rows:1fr 150px}</style>'
 '<div class=t><div style="position:absolute;left:50%;top:40%;width:0;height:0">'+''.join(f'<div class=rings style="width:{2*r}px;height:{2*r}px;border:{3 if k%4==0 else 1.5}px solid rgba(251,191,36,{0.12+0.03*(k%4==0)})"></div>' for k,r in enumerate(range(120,640,22)))+'</div>'
 '<div class=rings style="top:40%;width:250px;height:250px;background:radial-gradient(circle at 36% 30%,#fff7d6,#fbbf24 58%,#d98a0b);box-shadow:0 0 120px 40px rgba(251,191,36,.3)"></div><div class=rings style="top:40%;width:26px;height:26px;background:#1a1204"></div>'
 '<div class=pad><div class="lab mono">Music</div></div>'
 '<div style="position:absolute;left:50px;right:50px;bottom:58px"><div class=q style="font-size:108px;letter-spacing:-.025em">Songs are<br><span style="color:#fbbf24">time machines.</span></div><div style="font-size:30px;color:#cfcabb;font-weight:300;margin-top:24px">Attach one to a memory and press play.</div></div></div>'+foot('Spotify'))
# n09 day or night
def mini(bg,fg,mut,acc,border):
    return f'<div style="position:absolute;left:36px;right:36px;top:50%;transform:translateY(-44%);border-radius:34px;background:{bg};border:1px solid {border};padding:34px;overflow:hidden"><div style="font-family:PM;font-size:13px;letter-spacing:.2em;color:{acc};text-transform:uppercase">Wife</div><div style="font-size:50px;font-weight:600;color:{fg};margin-top:14px;letter-spacing:-.02em">Arthur &amp; Claire</div><div style="font-size:21px;color:{mut};margin-top:8px">Paris, France · June 2021</div><div style="margin-top:26px;border-radius:22px;background:{"rgba(255,255,255,.07)" if bg[1]=="1" else "rgba(0,0,0,.05)"};padding:22px;font-size:26px;line-height:1.35;color:{fg}">“Under the Eiffel Tower where we promised forever.”</div><div style="margin-top:26px;display:flex;align-items:center;gap:12px;color:{mut};font-size:22px;padding-bottom:6px"><span style="width:16px;height:16px;border-radius:50%;background:{acc};box-shadow:0 0 14px {acc}"></span>41 lights lit</div></div>'
card('n09','<style>#n09 .grid{grid-template-columns:1fr 1fr;grid-template-rows:250px 1fr 130px}</style>'
 '<div class=t style="grid-column:1/3"><div class=pad style="display:flex;flex-direction:column;justify-content:center"><div class="lab mono">Day or night</div><h3 style="font-size:82px;margin-top:14px">It <em>still glows.</em></h3></div></div>'
 '<div class=t>'+GOLDGLOW(50,30)+'<div class=pad style="padding:34px 36px"><div class="lab mono">Dark</div></div>'+mini('#14141a','#f4f1e8','#a9a597','#fbbf24','rgba(255,255,255,.1)')+'</div>'
 '<div class=t style="background:#f6f1e3;border-color:rgba(0,0,0,.1)"><div class=pad style="padding:34px 36px"><div class="lab mono" style="color:#b9770e">Light</div></div>'+mini('#fffdf6','#1a1204','#6b6556','#d98a0b','rgba(0,0,0,.12)')+'</div>'+foot().replace('<div class=t>','<div class=t style="grid-column:1/3">',1))
# n10 three numerals
rows=[('1','Search a place'),('2','Place your pin'),('3','Write your words')]
rt=''.join(f'<div class=t>{GOLDGLOW(8,50)}<div class=pad style="display:flex;align-items:center;gap:40px;padding:0 50px"><div style="font-size:300px;font-weight:200;letter-spacing:-.06em;line-height:.8;color:#fbbf24;width:190px;text-align:center;text-shadow:0 0 60px rgba(251,191,36,.35)">{n}</div><div style="font-size:60px;font-weight:300;letter-spacing:-.02em">{t}</div></div></div>' for n,t in rows)
card('n10','<style>#n10 .grid{grid-template-rows:180px 1fr 1fr 1fr 130px}</style>'
 '<div class=t><div class=pad style="display:flex;align-items:center"><h3 style="font-size:74px;margin:0">That’s <em>all it takes.</em></h3></div></div>'+rt+foot())
# n11 pause
card('n11','<style>#n11 .grid{grid-template-rows:1fr 140px}</style>'
 '<div class=t><div style="position:absolute;inset:0;top:-40px">'+rings(8,520)+'</div><div class=rings style="top:46%;width:90px;height:90px;background:radial-gradient(circle at 36% 30%,#fff7d6,#fbbf24 60%,#d98a0b);box-shadow:0 0 100px 36px rgba(251,191,36,.35)"></div>'
 '<div class=pad><div class="lab mono">A small pause</div></div>'
 '<div style="position:absolute;left:50px;right:50px;bottom:60px"><div class=q style="font-size:112px;letter-spacing:-.025em">Before you scroll,<br><span style="color:#fbbf24">think of one person.</span></div><div style="font-size:30px;color:#cfcabb;font-weight:300;margin-top:26px">Breathe in. Then keep going.</div></div></div>'+foot())
# n12 dictionary
card('n12','<style>#n12 .grid{grid-template-rows:1fr 140px}</style>'
 '<div class=t><div style="position:absolute;inset:0;background:radial-gradient(60% 40% at 100% 0%,rgba(251,191,36,.16),transparent 70%)"></div>'
 '<div class=pad style="padding:60px 56px"><div class="mono" style="font-size:17px;color:#fbbf24">Dictionary</div>'
 '<div style="font-family:LoraR;font-size:210px;font-weight:500;letter-spacing:-.03em;margin-top:60px;line-height:1">memory</div>'
 '<div style="display:flex;gap:26px;align-items:baseline;margin-top:20px"><span style="font-size:36px;color:#a9a597;font-weight:300">/ˈmem.ər.i/</span><span class=q style="font-size:36px;color:#fbbf24">noun</span></div>'
 '<div style="margin-top:70px;display:flex;gap:30px"><span style="font-family:PM;font-size:24px;color:#fbbf24;padding-top:14px">1.</span><div class=q style="font-size:84px;line-height:1.08">a place you can<br>go back to.</div></div>'
 '<div style="margin-top:70px;display:flex;gap:30px"><span style="font-family:PM;font-size:24px;color:#fbbf24;padding-top:6px">2.</span><div style="font-size:42px;color:#cfcabb;font-weight:300;line-height:1.25">see also: <b style="color:#fbbf24;font-weight:500">the map.</b></div></div></div></div>'+foot())
open('newposts.html','w').write(head+'\n'.join(cards));print(len(cards))
