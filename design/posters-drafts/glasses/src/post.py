import sys;sys.path.insert(0,'/home/claude/posters')
from dev import *;import cv2
def post(f,W=2382,H=3786,gx=.56,gy=.64,ex=1.18,top=.55,gl=1):
    k=W/2382;a=cv2.resize(rd(f),(W,H),interpolation=cv2.INTER_CUBIC).clip(0);r=np.random.default_rng(6);A=lambda *c:np.float32(c)
    Y,X=np.mgrid[0:H,0:W].astype(np.float32);cx,cy=gx*W,gy*H
    d=np.hypot(X-cx,(Y-cy)*1.05)/W;glow=np.exp(-(d/.15)**1.4)*.085+np.exp(-(d/.42)**1.5)*.024;a+=gl*glow[...,None]*A(1,.60,.17)
    a=dev(a,ex);s=cv2.resize(np.clip(a-.42,0,1),(W//4,H//4),interpolation=cv2.INTER_AREA);a+=cv2.resize(.30*cv2.GaussianBlur(s,(0,0),4*k)+.42*cv2.GaussianBlur(s,(0,0),26*k),(W,H),interpolation=cv2.INTER_CUBIC)
    y=(Y*2382/W-190)[...,None];a*=1-.55*np.clip((y-2760)/420,0,1);a=a*(1-top*np.clip((1250-y)/620,0,1))+np.float32([7,7,10])/255*.5*np.clip((1150-y)/700,0,1);a+=r.normal(0,.0055,(H,W,1));return (np.clip(a,0,1)[...,::-1]*255+.5).astype(np.uint8)
