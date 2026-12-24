import sys;sys.path.insert(0,'/home/claude/posters/st');import cv2;from post import post
C=dict(shop=dict(gx=float(sys.argv[1]),gy=float(sys.argv[2]),ex=1.5,top=.72),arr=dict(gx=float(sys.argv[3]),gy=float(sys.argv[4]),ex=1.65,top=.35))
C['gl']=dict(gx=.5,gy=.56,ex=1.42,top=.25,gl=.35);C={k:v for k,v in C.items() if len(sys.argv)<7 or k==sys.argv[6]}
for f,c in C.items():
    a=post(f'/home/claude/posters/st/{f}{sys.argv[5]}.exr',**c);cv2.imwrite(f'/home/claude/horizon/{f}_tall.png',a);cv2.imwrite(f'/home/claude/horizon/{f}_a4.png',a[190:190+3369])
