import math
exec(open('stk_gen.py').read().split('# rounded')[0])
def fill(n,off):
    out='';i=off
    while True:
        p=mem[i%len(mem)].upper()+' · '
        if len(out)+len(p)>n:
            if len(out)==0 or abs(len(out)+len(p)-n)<abs(len(out)-n): out+=p
            break
        out+=p;i+=1
    return out.rstrip()
used=[]
def fill(n,off):
    best=None
    for j in range(len(mem)):
        p=mem[(off+j)%len(mem)].upper()
        if p in used[-6:]: continue
        # try single phrase or two short phrases
        sc=abs(len(p)+2-n)
        if best is None or sc<best[0]: best=(sc,p)
    used.append(best[1]);return best[1]+' ·'
cols=['#f0e2b4','#e6d7a8','#d6c691','#c6b583']
RR=lambda d:max(104-d,16)
def rect(d,op,w=1):
    r=RR(d);return f'<rect x="{d}" y="{d}" width="{600-2*d}" height="{600-2*d}" rx="{r}" fill="none" stroke="#fbbf24" stroke-opacity="{op}" stroke-width="{w}"/>'
def side(i,d,fs,ls,col,off):
    r=RR(d);gap=12;L=600-2*d-2*r-2*gap;n=int(L/(fs*0.6+ls))
    return f'<text x="300" y="{d+fs*0.35}" text-anchor="middle" font-family=PM font-size="{fs}" letter-spacing="{ls}" textLength="{round(L)}" lengthAdjust="spacing" fill="{col}">{fill(n,off)}</text>'
rr=[(46,13,3.6,0),(77,12.5,3.4,3),(108,12,3.2,6),(139,11.5,3.0,9)]
g=''
for k,(d,fs,ls,o) in enumerate(rr):
    for s,rot in enumerate((0,90,180,270)):
        g+=f'<g transform="rotate({rot} 300 300)">{side(s,d,fs,ls,cols[k],o+s*2+k)}</g>'
lines=''.join(rect(d,op) for d,op in [(30,.30),(61.5,.22),(92.5,.2),(123.5,.18),(154,.18),(172,.13),(188,.09)])
svgt='<svg viewBox="0 0 600 600" style="position:absolute;inset:0">'+lines+g+'</svg>'
page('rounded-3-ring-text','r',halo(300,300,500,.3)+svgt+Q(204,204,192))
