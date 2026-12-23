import bpy,sys,math
from mathutils import Vector
RX,SP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
B=bpy;B.ops.wm.read_factory_settings(use_empty=True);sc=B.context.scene
def mat(n,col,ro,bump=0,sc_=30,stretch=(1,1,1),co=0):
    m=B.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro;b.inputs['Coat Weight'].default_value=co
    if bump:
        g=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=sc_;z.inputs['Detail'].default_value=8;p=t.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.01;t.links.new(g.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],z.inputs[0]);t.links.new(z.outputs['Fac'],p.inputs['Height']);t.links.new(p.outputs[0],b.inputs['Normal'])
        r=t.nodes.new('ShaderNodeMapRange');r.inputs[3].default_value=ro-.12;r.inputs[4].default_value=ro+.14;t.links.new(z.outputs['Fac'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Roughness'])
    return m
def box(x0,x1,y0,y1,z0,z1,m,bev=.004):
    B.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=B.context.object;o.scale=(x1-x0,y1-y0,z1-z0);B.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if bev:d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=3
    return o
wall=mat('w',(.10,.085,.068),.8,.25,60);dr=mat('d',(.13,.105,.078),.42,.12,9,(6,6,.5));fl=mat('f',(.16,.105,.058),.36,.18,7,(.5,9,1),.25);br=mat('k',(.85,.55,.22),.25);br.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
W,H,G=.92,2.08,.016       # door, gap under it
# wall with an opening, frame
box(-4,-W/2,0,.2,0,4,wall,0);box(W/2,4,0,.2,0,4,wall,0);box(-W/2,W/2,0,.2,H+G,4,wall,0)
for s in(-1,1):box(min(s*W/2,s*(W/2+.075)),max(s*W/2,s*(W/2+.075)),-.022,.0,0,H+G+.075,dr)
box(-W/2,W/2,-.022,0,H+G,H+G+.075,dr)
# door leaf : frame + sunken panels
box(-W/2+.0015,W/2-.0015,.030,.05,G,H+G-.001,dr,0)
for x0,x1,z0,z1 in((-W/2+.002,-W/2+.13,G,H+G-.002),(W/2-.13,W/2-.002,G,H+G-.002),(-W/2+.13,W/2-.13,G,G+.22),(-W/2+.13,W/2-.13,.96,1.10),(-W/2+.13,W/2-.13,H-.14,H+G-.002)):box(x0,x1,.008,.032,z0,z1,dr,.006)
# handle
B.ops.mesh.primitive_cylinder_add(radius=.026,depth=.008,location=(W/2-.065,.004,1.04),rotation=(math.pi/2,0,0));B.context.object.data.materials.append(br)
B.ops.mesh.primitive_cylinder_add(radius=.009,depth=.06,location=(W/2-.065,-.03,1.04),rotation=(math.pi/2,0,0));B.context.object.data.materials.append(br)
B.ops.mesh.primitive_cylinder_add(radius=.0095,depth=.125,location=(W/2-.118,-.056,1.04),rotation=(0,math.pi/2,0));B.context.object.data.materials.append(br)
box(-4,4,-6,3,-.1,0,fl,0)
# the lit room behind it, and somebody standing there
lit=B.data.materials.new('l');lit.use_nodes=True;b=lit.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,.70,.33,1);b.inputs['Emission Strength'].default_value=9
box(-1.5,1.5,1.6,1.62,0,1.6,lit,0)
l=B.data.lights.new('r','AREA');l.energy=210;l.color=(1,.72,.37);l.size=.5;o=B.data.objects.new('r',l);sc.collection.objects.link(o);o.location=(.05,1.25,.42);o.rotation_euler=(Vector(o.location)-Vector((0,-.6,-.12))).to_track_quat('Z','Y').to_euler()
blk=mat('x',(.01,.01,.01),.9)
for x in(-.105,.075):box(x-.042,x+.042,.10,.34,.0005,.12,blk,.01)
# hardly any light on this side
k=B.data.lights.new('k','AREA');k.energy=17;k.color=(1,.84,.62);k.size=1.2;o=B.data.objects.new('k',k);sc.collection.objects.link(o);o.location=(-2.1,-2.0,3.2);o.rotation_euler=(Vector(o.location)-Vector((.1,0,1.1))).to_track_quat('Z','Y').to_euler()
w=B.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.001,.0009,.0008,1)
c=B.data.cameras.new('c');co=B.data.objects.new('c',c);sc.collection.objects.link(co);co.location=(0,-6.2,1.12);co.rotation_euler=(math.pi/2,0,0);c.sensor_fit='VERTICAL';c.sensor_height=24;c.lens=24*6.2/3.20;c.shift_y=-.02;sc.camera=co
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=SP;cy.use_denoising=True;cy.max_bounces=6;cy.sample_clamp_indirect=4;sc.render.resolution_x=RX;sc.render.resolution_y=round(RX*3369/2382);sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='OPEN_EXR';sc.render.filepath=OUT;B.ops.render.render(write_still=True)
