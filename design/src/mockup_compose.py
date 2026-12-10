import sys;sys.path.insert(0,'/tmp')
exec(open('/tmp/compose.py').read().split('# ---- rain')[0])
from real import *
def rain(poster,out):
    Orig=cv2.imread('mockups/bus-stop-rain-src.jpg');B=Orig.copy();H,W=B.shape[:2]
    reg=np.zeros((H,W),np.float32);reg[1010:1200,700:1085]=1;reg=cv2.GaussianBlur(reg,(0,0),16)[...,None]
    B=(B*(1-reg)+(B.astype(np.float32)*.15)*reg).clip(0,255).astype(np.uint8)
    B=tint(B,(280,120,1560,1180),hues=((80,180),(0,5)),smin=30)
    P=cv2.imread(poster)
    side=np.zeros((H,W),np.float32);side[330:835,1148:1218]=1
    B,_,_=real_put(B,Orig,P,[(1150,335),(1232,345),(1232,820),(1150,830)],rain=True,gain=.85,mask_extra=side,strength=.6)
    B,Wl,m=real_put(B,Orig,P,[(717,321),(1059,327),(1063,853),(722,864)],rain=True)
    B=floor_reflection(B,Wl,m,985,730,1050,200,strength=1.3)
    cv2.imwrite(out,B,[cv2.IMWRITE_JPEG_QUALITY,94])
def city(poster,out):
    Orig=cv2.imread('mockups/bus-stop-city-src.jpg');B=Orig.copy();H,W=B.shape[:2]
    B=tint(B,(0,640,W,H),hues=((85,180),(0,6)),smin=45,feather=60)
    B=tint(B,(1100,200,1850,1300),hues=((85,180),),smin=40)
    B,Wl,m=real_put(B,Orig,cv2.imread(poster),[(1259,291),(1778,300),(1776,1100),(1258,1115)],rain=False)
    B=floor_reflection(B,Wl,m,1215,1300,1780,230,strength=.8,ripple=5)
    cv2.imwrite(out,B,[cv2.IMWRITE_JPEG_QUALITY,94])
rain('posters-sil/poster-cat-tall.png','mockups/silhouette-cat-rain.jpg')
city('posters-sil/poster-dog-tall.png','mockups/silhouette-dog-city.jpg')
