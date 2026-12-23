import bpy,sys,math,random
from mathutils import Vector
RX,SP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];B=bpy;B.ops.wm.read_factory_settings(use_empty=True);sc=B.context.scene;random.seed(8)
HZ=(.0125,.0088,.0044)
def mat(n,col,ro,me=0,co=0,em=None,haze=1.):
    m=B.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me;b.inputs['Coat Weight'].default_value=co;b.inputs['Coat Roughness'].default_value=.10
    o=t.nodes['Material Output'];c=t.nodes.new('ShaderNodeCameraData');r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=7.5;r.inputs[2].default_value=34;r.inputs[3].default_value=0;r.inputs[4].default_value=.97*haze;t.links.new(c.outputs['View Distance'],r.inputs[0]);pw=t.nodes.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=.62;t.links.new(r.outputs[0],pw.inputs[0]);e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*HZ,1);x=t.nodes.new('ShaderNodeMixShader');t.links.new(pw.outputs[0],x.inputs[0]);t.links.new(b.outputs[0],x.inputs[1]);t.links.new(e.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs['Surface']);return m
def drops(m,s=60,st=.35):
    t=m.node_tree;b=t.nodes['Principled BSDF'];v=t.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=s;g=t.nodes.new('ShaderNodeTexCoord');t.links.new(g.outputs['Object'],v.inputs['Vector']);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=.30;r.inputs[3].default_value=1;r.inputs[4].default_value=0;t.links.new(v.outputs['Distance'],r.inputs[0]);p=t.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=st;p.inputs['Distance'].default_value=.012;t.links.new(r.outputs[0],p.inputs['Height']);t.links.new(p.outputs[0],b.inputs['Normal'])
# one umbrella : 8 stretched panels, the edge pulled in between the ribs
def canopy(N=8,S=14,K=16,R=1.,H=.42):
    V=[(0,0,H)];F=[];n=N*S
    for k in range(1,K+1):
        q=k/K
        for i in range(n):
            a=2*math.pi*i/n;f=(i%S)/S;sag=math.sin(math.pi*f);rr=R*q*(1-.115*sag*q**1.6);z=H*(1-q**2.05)-.050*sag*math.sin(math.pi*min(1,q*1.05))*q;V.append((rr*math.cos(a),rr*math.sin(a),z))
    for i in range(n):F.append((0,1+i,1+(i+1)%n))
    for k in range(K-1):
        for i in range(n):a=1+k*n+i;b=1+k*n+(i+1)%n;F.append((a,a+n,b+n,b))
    me=B.data.meshes.new('c');me.from_pydata(V,[],F)
    for p in me.polygons:p.use_smooth=True
    # keep the seams crisp
    es=set()
    for i in range(0,n,S):
        c=[0]+[1+k*n+i for k in range(K)]
        for a,b in zip(c,c[1:]):es.add((min(a,b),max(a,b)))
    me.update();at=me.attributes.new('sharp_edge','BOOLEAN','EDGE')
    for e in me.edges:at.data[e.index].value=(min(e.vertices),max(e.vertices)) in es
    return me
def ribs(m,N=8,R=1.,H=.42):
    cu=B.data.curves.new('r','CURVE');cu.dimensions='3D';cu.bevel_depth=.0065
    for i in range(N):
        a=2*math.pi*i/N;s=cu.splines.new('POLY');s.points.add(16)
        for k in range(17):q=k/16*1.03;s.points[k].co=(R*q*math.cos(a),R*q*math.sin(a),H*(1-min(q,1)**2.05)+.004-(.012 if q>1 else 0),1)
    cu.materials.append(m);return cu

