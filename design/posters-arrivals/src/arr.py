exec(open('/home/claude/posters/st/base.py').read());random.seed(12)
W_,H_=.62,.4133
me=B.data.meshes.new('s');NX,NY=14,8;V=[];Fc=[]
for j in range(NY+1):
    for i in range(NX+1):u,v=i/NX,j/NY;V.append(((u-.5)*W_,-.016*math.cos((u-.5)*2.4)+.006*math.sin(v*5+u*3),(v-.5)*H_))
for j in range(NY):
    for i in range(NX):a=j*(NX+1)+i;Fc.append((a,a+1,a+NX+2,a+NX+1))
me.from_pydata(V,[],Fc);uv=me.uv_layers.new()
for l in me.loops:k=l.vertex_index;uv.data[l.index].uv=((k%(NX+1))/NX,(k//(NX+1))/NY)
for p in me.polygons:p.use_smooth=True
me.materials.append(None)
def dark(i):
    m=mat(f's{i}',(.5,.5,.5),.75,tex=f's{i}.png');t=m.node_tree;x=[n for n in t.nodes if n.type=='TEX_IMAGE'][0];mx=t.nodes.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.inputs[2].default_value=(.34,.27,.18,1);t.links.new(x.outputs[0],mx.inputs[1]);t.links.new(mx.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);return m
S=[dark(i) for i in range(12)];glow=mat('gw',(1,.8,.45),.6,tex='mama.png',em=.62)
coat=[mat(f'c{i}',c,.9) for i,c in enumerate(((.010,.009,.008),(.018,.015,.012),(.013,.011,.010)))]
wood=mat('wd',(.05,.035,.02),.7)
B.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=20);sph=B.context.object.data;B.data.objects.remove(B.context.object);sph.materials.append(None)
for p in sph.polygons:p.use_smooth=True
G=(.20,3.1);last=[-1]*3
def person(x,y,hh,sg,m,lift):
    c=random.choice(coat);sx=x+random.gauss(0,.03);sz=hh+lift
    add(sph,(sx,y-.02,sz-.75),(0,0,0),(.013,.010,.72),wood)
    add(me,(sx,y-.05,sz),(random.gauss(-.10,.05),random.gauss(0,.055) if m is not glow else -.03,random.gauss(0,.10)),m=m);return (sx,y-.05,sz)
k=0
for j in range(22):
    y=-2.3+j*.62;n=int(2+(y+6)*.36/.80)+1
    for i in range(-n,n+1):
        x=(i+.5*(j%2))*.82+random.gauss(0,.05);yy=y+random.gauss(0,.07)
        if abs(x-G[0])<.72 and abs(yy-G[1])<.45:continue
        if abs(x-G[0])<.85 and G[1]-2.6<yy<G[1]:lift=-.30
        else:lift=random.uniform(-.02,.22)
        q=[t for t in range(12) if t not in last[-5:]];s=random.choice(q);last.append(s);person(x,yy,random.uniform(1.60,1.80),s,S[s],lift)
GP=person(G[0],G[1],1.78,0,glow,.20)
pt(5,(GP[0],GP[1]-.5,GP[2]-.1),.16,(1,.68,.28));pt(2.2,(GP[0],GP[1]+.2,GP[2]+.35),.12,(1,.66,.26))
# the hall : a glowing Arrivals board hanging far behind, lines of light on the ceiling
fl=mat('fl',(.03,.025,.02),.12);box(-20,20,-4,30,-.1,0,fl,0)
ar=mat('ar',(0,0,0),.4,tex='arr.png',em=.8);blk=mat('bk',(.006,.005,.005),.5);B.ops.mesh.primitive_plane_add(size=1,location=(0,12.5,2.98),rotation=(math.pi/2,0,0));o=B.context.object;o.scale=(3.0,3.0*400/1800,1);o.data.materials.append(ar);box(-1.58,1.58,12.52,12.75,2.59,3.37,blk,.02)

area(120,(-2.2,-3.6,6.5),(0,4,1.6),1.2,1.2,(1,.80,.55));area(160,(3.5,15,6.5),(0,5,1.8),5,1,(1,.76,.45))
go((0,-5.6,2.78),(0,4.2,1.98),41,GP,1.1)
