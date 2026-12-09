import math
exec(open('stk_gen.py').read().split('# rounded')[0])
def rpath(id,d,R=104,S=600):
    r=max(R-d,16);x0=d;x1=S-d;y0=d;y1=S-d;m=S/2
    p=f'M{m} {y0}H{x1-r}A{r} {r} 0 0 1 {x1} {y0+r}V{y1-r}A{r} {r} 0 0 1 {x1-r} {y1}H{x0+r}A{r} {r} 0 0 1 {x0} {y1-r}V{y0+r}A{r} {r} 0 0 1 {x0+r} {y0}H{m}'
    L=4*(x1-x0-2*r)+2*math.pi*r
    return p,L
def rring(id,d,fs,ls,col,off):
    p,L=rpath(id,d);L=L-3;n=int(L/(fs*0.6+ls))
    return f'<defs><path id={id} d="{p}"/></defs><text font-family=PM font-size={fs} letter-spacing={ls} textLength={round(L)} lengthAdjust=spacing fill="{col}"><textPath href="#{id}">{fill(n,off)}</textPath></text>'
cols=['#f0e2b4','#e6d7a8','#d6c691','#c6b583','#b3a373']
rr=[(46,13,3.6,0),(77,12.5,3.4,3),(108,12,3.2,6),(139,11.5,3.0,9)]
svgt='<svg viewBox="0 0 600 600" style="position:absolute;inset:0">'+''.join(rring('q%d'%i,d,fs,ls,cols[i],o) for i,(d,fs,ls,o) in enumerate(rr))+'</svg>'
page('rounded-3-ring-text','r',halo(300,300,500,.3)+'<img class=bgw src=rings_m.svg style="opacity:.25">'+svgt+Q(204,204,192))
