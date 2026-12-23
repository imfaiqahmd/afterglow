import numpy as np,cv2,sys
from scipy.interpolate import PchipInterpolator as PI
W,H=2382,3786;TOP=190          # tall master, A4 is a window of it
X=np.arange(W,dtype=np.float32);Y=(np.arange(H,dtype=np.float32)-TOP)[:,None];A=lambda *c:np.float32(c)
def n1(s,seed):
    q=np.random.default_rng(seed).standard_normal(W+2400).astype(np.float32);g=cv2.GaussianBlur(q[None],(0,0),s)[0][1200:-1200];return g/g.std()
def fbm(seed,sx,sy,oc=6,ridge=False):
    r=np.random.default_rng(seed);o=np.zeros((H,W),np.float32);a=1.
    for k in range(oc):
        f=2**k;h,w=max(4,int(H*f/sy)),max(4,int(W*f/sx));q=cv2.resize(r.standard_normal((h,w)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);o+=a*(1-2*np.abs(np.tanh(q)) if ridge else q);a*=.55
    return (o-o.mean())/o.std()
def conifer(mask,x,y,h,q):           # a real little fir, drawn as stacked skirts
    n=max(3,int(h/7));w=h*q.uniform(.15,.21)
    for i in range(n):
        t0=i/n;b=(i+1.25)/n;hw=w*min(1,(b+.05))*q.uniform(.82,1.12);p=np.array([[x,y-h*(1-t0*.92)],[x-hw,y-h*(1-min(1,b))],[x+hw*q.uniform(.85,1.1),y-h*(1-min(1,b))]]);cv2.fillPoly(mask,[np.round(p*16).astype(np.int32)],1.,cv2.LINE_AA,4)
def treemask(y,seed,h,dens,lo=0,hi=W,jit=6):
    m=np.zeros((H,W),np.uint8);q=np.random.default_rng(seed);x=lo
    while x<hi:
        x+=q.exponential(dens);i=int(x)
        if i>=min(hi,W-1):break
        conifer8(m,x,y[i]+TOP+q.uniform(0,jit),h*q.uniform(.4,1.15)**1.0,q)
    return m.astype(np.float32)/255
def conifer8(m,x,y,h,q):
    n=max(3,int(h/7));w=h*q.uniform(.15,.21)
    for i in range(n):
        t0=i/n;b=min(1,(i+1.25)/n);hw=w*min(1,b+.05)*q.uniform(.82,1.12);p=np.array([[x,y-h*(1-t0*.92)],[x-hw,y-h*(1-b)],[x+hw*q.uniform(.85,1.1),y-h*(1-b)]]);cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4)
def sky(sx,sy,k=1.):
    d=np.sqrt(((X-sx)/1.25)**2+(Y-sy)**2)
    s=A(7,7,10)/255+k*np.exp(-d/285)[...,None]*A(1.22,.93,.44)+k*np.exp(-d/640)[...,None]*A(.60,.38,.078)
    c=cv2.resize(cv2.GaussianBlur(np.random.default_rng(CS).standard_normal((470,300)).astype(np.float32),(0,0),sigmaX=26,sigmaY=2.0),(W,H),interpolation=cv2.INTER_CUBIC);c/=c.std();f=fbm(CS+5,900,150,4)
    cl=np.clip(c+.35*f-.55,0,1.6)*np.exp(-((Y-(sy-360))/330)**2);s*=(1-.26*np.clip(cl,0,1.3))[...,None]
    r=np.random.default_rng(CS+4)
    for a,b,e in r.uniform(0,1,(380,3)):
        x,y=int(a*W),int(b*1400);g=(1-y/1550)*(.22+.75*e**5);v=s[y,x]+A(1,.92,.74)*g;cv2.circle(s,(x,y),1 if e<.93 else 2,tuple(map(float,v)),-1,cv2.LINE_AA)
    return s
