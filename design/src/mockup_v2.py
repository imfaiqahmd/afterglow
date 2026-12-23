# New minimal posters in the bus-stop photos (run inside design/src)
import sys,cv2,numpy as np
from mockup_real import *
P='/home/claude/posters/v2/';M='../mockups/'
def tint(B,box,hues=((80,180),(0,6)),smin=30,feather=40,k=.75):
    h=cv2.cvtColor(B,cv2.COLOR_BGR2HSV).astype(np.float32);r=np.zeros(B.shape[:2],np.float32);x0,y0,x1,y1=box;r[y0:y1,x0:x1]=1;r=cv2.GaussianBlur(r,(0,0),feather);s=np.zeros_like(r)
    for a,b in hues:s=np.maximum(s,((h[...,0]>=a)&(h[...,0]<=b)&(h[...,1]>smin)).astype(np.float32))
    s=cv2.GaussianBlur(s,(0,0),3)*r;g=B.max(-1).astype(np.float32)[...,None]/255*np.float32([.42,.70,.92])*255*k
    return np.clip(B*(1-s[...,None])+g*s[...,None],0,255).astype(np.uint8)
def save(o,n):cv2.imwrite(M+n,o,[cv2.IMWRITE_JPEG_QUALITY,93]);cv2.imwrite('/tmp/'+n,cv2.resize(o,(1000,int(1000*o.shape[0]/o.shape[1])),interpolation=cv2.INTER_AREA))
def city(p,n):
    O=cv2.imread(M+'bus-stop-city-src.jpg');B=tint(O,(0,640,2160,1440),((85,180),(0,6)),45,60);B=tint(B,(1100,200,1850,1300),((85,180),),40)
    B,W,m=real_put(B,O,cv2.imread(P+p),[(1259,291),(1778,300),(1776,1100),(1258,1115)],gain=1.12,strength=.55);save(floor_reflection(B,W,m,1215,1300,1780,230,strength=.8,ripple=5),n)
def rain(p,n):
    O=cv2.imread(M+'bus-stop-rain-src.jpg');H,Wd=O.shape[:2];r=np.zeros((H,Wd),np.float32);r[1010:1200,700:1085]=1;r=cv2.GaussianBlur(r,(0,0),16)[...,None];B=(O*(1-r)+O*.15*r).clip(0,255).astype(np.uint8);B=tint(B,(280,120,1560,1180),((80,180),(0,5)),30)
    q=cv2.imread(P+p);s=np.zeros((H,Wd),np.float32);s[330:835,1148:1218]=1;B,_,_=real_put(B,O,q,[(1150,335),(1232,345),(1232,820),(1150,830)],rain=True,gain=.85,mask_extra=s,strength=.4)
    B,W,m=real_put(B,O,q,[(717,321),(1059,327),(1063,853),(722,864)],rain=True,gain=1.75,strength=.7);save(floor_reflection(B,W,m,985,730,1050,200,strength=1.2),n)
def lightbox(p,n):
    O=cv2.imread(M+'bus-stop-lightbox-src.jpg');B=tint(O,(400,60,1130,1070),((85,180),(0,8)),25,30,.5)
    B,W,m=real_put(B,O,cv2.imread(P+p),[(637,296),(967,297),(966,857),(633,858)],gain=1.12,strength=.55);save(floor_reflection(B,W,m,975,620,1000,95,strength=.6,ripple=3),n)
def paris(p,n):
    O=cv2.imread(M+'bus-stop-paris-src.jpg');B,W,m=real_put(O,np.full_like(O,120),cv2.imread(P+p),[(580,265),(887,265),(886,715),(579,715)],gain=1.4,strength=.45);save(B,n)
city('tall 1 Remember.png','remember-city.jpg');rain('tall 2 Door.png','door-rain.jpg');lightbox('tall 4 Home.png','home-lightbox.jpg');paris('Afterglow poster 3 Imprint.png','imprint-paris.jpg');lightbox('tall 6 Geblieben.png','geblieben-lightbox.jpg');city('tall 5 Loved.png','loved-city.jpg')
