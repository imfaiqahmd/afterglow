import sys;sys.path.insert(0,'/home/claude/posters')
from dev import *;import cv2
def post(f,W=2382,H=3786,gx=.586,gy=.547):
    k=W/2382;a=cv2.resize(rd(f),(W,H),interpolation=cv2.INTER_LANCZOS4).clip(0);r=np.random.default_rng(6);A=lambda *c:np.float32(c)
    Y,X=np.mgrid[0:H,0:W].astype(np.float32);cx,cy=gx*W,(gy+.025)*H
    d=np.hypot(X-cx,(Y-cy)*1.05)/W;glow=np.exp(-(d/.15)**1.4)*.085+np.exp(-(d/.42)**1.5)*.024;a+=glow[...,None]*A(1,.60,.17)
    # rain : fine slanted streaks, bright only where the light catches them
    R=np.zeros((H,W),np.float32)
    for n,L,w,al in((5200,46,1,.28),(1500,95,2,.42),(230,190,3,.50)):
        for _ in range(n):
            x,y=r.uniform(-40,W+40),r.uniform(-100,H);l=L*k*r.uniform(.6,1.4);cv2.line(R,(int(x),int(y)),(int(x-l*.10),int(y+l)),float(al*r.uniform(.3,1)),max(1,round(w*k)),cv2.LINE_AA)
    R=cv2.GaussianBlur(R,(0,0),1.1*k);lit=.012+np.exp(-(d/.17)**1.5)*.34+np.exp(-(d/.45)**1.4)*.055;a+=(R*lit)[...,None]*A(1,.72,.34)
    a=dev(a,1.18);s=cv2.resize(np.clip(a-.42,0,1),(W//4,H//4),interpolation=cv2.INTER_AREA);a+=cv2.resize(.30*cv2.GaussianBlur(s,(0,0),4*k)+.42*cv2.GaussianBlur(s,(0,0),26*k),(W,H),interpolation=cv2.INTER_CUBIC)
    y=(Y*2382/W-190)[...,None];a*=1-.55*np.clip((y-2760)/420,0,1);a=a*(1-.55*np.clip((1150-y)/700,0,1))+np.float32([7,7,10])/255*.5*np.clip((1150-y)/700,0,1);a+=r.normal(0,.0055,(H,W,1));return (np.clip(a,0,1)[...,::-1]*255+.5).astype(np.uint8)
if __name__=='__main__':cv2.imwrite('/tmp/d.png',post('/home/claude/posters/umb/t.exr',900,1430))
