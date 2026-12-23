# tall 3D letters in a dark room : some are lit, some are off
import bpy,sys,math,numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
WORD,LIT,OUT=sys.argv[1],set(map(int,sys.argv[2].split(','))) if sys.argv[2]!='-' else set(),sys.argv[3]
RX=int(sys.argv[4]);SP=int(sys.argv[5]);FONT=sys.argv[6];HGT=float(sys.argv[7]);BASE=float(sys.argv[8]);MODE=sys.argv[9] if len(sys.argv)>9 else 'wall'
F=TTFont(FONT);gs=F.getGlyphSet();cm=F.getBestCmap()
def contours(ch):
    p=DecomposingRecordingPen(gs);gs[cm[ord(ch)]].draw(p);C=[];c=[]
    for op,a in p.value:
        if op=='moveTo':c=[a[0]]
        elif op=='lineTo':c.append(a[0])
        elif op=='qCurveTo':
            pts=list(a);p0=c[-1]
            for k in range(len(pts)-1):
                q=pts[k];e=pts[k+1] if k==len(pts)-2 else((q[0]+pts[k+1][0])/2,(q[1]+pts[k+1][1])/2)
                for t in np.linspace(0,1,13)[1:]:c.append(((1-t)**2*p0[0]+2*t*(1-t)*q[0]+t*t*e[0],(1-t)**2*p0[1]+2*t*(1-t)*q[1]+t*t*e[1]))
                p0=e
        elif op=='curveTo':
            p0=c[-1];q,r,e=a
            for t in np.linspace(0,1,17)[1:]:c.append(tuple((1-t)**3*p0[i]+3*t*(1-t)**2*q[i]+3*t*t*(1-t)*r[i]+t**3*e[i] for i in(0,1)))
        elif op in('closePath','endPath'):
            if len(c)>2:
                if abs(c[0][0]-c[-1][0])+abs(c[0][1]-c[-1][1])<1e-6:c=c[:-1]
                C.append(c)
    return C
G=[contours(c) for c in WORD];cap=max(p[1] for c in contours('H') for p in c);adv=[F['hmtx'][cm[ord(c)]][0] for c in WORD]
TRK=float(sys.argv[11]) if len(sys.argv)>11 else 40
xs=[];x=0
for a in adv:xs.append(x);x+=a+TRK
x0=min(p[0] for c in G[0] for p in c);x1=max(p[0]+xs[-1] for c in G[-1] for p in c)
PW,PH=2.10,2.97;FULL=1.80 if MODE=='wall' else 1.36
s=FULL/(x1-x0);st=HGT/(cap*s)                    # stretch : keep the ends and the middle bar, pull the stems
def sy(y,ch):
    if ch in 'VMNWAK' or st<1.02:return y*s*st
    T=HGT/s;a=.20*cap;m0,m1=.40*cap,.62*cap;ex=T-cap      # units
    seg=[(0,0),(a,a),(m0,m0+ex*.5),(m1,m1+ex*.5),(cap-a,cap-a+ex),(cap,T)]
    if y<=0:return y*s
    if y>=cap:return (T+y-cap)*s
    return float(np.interp(y,*zip(*seg)))*s
B=bpy;B.ops.wm.read_factory_settings(use_empty=True);sc=B.context.scene
def mat(n):
    m=B.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links