black=[mat(f'b{i}',c,r,0,.45) for i,(c,r) in enumerate((((.016,.015,.015),.36),((.026,.022,.018),.42),((.012,.012,.014),.32),((.036,.030,.024),.46)))]
for m in black:drops(m)
dk=mat('dk',(.05,.045,.04),.35,.8);coat=mat('coat',(.003,.003,.003),.95)
gold=mat('gold',(.05,.032,.012),.42,0,.35);drops(gold,60,.3);t=gold.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,.56,.13,1)
g=t.nodes.new('ShaderNodeTexCoord');mu=t.nodes.new('ShaderNodeVectorMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=(1,1,0);le=t.nodes.new('ShaderNodeVectorMath');le.operation='LENGTH';t.links.new(g.outputs['Object'],mu.inputs[0]);t.links.new(mu.outputs[0],le.inputs[0]);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.05;r.inputs[2].default_value=1.;r.inputs[3].default_value=.05;r.inputs[4].default_value=.62;t.links.new(le.outputs['Value'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Emission Strength'])
me=canopy(H=.56);rb=ribs(dk,H=.56)
B.ops.mesh.primitive_cone_add(radius1=.024,radius2=.010,depth=.15);tip=B.context.object.data;B.data.objects.remove(B.context.object);tip.materials.append(dk)
B.ops.mesh.primitive_cylinder_add(radius=.012,depth=1.3);sh=B.context.object.data;B.data.objects.remove(B.context.object);sh.materials.append(dk)
B.ops.mesh.primitive_uv_sphere_add(radius=1,segments=32,ring_count=16);bd=B.context.object.data;B.data.objects.remove(B.context.object);bd.materials.append(coat)
for p in bd.polygons:p.use_smooth=True
me.materials.append(None)
def put(x,y,s,z,rot,tl,m,person=True):
    for d,dz,sc_ in((me,0,1),(rb,0,1),(tip,.62,1),(sh,-.1,1)):
        o=B.data.objects.new('u',d);sc.collection.objects.link(o);o.scale=(s,s,s);o.rotation_euler=(tl[0],tl[1],rot);o.location=Vector((x,y,z))+o.rotation_euler.to_matrix()@Vector((0,0,dz*s))
        if d is me:o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    if person:
        for zz,a,bb,c in((z-.62,.235,.16,.30),(z-1.15,.21,.17,.62),(z-.22,.095,.11,.13)):
            o=B.data.objects.new('p',bd);sc.collection.objects.link(o);o.location=(x+tl[1]*.2,y+.03,zz);o.scale=(a,bb,c);o.rotation_euler=(0,0,random.uniform(-.4,.4))
G=(.34,4.55);put(G[0],G[1],.60,2.16,.3,(-.05,.05),gold,False)
n=0
for j in range(52):
    y=-.55+j*.80
    for i in range(-15-j//2,16+j//2):
        x=(i+.5*(j%2))*1.0+random.gauss(0,.10);yy=y+random.gauss(0,.15)
        if abs(x)>1.9+(yy+6.8)*.36:continue
        if (x-G[0])**2+((yy-G[1])*1.0)**2<1.00**2:continue
        if yy>13 and random.random()<.12:continue
        put(x,yy,random.uniform(.52,.60),random.uniform(1.97,2.22),random.uniform(0,6.3),(random.gauss(-.05,.09),random.gauss(0,.09)),random.choice(black),yy<16);n+=1
print('umbrellas',n)
st=mat('s',(.05,.040,.028),.18);B.ops.mesh.primitive_plane_add(size=160,location=(0,40,0));B.context.object.data.materials.append(st)
def area(e,loc,tgt,s1,s2,c):
    l=B.data.lights.new('l','AREA');l.energy=e;l.color=c;l.shape='RECTANGLE';l.size=s1;l.size_y=s2;o=B.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(loc)-Vector(tgt)).to_track_quat('Z','Y').to_euler()
def pt(e,loc,s,c=(1,.62,.18)):
    l=B.data.lights.new('u','POINT');l.energy=e;l.color=c;l.shadow_soft_size=s;o=B.data.objects.new('u',l);sc.collection.objects.link(o);o.location=loc
pt(62,(G[0],G[1]-.05,1.80),.06);pt(20,(G[0],G[1]-.1,2.02),.05);pt(5,(G[0],G[1],3.0),.25)
area(620,(-3,24,11),(0,4,2),6,2,(1,.76,.46));area(130,(6,-3,7),(0,4,2),1,3,(1,.80,.58))
wd=B.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(*HZ,1)
c=B.data.cameras.new('c');co=B.data.objects.new('c',c);sc.collection.objects.link(co);co.location=(0,-6.6,5.35);tg=Vector((0,5.6,2.35));co.rotation_euler=(co.location-tg).to_track_quat('Z','Y').to_euler();c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=44;c.dof.use_dof=True;c.dof.focus_distance=(co.location-Vector((G[0],G[1],2.3))).length;c.dof.aperture_fstop=.9;sc.camera=co
from bpy_extras.object_utils import world_to_camera_view as W
sc.render.resolution_x=RX;sc.render.resolution_y=round(RX*3786/2382);B.context.view_layer.update();print('G at',tuple(round(v,3) for v in W(sc,co,Vector((G[0],G[1],2.3)))))
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=SP;cy.use_denoising=True;cy.max_bounces=5;cy.sample_clamp_indirect=3;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='OPEN_EXR';sc.render.filepath=OUT;B.ops.render.render(write_still=True)
