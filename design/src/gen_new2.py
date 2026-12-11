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

def big(lab,html,sub='',glow=(50,35)):
    return ('<style></style><div class=t>'+GOLDGLOW(*glow)+'<div class=pad><div class="lab mono">'+lab+'</div></div>'
      '<div style="position:absolute;left:54px;right:54px;top:50%;transform:translateY(-50%)">'+html+('<div style="font-size:34px;color:#cfcabb;font-weight:300;margin-top:44px;line-height:1.3">'+sub+'</div>' if sub else '')+'</div></div>')
# n13 last words
card('n13','<style>#n13 .grid{grid-template-rows:1fr 140px}</style>'+big('The last thing I said','<div class=q style="font-size:190px;letter-spacing:-.035em;line-height:1">“See you<br>tomorrow.”</div>','Some sentences become the whole map.',(20,25))+foot())
# n14 3 am
card('n14','<style>#n14 .grid{grid-template-rows:1fr 140px}</style><div class=t><div style="position:absolute;inset:0;top:-80px">'+rings(9,520)+'</div>'+GOLDGLOW(50,30)+
 '<div class=pad><div class="lab mono">Somewhere right now</div></div>'
 '<div style="position:absolute;left:0;right:0;top:19%;text-align:center"><div style="font-size:330px;font-weight:200;letter-spacing:-.06em;line-height:.9;color:#fbbf24;text-shadow:0 0 80px rgba(251,191,36,.4)">3:07</div><div class=mono style="font-size:22px;color:#cfcabb;margin-top:10px">A.M. · ANYWHERE</div></div>'
 '<div style="position:absolute;left:54px;right:54px;bottom:60px"><div class=q style="font-size:96px;line-height:1.04;letter-spacing:-.02em">It is always <span style="color:#fbbf24">that hour</span> for someone, somewhere.</div></div></div>'+foot())
# n15 coordinates of ordinary places
rows=[('The kitchen table','51.5136° N, 7.4653° E'),('Bench by the river','50.1109° N, 8.6821° E'),('The 7:42 train','52.5200° N, 13.4050° E'),('Her balcony','31.5204° N, 74.3587° E')]
rt=''.join(f'<div style="padding:34px 0;border-bottom:1px solid rgba(255,255,255,.1)"><div style="font-size:64px;font-weight:300;letter-spacing:-.02em">{a}</div><div class=mono style="font-size:22px;color:#fbbf24;margin-top:10px">{b}</div></div>' for a,b in rows)
card('n15','<style>#n15 .grid{grid-template-rows:1fr 140px}</style><div class=t>'+GOLDGLOW(100,0)+'<div class=pad style="padding:60px 56px"><div class="lab mono">Places that matter</div><div class=q style="font-size:84px;margin:26px 0 30px;line-height:1.02">Not on any <span style="color:#fbbf24">guidebook.</span></div>'+rt+'</div></div>'+foot())
# n16 finish the sentence
card('n16','<style>#n16 .grid{grid-template-rows:1fr 140px}</style>'+big('Finish the sentence','<div class=q style="font-size:236px;letter-spacing:-.04em;line-height:.98">She<br>always<br><span style="color:#fbbf24">…</span></div>','Tell us in the comments. We read every one.',(30,60))+foot('Comments'))
# n17 bilingual
card('n17','<style>#n17 .grid{grid-template-rows:1fr 1fr 140px}</style>'
 '<div class=t>'+GOLDGLOW(0,0)+'<div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 56px"><div class="lab mono">English</div><div class=q style="font-size:122px;line-height:1;margin-top:20px">Remembering is <span style="color:#fbbf24">turning on a light.</span></div></div></div>'
 '<div class=t><div style="position:absolute;inset:0;border-top:1px solid rgba(255,255,255,.1)"></div>'+GOLDGLOW(100,100)+'<div class=pad style="display:flex;flex-direction:column;justify-content:center;padding:0 56px"><div class="lab mono">Deutsch</div><div class=q style="font-size:122px;line-height:1;margin-top:20px">Erinnern heißt, <span style="color:#fbbf24">ein Licht anzumachen.</span></div></div></div>'+foot())
# n18 ritual
card('n18','<style>#n18 .grid{grid-template-rows:1fr 140px}</style><div class=t><div style="position:absolute;inset:0;top:60px">'+rings(8,500)+'</div><div class=rings style="top:42%;width:80px;height:80px;background:radial-gradient(circle at 36% 30%,#fff7d6,#fbbf24 60%,#d98a0b);box-shadow:0 0 100px 36px rgba(251,191,36,.35)"></div>'
 '<div class=pad><div class="lab mono">Tonight</div></div><div style="position:absolute;left:54px;right:54px;bottom:60px"><div class=q style="font-size:128px;letter-spacing:-.03em;line-height:1">Light one<br>for <span style="color:#fbbf24">someone</span><br>you miss.</div><div style="font-size:30px;color:#cfcabb;font-weight:300;margin-top:30px">Takes a minute. Lasts a lot longer.</div></div></div>'+foot())
open('newposts2.html','w').write(head+'\n'.join(cards));print(len(cards))
