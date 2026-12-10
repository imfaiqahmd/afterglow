import cv2,numpy as np
R='/home/claude/afterglow/';K=1
base=cv2.imread(R+'gallery/img/mock-cards-stand-tap.jpg') if False else cv2.imread('/mnt/user-data/uploads/281535d6-image.png')
H,W=base.shape[:2]
front=cv2.imread(R+'design/nfc-cards/landscape/front.png');back=cv2.imread(R+'design/nfc-cards/landscape/back-together-remember.png')
def rr_mask(w,h,r):
    m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,0),(w-r,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for cx,cy in [(r,r),(w-r,r),(r,h-r),(w-r,h-r)]:cv2.circle(m,(cx,cy),r,255,-1)
    return m
def card(img,face,quad,occl=None,gain=1.0):
    ph,pw=face.shape[:2];S=1;quad=[(x*K,y*K) for x,y in quad]
    w,h=pw//S,ph//S;f=cv2.resize(face,(w,h),interpolation=cv2.INTER_AREA)
    f=np.clip(f.astype(np.float32)*gain,0,255).astype(np.uint8)
    # light edge rim
    rm=rr_mask(w,h,int(w*.036));rim=rm-cv2.erode(rm,np.ones((3,3),np.uint8),iterations=3)
    f=np.where(rim[...,None]>0,np.clip(f.astype(np.int32)+22,0,255),f).astype(np.uint8)
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    Wp=cv2.warpPerspective(f,M,(W,H),flags=cv2.INTER_AREA)
    m=cv2.warpPerspective(rm,M,(W,H),flags=cv2.INTER_AREA).astype(np.float32)/255
    m=cv2.GaussianBlur(m,(0,0),.6*K)
    if occl is not None:m=m*(1-occl)
    # slight softness + shadow under card
    Wp=cv2.GaussianBlur(Wp,(0,0),.5*K)
    sh=cv2.GaussianBlur(m,(0,0),4*K);sh=np.roll(sh,3*K,0)
    out=img.astype(np.float32)*(1-.25*sh[...,None]*(1-m[...,None]))
    out=out*(1-m[...,None])+Wp.astype(np.float32)*m[...,None]
    return out.clip(0,255).astype(np.uint8)
def poly(pts):
    m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.int32(np.float32(pts)*K)],1);return cv2.GaussianBlur(m,(0,0),1.0*K)
img=base.copy()
# erase the old notification first (inpaint smooth dark screen)
nm=np.zeros((H,W),np.uint8);cv2.fillPoly(nm,[np.int32([(619,470),(802,419),(822,462),(646,546)])],255)
img=cv2.inpaint(img,nm,6,cv2.INPAINT_TELEA)
# remove back2 card: patch wood from above
rm=np.zeros((H,W),np.uint8);cv2.fillPoly(rm,[np.int32([(748,196),(830,192),(1000,222),(1145,252),(1240,300),(1240,372),(1105,372),(930,380),(752,342)])],255)
rm=cv2.GaussianBlur(rm,(0,0),3).astype(np.float32)[...,None]/255
dy=-175
src=np.roll(img,-dy,axis=0)  # src[y]=img[y+dy]
src=np.roll(img,-dy,axis=0)
mean_t=img[150:200,760:1140].reshape(-1,3).mean(0);mean_s=src[330:380,760:1140].reshape(-1,3).mean(0)
src=np.clip(src.astype(np.float32)+(mean_t-mean_s)*0,0,255)
img=(img*(1-rm)+src*rm).astype(np.uint8)
# remove front4 card: patch wood from already-cleaned area above
rm2=np.zeros((H,W),np.uint8);cv2.fillPoly(rm2,[np.int32([(885,325),(1330,350),(1335,600),(1100,600),(1000,540),(890,490)])],255)
rm2=cv2.GaussianBlur(rm2,(0,0),3).astype(np.float32)[...,None]/255
for lo,hi in [(0,515),(515,760)]:
    mk=rm2.copy();mk[:lo]=0;mk[hi:]=0
    mk=cv2.GaussianBlur(mk,(0,0),3)[...,None] if mk.ndim==2 else mk
    src2=np.roll(img,175,axis=0)
    img=(img*(1-mk)+src2*mk).astype(np.uint8)
