import bpy,sys,math,numpy as np
RX,SP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
B=bpy;B.ops.wm.read_factory_settings(use_empty=True);sc=B.context.scene
# height field of an open hand, built from soft capsules
def cap(X,Y,a,b,ra,rb,k=1.):
    ax,ay=a;bx,by=b;dx,dy=bx-ax,by-ay;t=np.clip(((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy),0,1);d=np.hypot(X-ax-t*dx,Y-ay-t*dy);r=ra+(rb-ra)*t;return np.sqrt(np.clip(r*r-d*d,0,None))*k
def sm(a,b,k=.018):h=np.clip(.5+.5*(a-b)/k,0,1);return b*(1-h)+a*h+k*h*(1-h)*((a>0)|(b>0))
def hand(X,Y):
    c=[]
    F=[((-.205,.10),(-.262,.36),(-.292,.545),.062,.056,.047),((-.075,.135),(-.092,.45),(-.100,.690),.066,.060,.050),((.060,.13),(.078,.42),(.092,.640),.064,.058,.048),((.188,.075),(.240,.30),(.272,.455),.055,.049,.041)]
    h=np.zeros_like(X)
    for a,b,e,r0,r1,r2 in F:f=np.maximum(cap(X,Y,a,b,r0,r1),cap(X,Y,b,e,r1,r2));h=np.maximum(h,f)
    th=np.maximum(cap(X,Y,(-.14,-.20),(-.335,-.02),.100,.066),cap(X,Y,(-.345,-.03),(-.455,.135),.064,.050))
    rho=(np.abs((X-.005+.02*(Y+.1))/.222)**2.5+np.abs((Y+.135)/.335)**2.5);pal=.128*np.sqrt(np.clip(1-rho,0,None))
    rh=(((X+.115)/.135)**2+((Y+.20)/.20)**2);th=np.maximum(th,.128*np.sqrt(np.clip(1-rh,0,None)))
    p=sm(pal,th,.03);h=sm(h,p,.03)
    # a hollow in the palm, creases
    h=h-.022*np.exp(-((X-.01)/.10)**2-((Y+.10)/.12)**2)*(h>0)
    return np.clip(h,0,None)
def mat(n,col,ro,me=0,co=0):
    m=B.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me;b.inputs['Coat Weight'].default_value=co;return m
gold=mat('g',(.95,.60,.22),.30,1);blk=mat('b',(.012,.011,.010),.5)
P=.0245;R=.0098
import bmesh
bm=bmesh.new();n=20;prof=[(R*.42,-.40),(R*.42,-.012),(R,-.010),(R*1.0,-.003),(R*.86,.0025),(R*.55,.0052),(R*.2,.0066)]
rings=[[bm.verts.new((r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z)) for k in range(n)] for r,z in prof]
for a,b in zip(rings,rings[1:]):
    for k in range(n):bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k]))
bm.faces.new(rings[-1]);me=B.data.meshes.new('pin');bm.to_mesh(me)
for p in me.polygons:p.use_smooth=True
me.materials.append(gold)
t=gold.node_tree;b=t.nodes['Principled BSDF'];oi=t.nodes.new('ShaderNodeObjectInfo');t.links.new(oi.outputs['Color'],b.inputs['Base Color'])
rng=np.random.default_rng(3);nx=int(2.4/P);ny=int(3.3/(P*.866));C0=(.08,.24);S=1.62;cnt=0
pts=np.array([((i+.5*(j%2))*P-1.2,j*P*.866-1.65) for j in range(ny) for i in range(nx)]);X,Y=pts.T
A=math.radians(-9);xx,yy=(X-C0[0])/S,(Y-C0[1])/S;x2,y2=xx*math.cos(A)-yy*math.sin(A),xx*math.sin(A)+yy*math.cos(A)
import cv2
HM=np.load('/home/claude/posters/hand_h.npy');hh,hw=HM.shape;PXU=hh/2.48;u=((x2*S)*PXU+hw*.54).astype(np.float32);v=(hh*.47-(y2*S)*PXU).astype(np.float32);Hh=cv2.remap(HM,u[None],v[None],cv2.INTER_LINEAR,borderValue=0)[0]*.17
col=B.data.collections.new('p');sc.collection.children.link(col)
for (x,y),h in zip(pts,Hh):
    o=B.data.objects.new('p',me);o.location=(x,y,float(h)+rng.normal(0,.0011)+.012);o.rotation_euler=(rng.normal(0,.006),rng.normal(0,.006),0);k=min(1,max(0,h/.07))**.8;o.color=(.05+k*.95,.034+k*.68,.018+k*.32,1);col.objects.link(o)
B.ops.mesh.primitive_plane_add(size=6,location=(0,0,-.02));B.context.object.data.materials.append(blk)
def area(e,loc,tgt,sx,sy,c):
    l=B.data.lights.new('l','AREA');l.energy=e;l.color=c;l.shape='RECTANGLE';l.size=sx;l.size_y=sy;o=B.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc
    from mathutils import Vector
    o.rotation_euler=(Vector(loc)-Vector(tgt)).to_track_quat('Z','Y').to_euler();return o
area(135,(-1.7,2.0,1.75),(0,.2,.1),.55,.55,(1,.82,.56));area(22,(2.3,.2,1.2),(0,.2,.1),.3,2.2,(1,.74,.42));area(40,(0,0,4.5),(0,.2,0),2.2,2.2,(1,.82,.58))
w=B.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.0015,.0013,.0011,1)
PH=2.97;c=B.data.cameras.new('c');co=B.data.objects.new('c',c);sc.collection.objects.link(co);co.location=(0,0,6);c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=24*6/PH;sc.camera=co
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=SP;cy.use_denoising=True;cy.max_bounces=4;cy.sample_clamp_indirect=2;sc.render.resolution_x=RX;sc.render.resolution_y=round(RX*3369/2382);sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='OPEN_EXR';sc.render.filepath=OUT;B.ops.render.render(write_still=True)
