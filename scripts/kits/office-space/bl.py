import bpy,math,random,os
from mathutils import Vector
O='/home/claude/osk/';T=O+'tex/'
def srgb(h):
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(c*2 for c in h);v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in v)+(1,)
def reset(w,h,samples=48,scale=2,transparent=True,cam=True,strength=1.0,world=.55):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=samples;s.cycles.use_denoising=True
    s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=4;s.cycles.transmission_bounces=4;s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False
    s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.03;s.render.use_persistent_data=False
    s.render.resolution_x=int(w*scale);s.render.resolution_y=int(h*scale);s.render.resolution_percentage=100
    s.render.film_transparent=transparent;s.view_settings.view_transform='Standard';s.view_settings.look='None'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transparent else 'RGB';s.render.image_settings.compression=15
    W,H=w/100,h/100
    if cam:
        c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(W,H);o=bpy.data.objects.new('c',c);o.location=(W/2,-H/2,30);s.collection.objects.link(o);s.camera=o;c.clip_end=100
    # one lamp, top left
    d=bpy.data.lights.new('sun','SUN');d.energy=2.55*strength;d.angle=math.radians(9);d.color=(1,.975,.94);o=bpy.data.objects.new('sun',d);o.rotation_euler=(Vector((.62,-.62,-1.05))).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
    area(( -W*.35,H*.30,9),(W*.42,-H*.45,0),5,1500*strength*(max(W,H)/11)**2*.16,(1,.965,.91),'key')
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;n=wd.node_tree.nodes;l=wd.node_tree.links
    bg=n.get('Background') or n.new('ShaderNodeBackground');out=n.get('World Output') or n.new('ShaderNodeOutputWorld')
    # soft room: brighter top left so metal and gloss have something to reflect
    # dark straight overhead, bright round the walls, brightest top left: flat gloss stays deep, edges catch the light
    tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');cr=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],sp.inputs[0])
    l.new(sp.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.0;e[0].color=(.75,.78,.85,1);e[1].position=.96;e[1].color=(.05,.055,.065,1);x=e.new(.62);x.color=(.55,.57,.62,1);x=e.new(.86);x.color=(.12,.125,.14,1)
    d1=n.new('ShaderNodeVectorMath');d1.operation='DOT_PRODUCT';d1.inputs[1].default_value=(-.62,.62,.48);l.new(tc.outputs['Generated'],d1.inputs[0])
    c2=n.new('ShaderNodeValToRGB');l.new(d1.outputs['Value'],c2.inputs[0]);e=c2.color_ramp.elements;e[0].position=.80;e[0].color=(0,0,0,1);e[1].position=.93;e[1].color=(3.2,3.1,2.9,1)
    ad=n.new('ShaderNodeVectorMath');ad.operation='ADD';l.new(cr.outputs[0],ad.inputs[0]);l.new(c2.outputs[0],ad.inputs[1]);l.new(ad.outputs[0],bg.inputs[0]);l.new(bg.outputs[0],out.inputs[0])
    bg.inputs[1].default_value=world
    return s
def area(loc,at,size,power,col=(1,1,1),name='a',sy=None):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.size=size;d.color=col
    if sy:d.shape='RECTANGLE';d.size_y=sy
    o=bpy.data.objects.new(name,d);o.location=loc;o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o);return o
def persp(loc,at,lens=60,fstop=None):
    s=bpy.context.scene;c=bpy.data.cameras.new('p');c.lens=lens;o=bpy.data.objects.new('p',c);o.location=loc;o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o);s.camera=o
    if fstop:c.dof.use_dof=True;c.dof.focus_distance=(Vector(at)-Vector(loc)).length;c.dof.aperture_fstop=fstop
    return o
def render(name):
    import time;t=time.time();s=bpy.context.scene;s.render.filepath=O+'out/'+name+'.png';bpy.ops.render.render(write_still=True);print('RENDERED',name,round(time.time()-t,1),'s',flush=True)
