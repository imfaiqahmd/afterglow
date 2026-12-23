import bpy,sys,math,random
from mathutils import Vector
RX,SP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];B=bpy;B.ops.wm.read_factory_settings(use_empty=True);sc=B.context.scene
def mat(n,col,ro,me=0,co=0,tex=None,em=0,emc=None):
    m=B.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me;b.inputs['Coat Weight'].default_value=co;b.inputs['Coat Roughness'].default_value=.05
    if tex:
        x=t.nodes.new('ShaderNodeTexImage');x.image=B.data.images.load('/home/claude/posters/st/'+tex);t.links.new(x.outputs[0],b.inputs['Base Color'])
        if em:t.links.new(x.outputs[0],b.inputs['Emission Color'])
    if em:
        b.inputs['Emission Strength'].default_value=em
        if emc:b.inputs['Emission Color'].default_value=(*emc,1)
    return m
def add(me,loc,rot=(0,0,0),s=(1,1,1),m=None):
    o=B.data.objects.new('o',me);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=s
    if m:o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    return o
def box(x0,x1,y0,y1,z0,z1,m,bev=.004):
    B.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=B.context.object;o.scale=(x1-x0,y1-y0,z1-z0);B.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if bev:d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=2
    return o
def lathe(prof,n=64):
    v=[];f=[]
    for r,z in prof:v+=[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z) for k in range(n)]
    for i in range(len(prof)-1):f+=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for k in range(n)]
    f.append(tuple((len(prof)-1)*n+k for k in range(n)));me=B.data.meshes.new('l');me.from_pydata(v,[],f)
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    me.materials.append(None);return me
def area(e,loc,tgt,s1,s2,c):
    l=B.data.lights.new('l','AREA');l.energy=e;l.color=c;l.shape='RECTANGLE';l.size=s1;l.size_y=s2;o=B.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(loc)-Vector(tgt)).to_track_quat('Z','Y').to_euler()
def pt(e,loc,s,c=(1,.62,.18)):
    l=B.data.lights.new('u','POINT');l.energy=e;l.color=c;l.shadow_soft_size=s;o=B.data.objects.new('u',l);sc.collection.objects.link(o);o.location=loc
def go(cam,tgt,lens,focus=None,f=2.8,bg=(.0025,.002,.0015)):
    from bpy_extras.object_utils import world_to_camera_view as W
    wd=B.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(*bg,1)
    c=B.data.cameras.new('c');co=B.data.objects.new('c',c);sc.collection.objects.link(co);co.location=cam;co.rotation_euler=(Vector(cam)-Vector(tgt)).to_track_quat('Z','Y').to_euler();c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=lens
    if focus:c.dof.use_dof=True;c.dof.focus_distance=(Vector(cam)-Vector(focus)).length;c.dof.aperture_fstop=f
    sc.camera=co;sc.render.resolution_x=RX;sc.render.resolution_y=round(RX*3786/2382);B.context.view_layer.update()
    if focus:print('focus at',[round(v,3) for v in W(sc,co,Vector(focus))])
    sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=SP;cy.use_denoising=True;cy.max_bounces=6;cy.sample_clamp_indirect=3;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='OPEN_EXR';sc.render.filepath=OUT;B.ops.render.render(write_still=True)