def mountain(img,ridge,sx,seed,rock=1.,trees=None,fog=2350):
    m=np.clip((Y-ridge)+.5,0,1)
    if trees is not None:m=np.maximum(m,trees)
    dp=np.clip(Y-ridge,0,None)
    # rock : ribs running down from the ridge, only just visible, lit from behind
    warp=fbm(seed+1,500,500,4)*60;R=fbm(seed,360,900,6,True);xi=np.clip(X+warp,0,W-1).astype(np.float32);yi=np.broadcast_to(Y+TOP,(H,W)).astype(np.float32);R=cv2.remap(R,xi,yi,cv2.INTER_LINEAR)
    gx=cv2.Sobel(cv2.GaussianBlur(R,(0,0),2.2),cv2.CV_32F,1,0,ksize=5)/16*np.sign(sx-X+1e-3);lit=np.clip(gx,0,1.5)
    base=A(.022,.018,.014)+(lit*np.exp(-dp/520)*rock*.95)[...,None]*A(.100,.066,.022)
    hz=np.clip((Y-(fog-560))/640,0,1)**1.7*np.exp(-((X-sx)/1500)**2);base=base+hz[...,None]*A(.118,.079,.026)
    rim=np.exp(-dp/4.5)*np.exp(-((X-sx)/760)**2)*.75*(Y>=ridge-1);base=base+rim[...,None]*A(1,.70,.26)
    return img*(1-m[...,None])+base*m[...,None]
def mist(img,y,h,seed,a,sx):
    f=np.clip(.62+.42*fbm(seed,1500,260,5),0,1.6);g=np.exp(-((Y-y)/h)**2)*f*(.45+.55*np.exp(-((X-sx)/900)**2))*a;return img*(1-np.clip(g,0,1)[...,None]*.55)+g[...,None]*A(.215,.148,.052)
def hill(img,y,trees,top,bot,fall):
    m=np.maximum(np.clip((Y-y)+.5,0,1),trees)[...,None];d=np.clip((Y-y)/fall,0,1)[...,None];return img*(1-m)+(top*(1-d)+bot*d)*m