W=(1,.70,.33)
face,nd,lk=mat('lit');b=nd['Principled BSDF'];b.inputs['Base Color'].default_value=(.02,.015,.01,1);b.inputs['Emission Color'].default_value=(1,.745,.40,1);b.inputs['Emission Strength'].default_value=1.0
off,nd,lk=mat('off');b=nd['Principled BSDF'];b.inputs['Base Color'].default_value=(.085,.070,.052,1);b.inputs['Roughness'].default_value=.42;b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.12
side,nd,lk=mat('side');b=nd['Principled BSDF'];b.inputs['Base Color'].default_value=(.03,.024,.018,1);b.inputs['Roughness'].default_value=.4
back,nd,lk=mat('back');b=nd['Principled BSDF'];b.inputs['Emission Color'].default_value=(*W,1);b.inputs['Emission Strength'].default_value=5.5
D=.075;Z=.055
for i,(g,ch) in enumerate(zip(G,WORD)):
    lit=i in LIT;ox=-PW/2+.15+(xs[i]-x0)*s
    for layer,(z,ex,m) in enumerate(((Z+D/2,D/2,None),)+(((Z*.35,.0,back),) if lit else())):
        cu=B.data.curves.new(ch,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH' if layer==0 else 'FRONT'
        for c in g:
            sp=cu.splines.new('POLY');sp.points.add(len(c)-1)
            for q,(px,py) in zip(sp.points,c):q.co=(px*s,sy(py,ch),0,1)
            sp.use_cyclic_u=True
        cu.extrude=ex;cu.bevel_depth=.0045 if layer==0 and ch not in 'RBMVN' else 0;cu.bevel_resolution=2
        pass
        o=B.data.objects.new(ch,cu);sc.collection.objects.link(o);o.location=(ox,-PH/2+BASE,z)
        if layer==0:
            dg=B.context.evaluated_depsgraph_get();me=B.data.meshes.new_from_object(o.evaluated_get(dg));B.data.objects.remove(o);o=B.data.objects.new(ch,me);sc.collection.objects.link(o);o.location=(ox,-PH/2+BASE,z)
            me.materials.clear();me.materials.append(side if lit else off);me.materials.append(face if lit else off)
            for p in me.polygons:p.material_index=1 if p.normal.z>.98 and p.center.z>0 else 0
        else:cu.materials.append(back);o.rotation_euler=(0,math.pi,0);o.scale=(-1,1,1);o.visible_camera=False
# wall
wall,nd,lk=mat('wall');b=nd['Principled BSDF'];b.inputs['Base Color'].default_value=(.040,.034,.028,1);b.inputs['Roughness'].default_value=.72
nz=nd.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=42;nz.inputs['Detail'].default_value=8;bp=nd.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.10;bp.inputs['Distance'].default_value=.02;lk.new(nz.outputs['Fac'],bp.inputs['Height']);lk.new(bp.outputs['Normal'],b.inputs['Normal'])
B.ops.mesh.primitive_plane_add(size=9,location=(0,0,0));B.context.object.data.materials.append(wall)
if MODE=='home':      # the full stop is a little house : its windows are the QR code
    im=B.data.images.load('/home/claude/posters/qrwin.png');q,nd,lk=mat('qr');b=nd['Principled BSDF'];t=nd.new('ShaderNodeTexImage');t.image=im;t.interpolation='Cubic';b.inputs['Base Color'].default_value=(.01,.01,.01,1);lk.new(t.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.05
    S=.36;dep=D+.05;cx=PW/2-.15-S/2
    B.ops.mesh.primitive_cube_add(size=1,location=(cx,-PH/2+BASE+S/2,Z+dep/2-.004));B.context.object.scale=(S,S,dep);B.context.object.data.materials.append(side)
    B.ops.mesh.primitive_plane_add(size=S,location=(cx,-PH/2+BASE+S/2,Z+dep));o=B.context.object;o.data.materials.append(q)
    l=B.data.lights.new('q','AREA');l.energy=1.1;l.color=W;l.shape='SQUARE';l.size=S*.9;o=B.data.objects.new('q',l);sc.collection.objects.link(o);o.location=(cx,-PH/2+BASE+S/2,.05);o.rotation_euler=(math.pi,0,0)
    for dx,ry in((-S/2-.004,math.pi/2),):
        l=B.data.lights.new('s','AREA');l.energy=.55;l.color=W;l.shape='RECTANGLE';l.size=dep*.8;l.size_y=S*.9;o=B.data.objects.new('s',l);sc.collection.objects.link(o);o.location=(cx+dx,-PH/2+BASE+S/2,Z+dep/2);o.rotation_euler=(0,ry,0)
# a breath of light so the dark letters can just be read
l=B.data.lights.new('k','AREA');l.energy=float(sys.argv[10]) if len(sys.argv)>10 else 5;l.color=(1,.76,.48);l.shape='RECTANGLE';l.size=.5;l.size_y=3.5;o=B.data.objects.new('k',l);sc.collection.objects.link(o);o.location=(2.7,1.5,1.5);v=o.location;o.rotation_euler=(v*1).to_track_quat('Z','Y').to_euler()
l=B.data.lights.new('k2','AREA');l.energy=float(sys.argv[10])*.75 if len(sys.argv)>10 else 5;l.color=(1,.76,.48);l.shape='RECTANGLE';l.size=.5;l.size_y=3.5;o=B.data.objects.new('k2',l);sc.collection.objects.link(o);o.location=(-2.6,.9,2.1);v=o.location;o.rotation_euler=(v*1).to_track_quat('Z','Y').to_euler()
w=B.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.0012,.0011,.001,1)
c=B.data.cameras.new('c');co=B.data.objects.new('c',c);sc.collection.objects.link(co);co.location=(0,0,9);c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=24*(9-Z-D)/PH;sc.camera=co
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=SP;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.sample_clamp_indirect=3;sc.render.resolution_x=RX;sc.render.resolution_y=round(RX*3369/2382);sc.view_settings.view_transform='Standard'
sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='16';sc.render.filepath=OUT;B.ops.render.render(write_still=True)
