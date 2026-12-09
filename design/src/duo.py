import numpy as np, cv2, random
im=cv2.imread('hands_nat.png',cv2.IMREAD_UNCHANGED)
h,w=im.shape[:2]; a=im[...,3]
rgb=im[...,:3][...,::-1].astype(np.float32)/255
lum=np.clip((0.299*rgb[...,0]+0.587*rgb[...,1]+0.114*rgb[...,2]-0.18)/(0.74),0,1)**1.15
def gmap(v,stops):
    out=np.zeros(v.shape+(3,),np.float32)
    for (p0,c0),(p1,c1) in zip(stops[:-1],stops[1:]):
        m=(v>=p0)&(v<=p1); t=((v-p0)/(p1-p0))[m][:,None]; out[m]=np.array(c0)*(1-t)+np.array(c1)*t
    return out
gold=gmap(lum,[(0,(14,8,2)),(0.30,(96,52,6)),(0.55,(214,138,14)),(0.80,(251,191,36)),(1,(255,243,205))])
silver=gmap(lum,[(0,(10,10,13)),(0.30,(58,60,68)),(0.55,(128,131,142)),(0.80,(196,199,208)),(1,(246,247,250))])
# left/right split
yy,xx=np.mgrid[0:h,0:w]
left=(xx<1282)|((xx<1430)&(yy>1000-554+0))   # y offset: crop top was 554
# crop top offset: original dangling finger y>985 -> in crop 985-554=431
poly=np.array([(1262,393),(1300,372),(1350,342),(1433,296),(1470,272),(2576,0),(2576,773),(1380,773),(1380,430),(1330,418),(1273,430)],np.int32)
rm=np.zeros((h,w),np.uint8); cv2.fillPoly(rm,[poly],255)
left=rm==0
Lm=cv2.GaussianBlur(left.astype(np.float32),(0,0),1.2)[...,None]
Lm=cv2.GaussianBlur(Lm,(0,0),1.5)[...,None] if False else Lm
col=gold*Lm+silver*(1-Lm)
# particles
PAD=360
H2=h+2*PAD
canvas=np.zeros((H2,w,4),np.float32)
canvas[PAD:PAD+h,:,:3]=col[...,::-1]/255; canvas[PAD:PAD+h,:,3]=a/255
rnd=random.Random(4)
ys,xs=np.where((a>200)&left)
glow=np.zeros((H2,w),np.float32); dots=np.zeros((H2,w),np.float32)
# sparks drift down-left/up from left hand
sel=rnd.sample(range(len(ys)),1000)
for i in sel:
    y,x=ys[i],xs[i]
    d=abs(rnd.gauss(0,1))
    px=x-rnd.uniform(0,330)*d**.7+rnd.gauss(0,25); py=y+PAD+rnd.uniform(-140,300)*d**.8
    if not(0<px<w and 0<py<H2): continue
    r=rnd.choice([1,1,1,2,2,2,3,4])*1.1
    v=rnd.uniform(.3,.7)
    cv2.circle(dots,(int(px),int(py)),int(r),v,-1,cv2.LINE_AA)
    cv2.circle(glow,(int(px),int(py)),int(r*2),v*.2,-1,cv2.LINE_AA)
# a few near the touch point
for _ in range(70):
    px=1280+rnd.gauss(0,170); py=402+PAD+rnd.gauss(0,150); r=rnd.choice([1,1,2,3])*1.1
    cv2.circle(dots,(int(px),int(py)),int(r),rnd.uniform(.3,.7),-1,cv2.LINE_AA); cv2.circle(glow,(int(px),int(py)),int(r*2),.15,-1,cv2.LINE_AA)
glow=cv2.GaussianBlur(glow,(0,0),9); dots=cv2.GaussianBlur(dots,(0,0),1.1)
gc=np.array([36,191,251])/255.
# composite particles under the hands: particles layer premult
pl=np.zeros_like(canvas)
pl[...,:3]=gc; pl[...,3]=np.clip(glow*.55+dots,0,1)
pl[...,:3]=pl[...,:3]*(1-dots[...,None]*.5)+np.array([0.8,0.92,1.0])*dots[...,None]*.5
# over: hands over particles
A=canvas[...,3:4]; out=np.zeros_like(canvas)
out[...,3:4]=A+pl[...,3:4]*(1-A)
out[...,:3]=(canvas[...,:3]*A+pl[...,:3]*pl[...,3:4]*(1-A))/np.maximum(out[...,3:4],1e-4)
cv2.imwrite('hands_duo.png',(np.clip(out,0,1)*255).astype(np.uint8))
print(out.shape)