def finish(im,out,lights=(),bloom=None):
    g=np.zeros((H,W),np.float32)
    for x,y,s,v in lights:cv2.circle(g,(int(x),int(y+TOP)),s,float(v),-1,cv2.LINE_AA)
    im=im+g[...,None]*A(1,.82,.46)+(cv2.GaussianBlur(g,(0,0),10)*3.0)[...,None]*A(1,.64,.20)
    if bloom is not None:im=im+bloom
    # the light spills a little over the edges
    q=cv2.resize(np.clip(im-.55,0,None),(W//8,H//8),interpolation=cv2.INTER_AREA);im=im+cv2.resize(cv2.GaussianBlur(q,(0,0),9),(W,H),interpolation=cv2.INTER_CUBIC)*.30
    im=np.where(im>.8,.8+.2*(1-np.exp(-(im-.8)/.2)),im)
    f=np.clip((Y-2720)/520,0,1)[...,None];im=im*(1-f)+A(7,7,10)/255*f
    im=im+np.random.default_rng(9).normal(0,.0075,(H,W,1)).astype(np.float32);im=(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8);cv2.imwrite(out+'_tall.png',im);cv2.imwrite(out+'_a4.png',im[TOP:TOP+3369])
def valley(seed,y3,n=30):
    q=np.random.default_rng(seed);return y3
CS=12
FACE=[(0,.0),(.035,.075),(.09,.142),(.155,.182),(.22,.198),(.285,.196),(.335,.182),(.365,.163),(.392,.170),(.425,.205),(.458,.239),(.480,.250),(.499,.241),(.512,.213),(.524,.193),(.537,.197),(.552,.208),(.566,.204),(.577,.189),(.589,.195),(.604,.197),(.619,.184),(.633,.170),(.650,.171),(.672,.178),(.697,.171),(.722,.146),(.752,.108),(.792,.080)]
def prof(pts,sc=1.,smooth=8):f=PI([p[0] for p in pts],[p[1] for p in pts]);v=f(np.clip(X/W,pts[0][0],pts[-1][0])).astype(np.float32)*W*sc;return cv2.GaussianBlur(v[None],(0,0),smooth,borderType=cv2.BORDER_REPLICATE)[0]
def rough(y,seed,a=1.):return y-(n1(48,seed)*4.0+n1(16,seed+1)*2.6+n1(5,seed+2)*1.5)*a
def lower(im,sx,seed,skip=None):
    y2=2440-55*np.sin(X/W*3.2+seed)+n1(190,seed+5)*32+n1(9,seed+6)*2;y3=2700+95*np.sin(X/W*2.6+2.6+seed*.7)+n1(260,seed+8)*28
    im=mist(im,2330,150,seed+30,1.,sx);im=hill(im,y2,treemask(y2,seed+11,44,7.5),A(.020,.016,.013),A(.034,.024,.013),300);im=mist(im,2620,85,seed+31,.42,sx);im=hill(im,y3,treemask(y3,seed+13,88,13),A(.011,.010,.010),A(7,7,10)/255,240)
    q=np.random.default_rng(seed+21);L=[]
    for _ in range(3):
        cx=q.uniform(.12,.88)*W
        for _ in range(q.integers(3,7)):
            x=cx+q.normal(0,95)
            if 20<x<W-20:
                yy=y2[int(x)]+q.uniform(70,200)
                if yy<y3[int(x)]-85:L.append((x,yy,int(q.choice([2,3,3,4])),q.uniform(.6,1)))
    return im,L
def horizon():
    P=[(x-.045,y) for x,y in FACE]+[(.80,.078),(.88,.094),(.97,.120),(1.1,.14)];P=[(-.2,-.05)]+P
    y=rough(2335-prof(P,1.32),1);sx,sy=.625*W,1790;im=sky(sx,sy);y0=2060-90*np.sin(X/W*5+1)+n1(120,77)*26;im=hill(im,y0,np.zeros((H,W),np.float32),A(.215,.143,.046),A(.20,.133,.043),300)
    im=mountain(im,y,sx,41,trees=treemask(y,3,19,6.));im,L=lower(im,sx,0);finish(im,'horizon',L)
def two():
    global CS;CS=31
    s=.56;big=[(x*.66,y*.66) for x,y in FACE];small=[(x*.50,y*.50) for x,y in FACE];c=.545
    L=[(c-.012-x,y) for x,y in big][::-1];Rr=[(c+.012+x,y) for x,y in small];P=[(-.2,.075),(-.08,.066)]+L+Rr+[(.985,.046),(1.2,.075)]
    y=rough(2230-prof(P,1.42,6)-40,1);sx,sy=c*W,1985;im=sky(sx,sy,1.03);im=mountain(im,y,sx,52,trees=treemask(y,5,17,6.));im,Lg=lower(im,sx,3);finish(im,'two',Lg)
def cat():
    global CS;CS=47
    B=prof([(-.2,-.02),(-.06,.0),(.02,.045),(.10,.110),(.19,.175),(.28,.222),(.37,.245),(.45,.243),(.52,.222),(.575,.192),(.62,.165),(.66,.150),(1.2,.0)],1.25,14)
    Hd=[(.585,.0),(.606,.120),(.622,.172),(.634,.205),(.645,.238),(.653,.252),(.664,.243),(.682,.222),(.700,.210),(.735,.207),(.768,.209),(.786,.222),(.803,.243),(.814,.252),(.822,.238),(.833,.205),(.847,.170),(.866,.132),(.884,.096),(.905,.064),(.93,.046),(.97,.034),(1.03,.018),(1.2,-.02)]
    h=np.interp(X/W,*zip(*Hd)).astype(np.float32)*W*1.25;h=cv2.GaussianBlur(h[None],(0,0),7,borderType=cv2.BORDER_REPLICATE)[0]
    v=np.where(X<.66*W,np.maximum(B,h),h);v=cv2.GaussianBlur(v.astype(np.float32)[None],(0,0),4,borderType=cv2.BORDER_REPLICATE)[0]
    y=rough(2300-v,1,.8);sx,sy=.665*W,1800;im=sky(sx,sy);y0=2090-70*np.sin(X/W*4+2)+n1(120,78)*24;im=hill(im,y0,np.zeros((H,W),np.float32),A(.215,.143,.046),A(.20,.133,.043),300)
    im=mountain(im,y,sx,63,rock=.55,trees=treemask(y,7,17,6.));im,L=lower(im,sx,6)
    # the little house on the front hill, one window still lit
    hx2,hy=.285*W,2560;cv2.fillPoly(im,[np.int32([[hx2-52,hy+TOP+60],[hx2-52,hy+TOP],[hx2-64,hy+TOP+2],[hx2,hy+TOP-50],[hx2+64,hy+TOP+2],[hx2+52,hy+TOP],[hx2+52,hy+TOP+60]])],(.014,.012,.011),cv2.LINE_AA);cv2.rectangle(im,(int(hx2+26),int(hy+TOP-62)),(int(hx2+38),int(hy+TOP-20)),(.014,.012,.011),-1)
    g=np.zeros((H,W),np.float32);cv2.rectangle(g,(int(hx2-13),int(hy+TOP+10)),(int(hx2+13),int(hy+TOP+38)),1.,-1);b=g[...,None]*A(1.2,.90,.46)+(cv2.GaussianBlur(g,(0,0),16)*1.5+cv2.GaussianBlur(g,(0,0),60)*2.5)[...,None]*A(1,.62,.18)
    finish(im,'cat',L,b)
if __name__=='__main__':
    for a in sys.argv[1:]:globals()[a]()
