import OpenEXR,cv2,subprocess,numpy as np;import sys as _s;_s.path.insert(0,'/home/claude/posters')
from dev import rd
RXX=int(_s.argv[1]);T=cv2.resize(rd('/home/claude/posters/st/'+_s.argv[4]),(max(RXX,min(2200,round(RXX*1.7))),round(max(RXX,min(2200,round(RXX*1.7)))*3786/2382)),interpolation=cv2.INTER_AREA).clip(0,30)
H_,W0=T.shape[:2];R0=max(3,int(W0*.0165));Yk,Xk=np.mgrid[-R0:R0+1,-R0:R0+1];q=np.hypot(Xk,Yk)/R0;K=np.clip((1-q)*R0+.5,0,1)*(.75+.5*q**4);K=(K/K.sum()).astype(np.float32)
pad=cv2.copyMakeBorder(T,R0*2,R0*2,R0*2,R0*2,cv2.BORDER_REPLICATE);bl=cv2.filter2D(pad,-1,K)[2*R0:-2*R0,2*R0:-2*R0];l=bl.mean(-1,keepdims=True);bl=(bl*.80+l*np.float32([1.10,.86,.55])*.20)*.78
w=np.clip((T.max(-1,keepdims=True)-.35)/.5,0,1);T1=T*np.minimum(1,1/np.maximum(T.max(-1,keepdims=True),1e-6));T1=T1*(1-w)+w*T1.max(-1,keepdims=True)*np.float32([1,.56,.13]);sh=T1*np.float32([1.1,1.,.85])*(1.05-.27*w);sh=sh+cv2.GaussianBlur(sh*w,(0,0),W0*.0035)*.22+cv2.GaussianBlur(sh*w,(0,0),W0*.014)*.30
for n,a in(('blur',bl),('sharp',sh)):OpenEXR.File({'type':OpenEXR.scanlineimage},{'RGB':np.ascontiguousarray(a.astype(np.float32))}).write(f'/home/claude/posters/st/_{n}.exr')
exec(open('/home/claude/posters/st/base.py').read())
def wmat(n,f,gl=0,mp=None):
    m=B.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');i=t.nodes.new('ShaderNodeTexImage');i.image=B.data.images.load(f'/home/claude/posters/st/_{f}.exr');i.extension='EXTEND';c=t.nodes.new('ShaderNodeTexCoord');g0=c.outputs['Window']
    if mp:
        k=t.nodes.new('ShaderNodeMapping');k.inputs['Scale'].default_value=(mp[0],mp[0],1);k.inputs['Location'].default_value=(mp[3]-mp[0]*mp[1],mp[4]-mp[0]*mp[2],0);t.links.new(g0,k.inputs[0]);g0=k.outputs[0]
    t.links.new(g0,i.inputs[0]);t.links.new(i.outputs[0],e.inputs[0])
    if gl:
        g=t.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.03;x=t.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=gl;t.links.new(e.outputs[0],x.inputs[1]);t.links.new(g.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs[0])
    else:t.links.new(e.outputs[0],o.inputs[0])
    return m
horn=mat('horn',(.030,.013,.005),.16,0,1);gold=mat('gold',(.85,.55,.20),.22,1);tab=mat('tab',(.034,.021,.012),.30,0,.12)
# rim outline : a soft panto shape, 5.6 x 4.7 cm
def outline(k,sg,n=120):
    P=[]
    for i in range(n):
        a=2*math.pi*i/n;c,s=math.cos(a),math.sin(a);e=2/2.45;x=2.72*k*math.copysign(abs(c)**e,c);z=2.28*k*math.copysign(abs(s)**e,s);x*=1+.075*z/2.28;P.append((sg*(3.42)+x,z))
    return P
ZC=2.62;tilt=math.radians(7);wrap=lambda x:-.012*x*x     # wearer's side faces the camera
def P3(x,z,o=0):return (x,wrap(x)*1.0+math.sin(tilt)*z*1.0+o,ZC+z*math.cos(tilt))
def tube(pts,r,m,cyc=False,rs=None,flat=None):
    c=B.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.use_fill_caps=True;s=c.splines.new('NURBS' if not cyc else 'POLY');s.points.add(len(pts)-1)
    for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=rs[i] if rs else 1
    s.use_cyclic_u=cyc
    if not cyc:s.order_u=4;s.use_endpoint_u=True;s.resolution_u=16
    s.use_smooth=True;o=B.data.objects.new('t',c);sc.collection.objects.link(o);c.materials.append(m);return o
for sg in(-1,1):
    lens=wmat(f'lens{sg}','sharp',.03,(1.7,.5+sg*.202,.44,.5+sg*.185,.525))
    O=outline(1,sg);rs=[1+.42*max(0,math.sin(2*math.pi*i/120)) for i in range(120)]
    tube([P3(x,z) for x,z in O],.235,horn,True,rs)
    me=B.data.meshes.new('l');me.from_pydata([P3(x,z,.05) for x,z in O],[],[tuple(range(120))]);me.materials.append(lens);sc.collection.objects.link(B.data.objects.new('l',me))
    # end piece, hinge and arm coming towards us
    ex=sg*6.35;e=P3(ex,1.45);tube([P3(sg*6.0,1.35),P3(sg*6.5,1.5),(sg*6.85,e[1]-.25,e[2]+.02),(sg*6.88,e[1]-.9,e[2])],.27,horn)
    A=[(sg*6.88,e[1]-.75,e[2]),(sg*6.78,e[1]-3.5,e[2]-.45),(sg*6.5,e[1]-7,e[2]-1.0),(sg*6.2,e[1]-9.5,e[2]-1.45),(sg*6.0,e[1]-11.3,e[2]-2.3),(sg*5.85,e[1]-13.4,.23)]
    tube(A,.21,horn,False,[1,.95,.95,1,1.25,1.35])
    for d in(.55,.80):B.ops.mesh.primitive_cylinder_add(radius=.075,depth=.62,location=(sg*6.62,e[1]-d,e[2]));B.context.object.data.materials.append(gold)
    # nose pad
    B.ops.mesh.primitive_uv_sphere_add(radius=1,segments=32,ring_count=16,location=P3(sg*.93,-.55,-.30),rotation=(.1,sg*.32,sg*.5));o=B.context.object;o.scale=(.13,.24,.55);o.data.materials.append(horn)
    for p in o.data.polygons:p.use_smooth=True
tube([P3(-1.0,.62),P3(-.55,1.02),P3(0,1.14),P3(.55,1.02),P3(1.0,.62)],.27,horn)
box(-60,60,-45,2.6,-3,0,tab,.12)
B.ops.mesh.primitive_plane_add(size=1,location=(0,60,0),rotation=(math.pi/2,0,0));o=B.context.object;o.scale=(200,200,1);o.data.materials.append(wmat('bg','blur'))
for sg in(-1,1):area(46,(sg*3.4,-.9,2.5),(sg*3.2,-8,-2.5),3.6,2.6,(1,.60,.20))
area(420,(-16,-14,20),(0,-2,2),6,14,(1,.80,.55));area(160,(18,-8,9),(3,-3,2),2,12,(1,.72,.42));area(110,(0,9,13),(0,0,2),14,2,(1,.7,.36))
for o in sc.objects:
    if o.type=='LIGHT' and abs(o.location.x)<4 and o.location.z<4:o.visible_glossy=False
go((0,-42,5.6),(0,0,4.5),24*42/27.5)
