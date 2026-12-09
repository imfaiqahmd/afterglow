import numpy as np, cv2, math, random
# ---- hands: gold duotone + glow silhouette
im=cv2.imread('hands_nat.png',cv2.IMREAD_UNCHANGED)
rgb=im[...,:3][...,::-1].astype(np.float32)/255; a=im[...,3]
lum=(0.299*rgb[...,0]+0.587*rgb[...,1]+0.114*rgb[...,2])
lum=np.clip((lum-0.18)/(0.92-0.18),0,1)**1.2
stops=[(0,(14,8,2)),(0.30,(96,52,6)),(0.55,(214,138,14)),(0.80,(251,191,36)),(1,(255,243,205))]
def gm(v):
    out=np.zeros(v.shape+(3,),np.float32)
    for (p0,c0),(p1,c1) in zip(stops[:-1],stops[1:]):
        m=(v>=p0)&(v<=p1); t=((v-p0)/(p1-p0))[m][:,None]
        out[m]=np.array(c0)*(1-t)+np.array(c1)*t
    return out
g=gm(lum).astype(np.uint8)
cv2.imwrite('hands_gold.png',np.dstack([g[...,::-1],a]))
# soft glow silhouette (amber) for poster/halo
s=cv2.resize(a,(a.shape[1]//4,a.shape[0]//4))
s=cv2.GaussianBlur(s,(0,0),14)
col=np.zeros((*s.shape,4),np.uint8); col[...,0]=36;col[...,1]=191;col[...,2]=251;col[...,3]=s
cv2.imwrite('hands_glow.png',col)
# ---- wave rings svg
def rings(cx,cy,r0,dr,n,amp0,ampg,seed=3,K=360,lw=1.5,id='g',opacity_fn=None):
    rnd=random.Random(seed); ph=[rnd.uniform(0,6.28) for _ in range(4)]
    fr=[2,3,5,7]; paths=[]
    for i in range(n):
        r=r0+i*dr; amp=amp0+ampg*i
        pts=[]
        for k in range(K):
            th=2*math.pi*k/K
            w=0
            for j,(f,p) in enumerate(zip(fr,ph)):
                w+=math.sin(f*th+p+i*0.11*(j+1))/(j+1.3)
            rr=r*(1+amp*w/2.2)
            pts.append((cx+rr*math.cos(th),cy+rr*math.sin(th)))
        d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z'
        op=1 if opacity_fn is None else opacity_fn(i,n)
        paths.append(f'<path d="{d}" stroke-opacity="{op:.2f}"/>')
    return paths
import json
def svg(w,h,paths,gid,x1,y1,x2,y2,lw=1.5):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="#fff6dc"/><stop offset=".45" stop-color="#fcd35a"/><stop offset="1" stop-color="#d98a0b"/></linearGradient></defs><g fill="none" stroke="url(#{gid})" stroke-width="{lw}" stroke-linejoin="round">{''.join(paths)}</g></svg>'''
fade=lambda i,n:max(.25,1-0.55*(i/n))
open('waves_land.svg','w').write(svg(856,540,rings(640,270,70,17,16,.018,.011,seed=5,opacity_fn=lambda i,n:max(.18,1-.9*(i/n)**1.1)),'g1',420,60,860,500,1.25))
open('waves_vert.svg','w').write(svg(540,856,rings(350,330,70,17,17,.018,.011,seed=11,opacity_fn=lambda i,n:max(.18,1-.9*(i/n)**1.1)),'g2',60,300,540,860,1.25))
open('waves_post.svg','w').write(svg(794,1123,rings(397,560,90,18,40,.012,.006,seed=2,opacity_fn=fade),'g3',0,0,794,1123,1.6))
print('ok')
