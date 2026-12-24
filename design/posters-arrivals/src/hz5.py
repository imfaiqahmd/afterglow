import sys,cv2,zxingcpp,numpy as np
from playwright.sync_api import sync_playwright
s=open('lay.py').read();c0=s[s.index("CSS='''")+7:s.index("'''",s.index("CSS='''")+8)]
P={'In every crowd':('umb','You still look for them<br>in every <em>crowd.</em>'),'Their favourite':('shop','You still almost buy<br>their <em>favourite.</em>'),'Arrivals':('arr','I’d still wait<br>for <em>you.</em>')}
with sync_playwright() as p:
    r=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,(f,t) in P.items():
        for tall,H,top,q,bot in(('',1123,150,82,50),('tall ',1262,186,96,64)):
            css=c0%(H,H)+f'<style>.h{{position:absolute;left:0;right:0;top:{top}px;text-align:center;font-size:47px;line-height:1.15;font-weight:300;letter-spacing:-.03em;color:#f3ead6}}.h em{{font-family:LoraI;font-style:italic;color:#fbbf24;letter-spacing:-.015em}}.c{{left:0;right:0;justify-content:center}}.k{{position:absolute;left:{397-q/2}px;bottom:{bot}px;width:{q}px;height:{q}px}}</style>'
            open('_h.html','w').write('<!doctype html>'+css+f'<div class=card><img class=b src=/home/claude/horizon/{f}_{"tall" if tall else "a4"}.png><div class="lg wm c"><img src=logo.svg><span>After<b>glow</b></span></div><div class=h>{t}</div><img class=k src=qrc.svg></div>')
            g=r.new_page(viewport={'width':794,'height':H},device_scale_factor=3);g.goto('file:///home/claude/posters/_h.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);o=f'v2/tall {k}.png' if tall else f'v2/Afterglow poster {k}.png';g.screenshot(path=o);g.close()
            a=cv2.resize(cv2.imread(o),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA);print(o,[x.text[-10:] for x in zxingcpp.read_barcodes(a)])
cv2.imwrite('/tmp/t.jpg',np.hstack([cv2.resize(cv2.imread(f'v2/Afterglow poster {k}.png'),(620,877),interpolation=cv2.INTER_AREA) for k in P]))
