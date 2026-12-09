import cv2,numpy as np
im=cv2.imread('hands_src.jpg'); h,w=im.shape[:2]
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32)
H,S,V=hsv[...,0],hsv[...,1]/255,hsv[...,2]/255
B,G,R=[im[...,i].astype(np.int32) for i in range(3)]
m=(((R-B)>20)&(R>=G)&(G>=B-6))|(((H<=22)|(H>=172))&(S>0.22)&(V>0.2))
m=m.astype(np.uint8)*255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
cv2.fillPoly(m,[np.array([(0,0),(820,0),(820,668),(0,574)])],0)
n,lab,st,_=cv2.connectedComponentsWithStats(m)
keep=np.zeros_like(m)
for i in range(1,n):
    if st[i,cv2.CC_STAT_AREA]>20000: keep[lab==i]=255
# fill holes
pad=cv2.copyMakeBorder(keep,4,4,4,4,cv2.BORDER_CONSTANT,value=0)
inv=255-pad; mm=np.zeros((pad.shape[0]+2,pad.shape[1]+2),np.uint8); cv2.floodFill(inv,mm,(0,0),0)
holes=inv[4:-4,4:-4]
holes=cv2.morphologyEx(holes,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
nh,lh,sh,_=cv2.connectedComponentsWithStats(holes)
for i in range(1,nh):
    if sh[i,cv2.CC_STAT_AREA]<250000: keep[lh==i]=255
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(91,91))
for (x0,y0,x1,y1) in [(0,500,760,800),(2150,500,2576,760)]:
    sub=keep[y0:y1,x0:x1]; sub2=cv2.copyMakeBorder(sub,50,50,0,0,cv2.BORDER_CONSTANT,value=0)
    c=cv2.morphologyEx(sub2,cv2.MORPH_CLOSE,k)[50:-50]
    keep[y0:y1,x0:x1]=np.maximum(sub,c)
cv2.imwrite('mask_raw.png',keep)
keep=cv2.erode(keep,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(keep,(0,0),1.4)
out=np.dstack([im,a]); cv2.imwrite('hands_cut.png',out)
prev=np.full_like(im,20); al=(a/255.)[...,None]; prev=(im*al+prev*(1-al)).astype(np.uint8)
cv2.imwrite('prev.jpg',cv2.resize(prev,(1288,858)))
print(n,(keep>0).mean())
