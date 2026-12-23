exec(open('/home/claude/posters/st/base.py').read());random.seed(21)
wall=[mat(f'w{i}',c,.9) for i,c in enumerate(((.16,.12,.08),(.11,.085,.06),(.20,.15,.095)))];roof=[mat(f'r{i}',c,.8) for i,c in enumerate(((.045,.030,.020),(.030,.022,.016)))]
win=[mat(f'g{i}',(0,0,0),.5,em=e,emc=c) for i,(e,c) in enumerate(((3.2,(1,.55,.17)),(2.0,(1,.48,.12)),(4.6,(1,.66,.28))))];off=mat('of',(.012,.010,.010),.2);lamp=mat('lp',(0,0,0),.5,em=26,emc=(1,.62,.24));hill=mat('h',(.016,.014,.010),1);tree=mat('tr',(.010,.011,.007),1)
hz=lambda x,y:(y*.36+3.0*math.sin(x*.045+1)+1.6*math.sin(x*.11+y*.07)) if y>0 else 0
V={};F={}
def quad(m,p):
    v=V.setdefault(m.name,[]);f=F.setdefault(m.name,[]);n=len(v);v+=p;f.append(tuple(range(n,n+len(p))))
def house(x,y,w,d,h,rt,fl,cols,tower=0):
    z=hz(x,y)-1.2;a=random.gauss(0,.22);ca,sa=math.cos(a),math.sin(a);T=lambda u,v,k:(x+u*ca-v*sa,y+u*sa+v*ca,z+k)
    W=random.choice(wall);R=random.choice(roof);h+=1.2;g=random.random()<.55 and not tower
    c=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]
    for i in range(4):p,q=c[i],c[(i+1)%4];quad(W,[T(*p,0),T(*q,0),T(*q,h),T(*p,h)])
    if tower:
        for i in range(4):p,q=c[i],c[(i+1)%4];quad(R,[T(p[0]*1.1,p[1]*1.1,h),T(q[0]*1.1,q[1]*1.1,h),T(0,0,h+rt)])
    elif g:   # gable faces us
        quad(W,[T(-w/2,-d/2,h),T(w/2,-d/2,h),T(0,-d/2,h+rt)])
        for s in(-1,1):quad(R,[T(s*w*.57,-d*.56,h-.14*rt),T(s*w*.57,d*.56,h-.14*rt),T(0,d*.56,h+rt),T(0,-d*.56,h+rt)])
        if random.random()<.6:quad(random.choice(win),[T(-.16,-d/2-.03,h+rt*.18),T(.16,-d/2-.03,h+rt*.18),T(.16,-d/2-.03,h+rt*.18+.42),T(-.16,-d/2-.03,h+rt*.18+.42)])
    else:
        for s in(-1,1):quad(R,[T(-w*.54,s*d*.6,h-.1*rt),T(w*.54,s*d*.6,h-.1*rt),T(w*.54,0,h+rt),T(-w*.54,0,h+rt)])
        for s in(-1,1):quad(W,[T(s*w/2,-d/2,h),T(s*w/2,d/2,h),T(s*w/2,0,h+rt)])
    pp=random.choice((.25,.45,.7))
    for r_ in range(fl):
        for k in range(cols):
            u=(k+.5-cols/2)*w/cols;zz=1.2+(r_+.28)*(h-1.2)/fl;ww=min(.21,w/cols*.3);hh=min(.62,(h-1.2)/fl*.52);m=random.choice(win) if random.random()<pp else off
            for s in((-1,1) if ww>.12 else (0,)):
                b=ww*.5-.012 if s else ww
                quad(m,[T(u+s*ww*.5-b,-d/2-.03,zz),T(u+s*ww*.5+b,-d/2-.03,zz),T(u+s*ww*.5+b,-d/2-.03,zz+hh),T(u+s*ww*.5-b,-d/2-.03,zz+hh)])
    if random.random()<.7 and not tower:
        u=random.uniform(-.3,.3)*w
        for i,(p,q) in enumerate((((-.14,-.14),(.14,-.14)),((.14,-.14),(.14,.14)),((-.14,.14),(-.14,-.14)))):quad(W,[T(u+p[0],p[1],h+rt*.4),T(u+q[0],q[1],h+rt*.4),T(u+q[0],q[1],h+rt+.35),T(u+p[0],p[1],h+rt+.35)])
def ball(m,x,y,z,r,n=8):
    for i in range(4):
        t0,t1=math.pi*i/4,math.pi*(i+1)/4
        for k in range(n):a,b=2*math.pi*k/n,2*math.pi*(k+1)/n;quad(m,[(x+r*math.sin(t)*math.cos(q),y+r*math.sin(t)*math.sin(q),z+r*math.cos(t)*1.0) for t,q in((t0,a),(t0,b),(t1,b),(t1,a))])
for j in range(17):
    y=1+j*3.3;x=-44+random.random()*2
    while x<44:
        w=random.uniform(2.1,3.5)
        if random.random()<.86 and not(abs(x+w/2-6.5)<2.2 and 7<=j<=8):house(x+w/2,y+random.gauss(0,.4),w,2.6,random.uniform(2.2,4.2),random.uniform(1.1,1.9),random.choice((2,2,3)),random.choice((2,3,3,4)))
        elif random.random()<.8:
            for _ in range(3):ball(tree,x+random.random()*w,y+random.random(),hz(x,y)+random.uniform(.8,2),random.uniform(.7,1.3))
        if random.random()<.42:ball(lamp,x-.15,y-1.75,hz(x,y-1.75)+1.7,.085,6)
        x+=w+random.uniform(.15,1.1)
house(6.5,25,2.3,2.3,9.5,5.2,4,1,1)
G=[[(x*2.,y*2.,hz(x*2.,y*2.)-.05) for x in range(-50,51)] for y in range(0,60)]
for a in range(59):
    for b in range(100):quad(hill,[G[a][b],G[a][b+1],G[a+1][b+1],G[a+1][b]])
for n in V:
    m=B.data.meshes.new(n);m.from_pydata(V[n],[],F[n]);m.materials.append(B.data.materials[n]);sc.collection.objects.link(B.data.objects.new(n,m))
area(21000,(-45,-30,45),(0,25,8),18,18,(1,.80,.55))
go((0,-62,17),(0,20,19.0),24*82/52.,bg=(.0045,.0036,.0030))