hsv=cv2.cvtColor(base,cv2.COLOR_BGR2HSV)
skin=((hsv[...,0]>=2)&(hsv[...,0]<=17)&(hsv[...,1]>40)&(hsv[...,1]<135)&(hsv[...,2]>95)).astype(np.float32)
reg=np.zeros((H,W),np.float32);cv2.rectangle(reg,(300,560),(440,756),1,-1)
skin=cv2.GaussianBlur(skin*reg,(0,0),1.2)
skin=np.clip((skin>.45).astype(np.float32),0,1);skin=cv2.GaussianBlur(cv2.morphologyEx(skin,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),(0,0),1)
K=3
img=cv2.resize(img,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4)
img=cv2.addWeighted(img,1.5,cv2.GaussianBlur(img,(0,0),2.0),-0.5,0)
H,W=img.shape[:2]
skin=cv2.resize(skin,(W,H),interpolation=cv2.INTER_CUBIC)
# card 1 stand (back)
img=card(img,back,[(247,125),(615,64),(640,275),(282,339)])
# card 2 back (under card 4)
Q0=np.float32([(807,202),(1136,265),(1086,389),(757,326)]);cc=Q0.mean(0)
def xf(ang,dx,dy):
    c,s_=np.cos(np.radians(ang)),np.sin(np.radians(ang));Rm=np.float32([[c,-s_],[s_,c]])
    return [tuple((Rm@(p-cc))+cc+np.float32([dx,dy])) for p in Q0]
for face,ang,dx,dy,g in [(front,12,-38,22,.8),(back,-8,26,14,.85),(front,6,-14,26,.9),(back,-3,8,8,.95),(back,0,0,0,1.0)]:
    qq=xf(ang,dx,dy)
    img=card(img,back,[(x,y+3) for x,y in qq],gain=.25)
    img=card(img,face,qq,gain=g)
# card 3 front: occluded by phone + thumb/fingers
phone=poly([(592,478),(606,440),(640,416),(700,394),(770,384),(806,391),(832,420),(900,520),(1000,660),(1060,756),(700,756),(688,700),(650,615),(612,535)])
thumb=poly([(318,606),(346,590),(372,596),(396,624),(402,690),(380,712),(340,700),(322,660)])
occ=np.clip(phone+skin+thumb,0,1)
img=card(img,front,[(317,461),(716,367),(779,599),(384,703)],occl=occ)
gm=np.zeros((H,W),np.float32);cv2.fillPoly(gm,[np.int32(np.float32([(765,408),(822,408),(826,458),(772,458)])*K)],1);gm=cv2.GaussianBlur(gm,(0,0),5*K)[...,None]
dark=img[490*K:500*K,725*K:735*K].reshape(-1,3).mean(0)
img=(img*(1-gm)+dark*gm).astype(np.uint8)
n=cv2.imread('/tmp/nfc/notif3.png',cv2.IMREAD_UNCHANGED)
nh,nw=n.shape[:2]
q=[(640,502),(792,437),(821,477),(669,543)]
M=cv2.getPerspectiveTransform(np.float32([[0,0],[nw,0],[nw,nh],[0,nh]]),np.float32(q)*K)
Nw=cv2.warpPerspective(n,M,(W,H),flags=cv2.INTER_AREA)
a=(Nw[...,3:4].astype(np.float32)/255)
img=(img.astype(np.float32)*(1-a)+Nw[...,:3].astype(np.float32)*a).clip(0,255).astype(np.uint8)
img=(img.astype(np.float32)+np.random.default_rng(1).normal(0,2.2,img.shape[:2])[...,None]).clip(0,255).astype(np.uint8)
cv2.imwrite('/tmp/nfc/out.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,92])
cv2.imwrite('/tmp/nfc/outz.jpg',img[330*K:600*K,560*K:900*K])
