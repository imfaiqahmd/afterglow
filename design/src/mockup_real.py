import cv2,numpy as np
rng=np.random.default_rng(7)
def nblur(X,m,s):
    num=cv2.GaussianBlur(X*m,(0,0),s);den=cv2.GaussianBlur(m,(0,0),s)+1e-4;return num/den
def warp_poster(P,quad,shape):
    w=int(max(quad[1][0]-quad[0][0],quad[2][0]-quad[3][0]));h=int(max(quad[3][1]-quad[0][1],quad[2][1]-quad[1][1]))
    ph,pw=P.shape[:2];s=max(w/pw,h/ph);P=cv2.resize(P,(int(pw*s)+1,int(ph*s)+1),interpolation=cv2.INTER_AREA)
    y0=(P.shape[0]-h)//2;x0=(P.shape[1]-w)//2;P=P[y0:y0+h,x0:x0+w]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    W=cv2.warpPerspective(P,M,(shape[1],shape[0]),flags=cv2.INTER_AREA).astype(np.float32)/255
    m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,(shape[1],shape[0])).astype(np.float32)/255
    return W,m,M,(w,h)
def screen(a,b): return 1-(1-a)*(1-b)
def real_put(B0,Orig,P,quad,rain=False,gain=1.0,mask_extra=None,strength=1.0):
    H,Wd=B0.shape[:2];B=B0.astype(np.float32)/255
    W,m,M,(w,h)=warp_poster(P,quad,B0.shape)
    if mask_extra is not None: m=m*mask_extra
    m=cv2.GaussianBlur(m,(0,0),0.8)
    # slight softness like a photographed screen
    W=cv2.GaussianBlur(W,(0,0),0.9)
    # lift blacks (screens glow)
    W=np.clip(W*gain,0,1);W=0.035+0.965*W
    # luminance texture / vignette from original screen
    G=cv2.cvtColor(Orig,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    mm=(m>.5).astype(np.float32)
    L=nblur(G,mm,35);Lm=(L*mm).sum()/max(mm.sum(),1);L=np.clip(L/Lm,.75,1.12)
    N=np.clip(G/(nblur(G,mm,3)+1e-3),.88,1.12)
    pass
    # inset shadow near bezel
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)
    W*= (0.55+0.45*np.clip(d/14,0,1))[...,None]
    # glass reflection: diagonal soft sheen + faint cool/gold gradient
    yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32)
    x0q=min(q[0] for q in quad);x1q=max(q[0] for q in quad);y0q=min(q[1] for q in quad);y1q=max(q[1] for q in quad)
    u=(xx-x0q)/(x1q-x0q);v=(yy-y0q)/(y1q-y0q)
    sheen=np.clip(1-np.abs((u*0.9+v*0.5)-0.45)/0.35,0,1)**2*0.06+np.clip(1-v,0,1)*0.025
    W=screen(W,sheen[...,None]*np.array([.75,.9,1.0],np.float32))  # BGR
    # rain on the glass
    if rain:
        dr=np.zeros((H,Wd),np.float32)
        for _ in range(75):
            x=rng.uniform(x0q,x1q);y=rng.uniform(y0q,y1q);r=rng.uniform(.8,2.8)
            cv2.circle(dr,(int(x),int(y)),max(1,int(r)),rng.uniform(.4,1),-1)
        for _ in range(8):
            x=rng.uniform(x0q,x1q);y=rng.uniform(y0q,y1q);l=rng.uniform(30,110)
            cv2.line(dr,(int(x),int(y)),(int(x+rng.uniform(-3,3)),int(y+l)),rng.uniform(.10,.2),1)
        dr=cv2.GaussianBlur(dr,(0,0),0.8)
        hi=dr-cv2.GaussianBlur(dr,(0,0),3)
        W=screen(W,np.clip(dr*0.10+hi*0.45,0,1)[...,None]*np.array([.8,.92,1.0],np.float32))
    # grain matching photo
    W=np.clip(W+rng.normal(0,0.018,W.shape).astype(np.float32),0,1)
    # composite
    out=B*(1-m[...,None])+W*m[...,None]
    # bloom of the lit screen onto frame / surroundings
    em=(W*m[...,None]).mean(-1)
    bl=cv2.GaussianBlur(em,(0,0),18)*0.9+cv2.GaussianBlur(em,(0,0),70)*0.6
    gold=np.array([.30,.66,.98],np.float32)
    out=screen(out,(bl*(1-m*0.85))[...,None]*gold*0.55*strength)
    return (np.clip(out,0,1)*255).astype(np.uint8),W,m
def floor_reflection(img,W,m,base_y,x_lo,x_hi,length,strength=.7,ripple=6):
    H,Wd=img.shape[:2]
    ys,xs=np.where(m>.5);top=ys.min();bot=ys.max()
    src=(W*m[...,None])
    # flip vertically about screen bottom -> reflection starting at base_y
    refl=np.zeros_like(src)
    sh=bot-top
    for j in range(min(length,H-base_y)):
        sy=int(bot-(j/length)*sh*0.9)
        if sy<top:break
        refl[base_y+j]=src[sy]
    refl=refl[:H]
    refl=cv2.blur(refl,(1,31));refl=cv2.GaussianBlur(refl,(0,0),4)
    # horizontal ripple
    dx=cv2.GaussianBlur(rng.normal(0,1,(H,Wd)).astype(np.float32),(0,0),9)*ripple*8
    dy=cv2.GaussianBlur(rng.normal(0,1,(H,Wd)).astype(np.float32),(0,0),12)*3
    gx,gy=np.meshgrid(np.arange(Wd,dtype=np.float32),np.arange(H,dtype=np.float32))
    refl=cv2.remap(refl,gx+dx,gy+dy,cv2.INTER_LINEAR)
    fade=np.zeros((H,1),np.float32);n=min(length,H-base_y);fade[base_y:base_y+n,0]=np.linspace(1,0,length)[:n]**1.4
    side=np.zeros((1,Wd),np.float32);side[0,x_lo:x_hi]=1;side=cv2.GaussianBlur(side,(0,0),14)
    a=(fade*side)[...,None]
    # gold lift so reflection is clearly the theme glow
    glow=cv2.GaussianBlur(refl.mean(-1),(0,0),10)[...,None]*np.array([.30,.66,.98],np.float32)*1.6
    add=np.clip(refl*0.9+glow,0,1)*a*strength
    out=screen(img.astype(np.float32)/255,add)
    return (np.clip(out,0,1)*255).astype(np.uint8)