def link(o):bpy.context.scene.collection.objects.link(o);return o
# ---------- materials
def mat(col='#888888',rough=.5,metal=0,coat=0,bump=0,bscale=20,var=0,varscale=3,emit=None,estr=0,img=None,noise='NOISE',aniso=None,spec=None,imgemit=0,scratch=0,alpha=False,stretch=None,bdist=.02):
    m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;n=nt.nodes;l=nt.links;b=n.get('Principled BSDF')
    c=srgb(col) if isinstance(col,str) else col
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    if spec is not None:b.inputs['Specular IOR Level'].default_value=spec
    b.inputs['Base Color'].default_value=c;src=None
    tc=n.new('ShaderNodeTexCoord')
    if img:
        t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img if '/' in img else T+img+'.png',check_existing=True);t.interpolation='Cubic';l.new(tc.outputs['UV'],t.inputs[0]);src=t.outputs[0]
        if alpha:
            l.new(t.outputs[1],b.inputs['Alpha'])
    mp=n.new('ShaderNodeMapping');l.new(tc.outputs['Object'],mp.inputs[0])
    if stretch:mp.inputs['Scale'].default_value=stretch
    if var:
        v=n.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=varscale;v.inputs['Detail'].default_value=6;l.new(mp.outputs[0],v.inputs[0])
        r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=1-var;r.inputs[4].default_value=1+var*.4;l.new(v.outputs[0],r.inputs[0])
        x=n.new('ShaderNodeVectorMath');x.operation='SCALE';l.new(r.outputs[0],x.inputs['Scale'])
        if src:l.new(src,x.inputs[0])
        else:x.inputs[0].default_value=c[:3]
        src=x.outputs[0]
        rr=n.new('ShaderNodeMapRange');rr.inputs[1].default_value=.3;rr.inputs[2].default_value=.7;rr.inputs[3].default_value=max(0,rough-.12);rr.inputs[4].default_value=min(1,rough+.12);l.new(v.outputs[0],rr.inputs[0]);l.new(rr.outputs[0],b.inputs['Roughness'])
    if src:l.new(src,b.inputs['Base Color'])
    if imgemit and img:l.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=imgemit
    if emit:b.inputs['Emission Color'].default_value=srgb(emit);b.inputs['Emission Strength'].default_value=estr
    if bump:
        if noise=='WAVE':t2=n.new('ShaderNodeTexWave');t2.inputs['Distortion'].default_value=1.5
        elif noise=='VORONOI':t2=n.new('ShaderNodeTexVoronoi')
        else:t2=n.new('ShaderNodeTexNoise');t2.inputs['Detail'].default_value=8
        t2.inputs['Scale'].default_value=bscale;l.new(mp.outputs[0],t2.inputs[0])
        bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=bdist;l.new(t2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
ENAMEL=lambda c='#c00a12':mat(c,.24,0,1,var=.06,varscale=1.5,bump=.035,bscale=9,bdist=.01,spec=.35)
CHROME=lambda c='#dfe2e5',r=.30:mat(c,r,.55,.3)
BRUSHED=lambda c='#c9ccd0',r=.36:mat(c,r,.6,bump=.3,bscale=3,stretch=(1,70,1),bdist=.008,var=.05,varscale=1)
PLASTIC=lambda c='#d8d2bf',r=.48:mat(c,r,0,.08,bump=.12,bscale=60,var=.05,varscale=1.2,bdist=.008)
RUBBER=lambda c='#17181a':mat(c,.7,0,bump=.1,bscale=40)
PAPER=lambda img=None,c='#f6f3ea',a=False:mat(c,.82,0,bump=.16,bscale=14,img=img,alpha=a,bdist=.012,var=.035,varscale=1.4,spec=.25)
def fabric(c1='#a3b1b6',c2='#66757c',sc=15):
    """cubicle cloth: a real over-and-under weave with a fleck in it"""
    m=mat(c1,.95,spec=.15);nt=m.node_tree;n=nt.nodes;l=nt.links;b=n.get('Principled BSDF');tc=n.new('ShaderNodeTexCoord')
    ws=[]
    for d in('X','Y'):
        w=n.new('ShaderNodeTexWave');w.bands_direction=d;w.inputs['Scale'].default_value=sc;w.inputs['Distortion'].default_value=1.2;w.inputs['Detail'].default_value=2;w.inputs['Detail Scale'].default_value=3;l.new(tc.outputs['Object'],w.inputs[0]);ws.append(w)
    mx=n.new('ShaderNodeMath');mx.operation='MULTIPLY';l.new(ws[0].outputs[1],mx.inputs[0]);l.new(ws[1].outputs[1],mx.inputs[1])
    ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=14;ns.inputs['Detail'].default_value=9;ns.inputs['Roughness'].default_value=.75;l.new(tc.outputs['Object'],ns.inputs[0])
    ad=n.new('ShaderNodeMath');ad.operation='ADD';l.new(mx.outputs[0],ad.inputs[0]);l.new(ns.outputs[0],ad.inputs[1])
    cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[1].position=1.15 if False else 1;cr.color_ramp.elements[0].color=srgb(c2);cr.color_ramp.elements[1].color=srgb(c1);l.new(ad.outputs[0],cr.inputs[0]);l.new(cr.outputs[0],b.inputs['Base Color'])
    bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.7;bp.inputs['Distance'].default_value=.02;l.new(ad.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
# ---------- shapes. px,py = top-left in page pixels, z height in units of 100px
def finish(o,m,smooth=True):
    if m:o.data.materials.append(m)
    if smooth and o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
    return o
def box(px,py,w,h,z0,z1,m,r=6,seg=4,rot=0):
    """rounded slab"""
    W,H,D=w/100,h/100,z1-z0
    me=bpy.data.meshes.new('b');x,y,d=W/2,H/2,D/2
    v=[(-x,-y,-d),(x,-y,-d),(x,y,-d),(-x,y,-d),(-x,-y,d),(x,-y,d),(x,y,d),(-x,y,d)]
    me.from_pydata(v,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    o=link(bpy.data.objects.new('b',me));o.location=((px+w/2)/100,-(py+h/2)/100,(z0+z1)/2);o.rotation_euler[2]=math.radians(-rot)
    if r:
        b=o.modifiers.new('b','BEVEL');b.width=min(r/100,W*.49,H*.49,D*.49);b.segments=seg
        w_=o.modifiers.new('w','WEIGHTED_NORMAL')
    return finish(o,m)
def rrect(px,py,w,h,rad,z0,z1,m,bev=2,rot=0):
    """slab with big rounded corners (curve)"""
    W,H,R=w/100,h/100,rad/100;pts=[]
    for cx,cy,a0 in((W/2-R,H/2-R,0),(-W/2+R,H/2-R,90),(-W/2+R,-H/2+R,180),(W/2-R,-H/2+R,270)):
        for i in range(9):a=math.radians(a0+i*90/8);pts.append((cx+R*math.cos(a),cy+R*math.sin(a)))
    return outline(pts,z0,z1,m,bev,((px+w/2)/100,-(py+h/2)/100),rot)
def outline(pts,z0,z1,m,bev=2,at=(0,0),rot=0,holes=()):
    c=bpy.data.curves.new('o','CURVE');c.dimensions='2D';c.fill_mode='BOTH'
    for P in (pts,)+tuple(holes):
        s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
        for i,p in enumerate(P):s.points[i].co=(p[0],p[1],0,1)
    b=min(bev/100,(z1-z0)*.49);c.bevel_depth=b;c.bevel_resolution=3;c.extrude=(z1-z0)/2-b;c.offset=-b
    o=link(bpy.data.objects.new('o',c));o.location=(at[0],at[1],(z0+z1)/2);o.rotation_euler[2]=math.radians(-rot);c.materials.append(m);return o
def circ(r,n=64,cx=0,cy=0):return [(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def smooth(pts,n=10,closed=True):
    """catmull-rom through the points"""
    out=[];N=len(pts)
    for i in range(N if closed else N-1):
        p=[pts[(i+k)%N] if closed else pts[min(max(i+k,0),N-1)] for k in(-1,0,1,2)]
        for j in range(n):
            t=j/n;out.append(tuple(.5*((2*p[1][a])+(-p[0][a]+p[2][a])*t+(2*p[0][a]-5*p[1][a]+4*p[2][a]-p[3][a])*t*t+(-p[0][a]+3*p[1][a]-3*p[2][a]+p[3][a])*t**3) for a in(0,1)))
    return out
def sheet(px,py,w,h,z,m,rot=0,curl=0,seed=0,th=.006,lift=None,flat=False):
    """a piece of paper with its picture; curl lifts the corners a touch"""
    n=24;W,H=w/100,h/100;rnd=random.Random(seed or int(px*7+py));ph=[rnd.random()*6 for _ in range(4)];vs=[];fs=[];uv=[]
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n,j/n;x,y=(u-.5)*W,(v-.5)*H
            c=0
            if curl:
                c=curl*(abs(u-.5)*2)**3*(.4+.6*math.sin(ph[0]+v*2)**2)+curl*(abs(v-.5)*2)**3*(.4+.6*math.sin(ph[1]+u*2)**2)+curl*.12*math.sin(ph[2]+u*5+v*3)+curl*.12
            if lift:c+=lift(u,v)
            vs.append((x,y,c))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;fs.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('s');me.from_pydata(vs,[],fs);ul=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            k=me.loops[li].vertex_index;ul.data[li].uv=((k%(n+1))/n,(k//(n+1))/n)
    o=link(bpy.data.objects.new('s',me));o.location=((px+w/2)/100,-(py+h/2)/100,z);o.rotation_euler[2]=math.radians(-rot)
    if th:
        sd=o.modifiers.new('sd','SOLIDIFY');sd.thickness=th;sd.offset=-1
    return finish(o,m)
_f={}
def font(slug):
    if slug not in _f or _f[slug] not in bpy.data.fonts.values():_f[slug]=bpy.data.fonts.load(O+f'fonts/{slug}.ttf',check_existing=True)
    return _f[slug]
def text(s,cx,cy,size,z0,depth,m,f='alfa-slab-one',bev=1.2,width=None,rot=0,space=1):
    """raised lettering; cx,cy the middle of the caps, size = cap height in px"""
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=font(f);c.align_x='CENTER';c.align_y='CENTER';c.size=1;c.space_character=space
    o=link(bpy.data.objects.new('t',c));bpy.context.view_layer.update();H=c.body and bpy.data.objects[o.name].dimensions
    k=size/100/H.y;w=H.x*k
    if width and w>width/100:k*=(width/100)/w
    c.size=k;c.extrude=max(depth/2-bev/100,.001);c.bevel_depth=bev/100;c.bevel_resolution=3;c.offset=-bev/250
    bpy.context.view_layer.update();bb=[Vector(b) for b in o.bound_box];mx=sum(b.x for b in bb)/8;my=sum(b.y for b in bb)/8
    a=math.radians(-rot);o.rotation_euler[2]=a
    o.location=(cx/100-(mx*math.cos(a)-my*math.sin(a)),-cy/100-(mx*math.sin(a)+my*math.cos(a)),z0+depth/2);c.materials.append(m);return o
def cyl(cx,cy,r,z0,z1,m,bev=2,r2=None,n=64):
    me=bpy.data.meshes.new('c');o=link(bpy.data.objects.new('c',me));import bmesh;b=bmesh.new();bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r/100,radius2=(r2 if r2 is not None else r)/100,depth=z1-z0);b.to_mesh(me);b.free()
    o.location=(cx/100,-cy/100,(z0+z1)/2)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev/100;q.segments=4;q.limit_method='ANGLE';o.modifiers.new('w','WEIGHTED_NORMAL')
    return finish(o,m)
def lathe(prof,cx,cy,m,n=96,z=0):
    """spin (r px, z) round the page normal"""
    vs=[];fs=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for r,zz in prof:vs.append((r/100*math.cos(a),r/100*math.sin(a),zz))
    for i in range(n):
        for j in range(k-1):fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    me=bpy.data.meshes.new('l');me.from_pydata(vs,[],fs);ul=me.uv_layers.new();R=max(p[0] for p in prof)/100
    for p in me.polygons:
        for li in p.loop_indices:v=me.vertices[me.loops[li].vertex_index].co;ul.data[li].uv=(.5+v.x/2/R,.5+v.y/2/R)
    me.validate();me.update()
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    o=link(bpy.data.objects.new('l',me));o.location=(cx/100,-cy/100,z);return finish(o,m)
def ball(cx,cy,r,z,m,sz=1):
    return lathe([(r*math.sin(a*math.pi/24),z+sz*r/100*-math.cos(a*math.pi/24)) for a in range(25)],cx,cy,m,48)
def pin(cx,cy,c='#c8141b',z=.02,s=1):
    m=mat(c,.22,0,.6);lathe([(0,z),(5*s,z),(5*s,z+.10*s),(9*s,z+.13*s),(9*s,z+.16*s),(5.5*s,z+.19*s),(5*s,z+.32*s),(8*s,z+.37*s),(8.5*s,z+.41*s),(7*s,z+.44*s),(0,z+.45*s)],cx,cy,m,40)
def screw(cx,cy,r=7,z=.02,m=None,a=30):
    m=m or CHROME();lathe([(0,z+.05),(r*.6,z+.048),(r*.9,z+.03),(r,z+.0),(r,z-.03)],cx,cy,m,32);box(cx-r*.75,cy-r*.12,r*1.5,r*.24,z+.045,z+.055,mat('#2a2a2a',.8),0,rot=a)
def group(objs,name='g'):
    e=link(bpy.data.objects.new(name,None))
    for o in objs:o.parent=e
    return e
def newobjs(fn):
    a=set(bpy.data.objects);fn();return [o for o in bpy.data.objects if o not in a and o.type!='EMPTY' and o.parent is None]
# ---------- the red stapler, side on. Length L px, nose to the left
def stapler(px,py,L=700,flip=False,hw=None,red='#c00a12',open_=0):
    k=L/700;hw=hw or .55*k
    R=ENAMEL(red);C=CHROME('#e2e4e6',.16);B=RUBBER();D=mat('#303236',.35,1)
    P=lambda pts,n=8:[((x*k)/100,-(y*k)/100) for x,y in smooth(pts,n)]
    f=lambda x,y:((px+x*k)/100,-(py+y*k)/100)
    def mk():
        # rubber foot, base plate, anvil
        outline([((a*k)/100,-(b*k)/100) for a,b in [(34,232),(664,232),(668,247),(30,247)]],-hw*1.05,hw*1.05,B,2)
        outline(P([(22,214),(40,206),(120,206),(300,208),(470,206),(560,196),(610,176),(650,170),(676,186),(682,214),(674,234),(560,237),(300,237),(60,237),(26,232)]),-hw*1.12,hw*1.12+.08*k,R,11*k)
        outline(P([(50,198),(112,198),(116,206),(110,211),(52,211),(46,206)],5),-hw*.62,hw*.62,C,2)
        # magazine
        outline(P([(34,150),(60,143),(330,143),(600,146),(640,156),(640,176),(600,181),(330,186),(60,186),(36,180)],7),-hw*.70,hw*.70,C,3)
        outline(P([(30,146),(66,140),(76,150),(76,184),(64,191),(38,189),(30,180)],6),-hw*.80,hw*.80,D,3)
        # hinge
        outline(P([(560,138),(600,120),(650,122),(676,144),(684,180),(672,206),(620,212),(566,200),(552,170)]),-hw*.98,hw*1.02,R,14*k)
        # top arm: fat nose, long bow back to the hinge
        outline(P([(20,96),(28,66),(58,48),(110,40),(200,36),(320,42),(440,58),(540,82),(620,106),(666,128),(676,150),(652,164),(600,160),(520,146),(420,134),(300,130),(180,132),(90,136),(40,138),(22,122)]),-hw,hw+.12*k,R,26*k)
        # the pressed line down the side and the thumb pad
        outline(P([(96,92),(130,84),(230,80),(340,86),(450,100),(540,120),(548,127),(538,130),(440,118),(330,108),(220,104),(130,108),(98,104)]),hw*.98,hw+.155*k,R,5)
        outline(P([(56,45),(110,37),(200,33),(250,36),(248,44),(200,41),(110,45),(60,53)],6),-hw*.6,hw*.6,B,2)
    os_=newobjs(mk)
    pivot=[]
    def rv():
        cyl(px+622*k,py+162*k,15*k,hw*.95,hw*1.02+.16*k,CHROME('#d5d7da',.2),3);cyl(px+622*k,py+162*k,6*k,hw*1.0,hw*1.02+.185*k,D,1)
    piv=newobjs(rv)
    for o in os_:
        o.location.x+=px/100;o.location.y-=py/100
    g=os_+piv
    if flip:
        e=group(g);e.scale=(-1,1,1);e.location.x=(2*px+L)/100
    return g
