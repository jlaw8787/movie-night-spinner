"""Point Break props. Materials, lamp and basic shapes come from ../office-space/bl.py.
   python3 scenes.py door boards ...   SC and SM set the size and samples (drafts .8/16, finals 2/16)"""
import sys,os
H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H_,'..','office-space'))
import bl
bl.O=os.environ.get('KITWORK','/home/claude/pbk/');bl.T=bl.O+'tex/'
from bl import *
import numpy as np
A4P=(794,1123);A4L=(1123,794)
SC=float(os.environ.get('SC','2'));SM=int(os.environ.get('SM','16'))
OR='#e8590f';GOLD='#f7b52c';TEAL='#0f7f8f';NAVY='#0d2a4a';RED='#c3261c';CREAM='#f7efd9';INK='#1d1f22'
# ---------- materials of the beach
def _shift(m,seed):
    r=random.Random(seed)
    for n in m.node_tree.nodes:
        if n.type=='MAPPING':n.inputs['Location'].default_value=(r.random()*40,r.random()*40,r.random()*40)
    return m
def wood(c='#8d7a63',seed=0,along='x',dark='#4a3b2c',paint=None,wear=.5,rough=.75,grain=1):
    """weathered timber with the grain running along; paint leaves a coat that has flaked off in patches"""
    st=(.35,6,1) if along=='x' else (6,.35,1)
    m=mat(c,rough,0,bump=.55,bscale=4.2,stretch=st,bdist=.018,spec=.25);_shift(m,seed);nt=m.node_tree;n=nt.nodes;l=nt.links;b=n.get('Principled BSDF');mp=[x for x in n if x.type=='MAPPING'][0]
    g=n.new('ShaderNodeTexNoise');g.inputs['Scale'].default_value=3.4;g.inputs['Detail'].default_value=9;g.inputs['Roughness'].default_value=.68;l.new(mp.outputs[0],g.inputs[0])
    r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.62;r.color_ramp.elements[0].color=srgb(dark);r.color_ramp.elements[1].color=srgb(c);l.new(g.outputs[0],r.inputs[0]);src=r.outputs[0]
    if paint:
        tc=[x for x in n if x.type=='TEX_COORD'][0];mp2=n.new('ShaderNodeMapping');mp2.inputs['Scale'].default_value=(1,3,1) if along=='x' else (3,1,1);R=random.Random(seed+9);mp2.inputs['Location'].default_value=(R.random()*30,R.random()*30,0);l.new(tc.outputs['Object'],mp2.inputs[0])
        f=n.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=1.5;f.inputs['Detail'].default_value=11;f.inputs['Roughness'].default_value=.72;l.new(mp2.outputs[0],f.inputs[0])
        k=n.new('ShaderNodeValToRGB');k.color_ramp.elements[0].position=.30+.22*wear;k.color_ramp.elements[1].position=.33+.22*wear;l.new(f.outputs[0],k.inputs[0])
        t=n.new('ShaderNodeValToRGB');pc=srgb(paint);t.color_ramp.elements[0].position=.3;t.color_ramp.elements[1].position=.7;t.color_ramp.elements[0].color=tuple(x*.72 for x in pc[:3])+(1,);t.color_ramp.elements[1].color=pc;l.new(g.outputs[0],t.inputs[0])
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(k.outputs[0],mx.inputs[0]);l.new(src,mx.inputs[6]);l.new(t.outputs[0],mx.inputs[7]);src=mx.outputs[2]
    l.new(src,b.inputs['Base Color']);return m
def sand(c='#e2c48f',d='#b98f58',rip=.5):
    m=mat(c,.95,0,spec=.15);nt=m.node_tree;n=nt.nodes;l=nt.links;b=n.get('Principled BSDF');tc=n.new('ShaderNodeTexCoord')
    a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=1.1;a.inputs['Detail'].default_value=5;g=n.new('ShaderNodeTexNoise');g.inputs['Scale'].default_value=42;g.inputs['Detail'].default_value=3
    for x in(a,g):l.new(tc.outputs['Object'],x.inputs[0])
    w=n.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=.7;w.inputs['Distortion'].default_value=5;w.inputs['Detail'].default_value=3;w.inputs['Detail Scale'].default_value=.8;w.bands_direction='DIAGONAL';l.new(tc.outputs['Object'],w.inputs[0])
    s=n.new('ShaderNodeMath');s.operation='MULTIPLY_ADD';l.new(g.outputs[0],s.inputs[0]);s.inputs[1].default_value=.55;l.new(a.outputs[0],s.inputs[2])
    r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.5;r.color_ramp.elements[1].position=.95;r.color_ramp.elements[0].color=srgb(d);r.color_ramp.elements[1].color=srgb(c);l.new(s.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
    h=n.new('ShaderNodeMath');h.operation='MULTIPLY_ADD';l.new(g.outputs[0],h.inputs[0]);h.inputs[1].default_value=.35;wv=n.new('ShaderNodeMath');wv.operation='MULTIPLY';wv.inputs[1].default_value=rip;l.new(w.outputs[1],wv.inputs[0]);l.new(wv.outputs[0],h.inputs[2])
    p=n.new('ShaderNodeBump');p.inputs['Strength'].default_value=.55;p.inputs['Distance'].default_value=.12;l.new(h.outputs[0],p.inputs['Height']);l.new(p.outputs[0],b.inputs['Normal']);return m
def cloth(c,sc=26,b=.5):return mat(c,.88,0,bump=b,bscale=sc,noise='VORONOI',bdist=.012,spec=.15,var=.06,varscale=2)
def webbing(c):return mat(c,.7,0,bump=.6,bscale=14,noise='WAVE',stretch=(4,1,1),bdist=.012,spec=.2)
WAXM=lambda img:mat('#fff',.5,0,.12,img=img,bump=.5,bscale=6,bdist=.02,var=.05,varscale=2)
SAT=lambda c:mat(c,.32,0,.25,bump=.12,bscale=2,bdist=.02,stretch=(1,5,1))
# ---------- shapes
def grid(cx,cy,f,nu,nv,m,uv=None,wrap=False,rot=0,z=0):
    """a surface from f(u,v) -> x,y (page px, y down, about cx,cy) and z"""
    vs=[];uvs=[];fs=[]
    for j in range(nv+1):
        for i in range(nu+1):
            u,v=i/nu,j/nv;x,y,zz=f(u,v);vs.append((x/100,-y/100,zz));uvs.append(uv(u,v) if uv else (u,1-v))
    for j in range(nv):
        for i in range(nu):a=j*(nu+1)+i;fs.append((a,a+nu+1,a+nu+2,a+1))
    me=bpy.data.meshes.new('g');me.from_pydata(vs,[],fs);ul=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:ul.data[li].uv=uvs[me.loops[li].vertex_index]
    o=link(bpy.data.objects.new('g',me));o.location=(cx/100,-cy/100,z);o.rotation_euler[2]=math.radians(-rot);return finish(o,m)
from scenes_shape import hw
def board(cx,cy,w,h,art,rot=0,z=0,under=False,wax=True,leash=None):
    """a surfboard lying flat, nose up. art is printed over its whole box"""
    k=w/210;T=.20*k;os_=[]
    m=mat('#fff',.2,0,1,img=art,spec=.45,bump=.015,bscale=2,bdist=.02)
    def f(u,v):
        s=u*2-1;a=math.sin(s*math.pi/2);W=max(hw(v),.004)*w/2
        zz=T*(max(0,1-abs(a)**3.2))**.5*min(1,(v/.05+.12))*min(1,((1-v)/.03+.35))
        return a*W,(v-.5)*h,zz+.05*k
    uv=lambda u,v:(.5+math.sin((u*2-1)*math.pi/2)*hw(v)/2,1-v)
    os_.append(grid(0,0,f,40,160,m,uv))
    # the rail: a skirt down to the page so the board throws a proper shadow
    P=[(math.copysign(1,s)*hw(t)*w/200,-(t-.5)*h/100) for s,t in [(1,i/90) for i in range(91)]+[(-1,1-i/90) for i in range(91)]]
    os_.append(outline(P,-.01,.07*k,mat({'bd0':'#ffcb1a','bd1':'#dcebee','bd2':'#c3221a','bd3':'#f3ecda'}.get(art,'#eee9da'),.25,0,1),2*k))
    if under:
        F=mat(INK,.25,0,1)
        for x,y,r in((0,.90,0),(-.36,.80,7),(.36,.80,-7)):
            yy=(y-.5)*h;xx=x*w*.62
            def fin(u,v,xx=xx,yy=yy,L=58*k,r=r):
                q=v*(1-.0*u);y0=(q-.5)*L*(1-u*.62)+u*L*.42;x0=0
                th=3.4*k*(1-u*.6)*math.sin(math.pi*min(1,max(0,v)));return xx+(th if u<1 else 0),yy+y0,T+u*.62*k
            for sgn in(1,-1):
                def g(u,v,sgn=sgn,fin=fin,xx=xx):
                    a,b,c=fin(u,v);return xx+sgn*(a-xx),b,c
                o=grid(0,0,g,10,14,F);os_.append(o)
    else:
        os_.append(_cyl0(0,(.955-.5)*h,6*k,T*.55,T*.95+.05*k,mat(INK,.4,0,.4)))
        if wax:
            W=mat('#fbf6e6',.75,0,.05,bump=.6,bscale=7,bdist=.03);nt=W.node_tree;L_=nt.links;n=nt.nodes;b=n.get('Principled BSDF');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=5;t.inputs['Detail'].default_value=8;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.52;r.color_ramp.elements[1].position=.66;r.color_ramp.elements[1].color=(.42,.42,.42,1);nt.links.new(t.outputs[0],r.inputs[0]);
            tc=n.new('ShaderNodeTexCoord');vm=n.new('ShaderNodeVectorMath');vm.operation='DISTANCE';vm.inputs[1].default_value=(.5,.5,0);L_.new(tc.outputs['UV'],vm.inputs[0]);fd=n.new('ShaderNodeMapRange');fd.inputs[1].default_value=.28;fd.inputs[2].default_value=.5;fd.inputs[3].default_value=1;fd.inputs[4].default_value=0;L_.new(vm.outputs['Value'],fd.inputs[0])
            mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';L_.new(r.outputs[0],mu.inputs[0]);L_.new(fd.outputs[0],mu.inputs[1]);L_.new(mu.outputs[0],b.inputs['Alpha'])
            def fw(u,v):
                s=(u*2-1)*.72;t=.6+.3*v;W_=hw(t)*w/2;a=s;return a*W_,(t-.5)*h,T*(max(0,1-abs(a)**3.2))**.5+.058*k
            os_.append(grid(0,0,fw,24,40,W))
    e=group(os_);e.location=(cx/100,-cy/100,z);e.rotation_euler[2]=math.radians(-rot);return e
def _cyl0(x,y,r,z0,z1,m):return cyl(x,y,r,z0,z1,m,1)
def rope(P,r,m,z=.05,closed=False,twist=True):
    c=bpy.data.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=r/100;c.bevel_resolution=5;s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=not closed;s.use_cyclic_u=closed;s.order_u=4
    for q,p in zip(s.points,P):q.co=(p[0]/100,-p[1]/100,p[2] if len(p)>2 else z,1)
    o=link(bpy.data.objects.new('r',c));c.materials.append(m);return o
def bow(cx,cy,w,z=0,c='#121316',rot=0):
    k=w/100;M=SAT(c);os_=[]
    for s in(-1,1):
        def f(u,v,s=s):
            x=6+44*u;h=(9+16*u**.7)*(v*2-1);fold=.05*math.sin(v*math.pi*5)*(1-u*.75)
            return s*x*k,h*k,(.10+.20*math.sin(math.pi*min(1,u*.9+.12))*(1-(v*2-1)**2*.75)+fold)*k
        os_.append(grid(0,0,f,24,30,M))
    os_.append(rrect(-9*k,-10*k,18*k,20*k,6*k,.0,.34*k,M,5*k))
    e=group(os_);e.location=(cx/100,-cy/100,z);e.rotation_euler[2]=math.radians(-rot);return e
def ripcord(cx,cy,s,z=0,rot=0):
    """square red D handle on its cable"""
    k=s/100;R=ENAMEL('#c8190f');os_=[]
    P=[(-34,-30),(34,-30),(34,24),(12,34),(-12,34),(-34,24),(-34,-30)]
    c=[(x*k,y*k,.10*k) for x,y in[(-30,-34),(30,-34),(36,-28),(36,18),(28,28),(10,34),(-10,34),(-28,28),(-36,18),(-36,-28)]]
    os_.append(rope(c,6.5*k,R,closed=True));os_.append(cyl(0,42*k,7*k,.0,.2*k,CHROME(),2*k))
    os_.append(rope([(0,44*k,.1*k),(6*k,62*k,.09*k),(-10*k,82*k,.08*k),(8*k,104*k,.07*k)],1.7*k,CHROME()))
    e=group(os_);e.location=(cx/100,-cy/100,z);e.rotation_euler[2]=math.radians(-rot);return e
def sub(cx,cy,w,z=0,rot=0,bite=True):
    """half a meatball sub from above"""
    k=w/100;B=mat('#d08a3a',.5,0,.18,bump=.25,bscale=7,bdist=.02,var=.28,varscale=2.2);C=mat('#e9c07a',.8,bump=.5,bscale=22,bdist=.02);S=mat('#a3230d',.18,0,.8,var=.2);M=mat('#5d2412',.55,0,.35,bump=.8,bscale=11,bdist=.04,var=.25);G=mat('#ffd873',.3,0,.5,bump=.1,bscale=5);os_=[]
    for s in(-1,1):
        def f(u,v,s=s):
            a=u*math.pi;L=(50*(1-abs(v*2-1)**5*.16));x=(v*2-1)*46;end=(1-abs(v*2-1)**6)**.5
            return x*k,(s*17+math.cos(a)*13*end)*k,(math.sin(a)*(.21 if s>0 else .30)*end+.0)*k
        os_.append(grid(0,0,f,20,50,B))
    os_.append(rrect(-44*k,-9*k,88*k,18*k,8*k,.0,.12*k,S,4*k))
    for i,x in enumerate((-32,-11,10,31)):
        os_.append(ball(x*k,(-1+i%2*3)*k,11.5*k,.19*k,M));os_.append(ball((x+3)*k,(3-i%2*3)*k,7*k,.225*k,S,.8))
    def ch(u,v):
        x=(u*2-1)*42;y=(v*2-1)*(9+3*math.sin(u*19));return x*k,(y+1)*k,(.30+.035*math.sin(u*25)-.16*abs(v*2-1)**2)*k
    os_.append(grid(0,0,ch,60,8,G))
    e=group(os_);e.location=(cx/100,-cy/100,z);e.rotation_euler[2]=math.radians(-rot);return e
def puck(cx,cy,r,art,z=0,rot=0):
    k=r/111;m=WAXM(art);rnd=random.Random(art+str(int(cx)));ph=[rnd.random()*6 for _ in range(3)]
    o=lathe([(0,z+.15*k),(r*.8,z+.15*k),(r*.93,z+.143*k),(r*.985,z+.11*k),(r,z+.06*k),(r*.985,z-.02)],cx,cy,m,120);o.rotation_euler[2]=math.radians(-rot);return o
def button(cx,cy,r,art,z=.02,rot=0):
    m=mat('#fff',.22,0,1,img=art,spec=.4);k=r/100
    o=lathe([(0,z+.17*k)]+[(r*.94*math.sin(a/12*math.pi/2),z+.09*k+.08*k*math.cos(a/12*math.pi/2)) for a in range(1,13)]+[(r*.985,z+.05*k),(r,z+.01*k),(r*.97,z-.02*k)],cx,cy,m,120);o.rotation_euler[2]=math.radians(-rot);return o
def nail(x,y,z=.0,r=5):lathe([(0,z+.05),(r*.7,z+.045),(r,z+.02),(r,z-.02)],x,y,mat('#6d5a4c',.5,.5,var=.3,varscale=6),24)
def lantern(cx,cy,h,z=0,p=22):
    """hurricane lamp seen front on; its flame is a real light"""
    k=h/200;R=mat('#a3271a',.35,0,.6,var=.2,varscale=3,bump=.1,bscale=9);D=mat('#33302c',.45,.4)
    rrect(cx-46*k,cy+58*k,92*k,40*k,10*k,z,z+.62*k,R,7*k);rrect(cx-36*k,cy+44*k,72*k,18*k,5*k,z+.05*k,z+.55*k,D,3*k)
    for s in(-1,1):rope([(cx+s*42*k,cy+66*k,z+.3*k),(cx+s*58*k,cy+30*k,z+.3*k),(cx+s*56*k,cy-40*k,z+.3*k),(cx+s*30*k,cy-68*k,z+.3*k)],4.4*k,R)
    rrect(cx-32*k,cy-70*k,64*k,20*k,7*k,z+.02*k,z+.58*k,R,5*k);rrect(cx-22*k,cy-88*k,44*k,22*k,8*k,z+.1*k,z+.5*k,R,5*k)
    rope([(cx-24*k,cy-70*k,z+.3*k),(cx-30*k,cy-112*k,z+.34*k),(cx,cy-130*k,z+.36*k),(cx+30*k,cy-112*k,z+.34*k),(cx+24*k,cy-70*k,z+.3*k)],2.2*k,CHROME('#b9b4a8'))
    def gl(u,v):
        t=v;w=(20+17*math.sin(math.pi*min(1,t*1.02))**.8)*k;a=u*math.pi;return cx*0+math.cos(a)*w,(-50+96*t)*k,(math.sin(a)*w/100)+.12*k
    g=mat('#ffd58a',.08,0,1,emit='#ffb04a',estr=.9);g.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.55;grid(cx,cy,gl,24,24,g,z=z)
    def fl(u,v):
        w=11*k*math.sin(math.pi*v**.62);a=u*2*math.pi;return math.cos(a)*w,(-26+58*v)*k,math.sin(a)*w/100+.40*k
    grid(cx,cy,fl,20,20,mat('#fff2b8',.5,emit='#ffd873',estr=9),z=z)
    d=bpy.data.lights.new('fl','POINT');d.energy=p;d.color=(1,.62,.25);d.shadow_soft_size=.18;o=bpy.data.objects.new('fl',d);o.location=(cx/100,-cy/100,z+1.25*k+.2);link(o)
def planks(x,y,w,h,n,z,cols,wear=.5,along='x',seed=0,gap=2):
    r=random.Random(seed)
    for i in range(n):
        c=cols[i%len(cols)];m=wood('#93816b',seed*50+i,along,paint=c,wear=wear*(.75+r.random()*.5))
        dz=r.random()*.03
        if along=='x':box(x,y+i*h/n,w,h/n-gap,z-.14,z+dz,m,2.5,rot=(r.random()-.5)*.25)
        else:box(x+i*w/n,y,w/n-gap,h,z-.14,z+dz,m,2.5,rot=(r.random()-.5)*.25)
def tape(x,y,w,h,rot,z=.06,c='#e9dfae'):return box(x,y,w,h,z,z+.006,mat(c,.45,0,.3,var=.1),0,rot=rot)
# ---------- pages
def door():
    reset(*A4P,SM,SC)
    box(16,14,762,1095,-.3,-.14,mat('#2a211a',.9),6)
    planks(30,28,734,1067,12,0,(TEAL,'#12808c','#0e7482'),.42,seed=3)
    F=lambda s,a:wood('#a08a6c',s,a,'#55432f')
    box(14,12,766,30,-.1,.24,F(1,'x'),5);box(14,1081,766,30,-.1,.24,F(2,'x'),5);box(14,20,30,1083,-.1,.26,F(3,'y'),5);box(750,20,30,1083,-.1,.26,F(4,'y'),5)
    for x in(29,765):
        for y in(28,1096):nail(x,y,.26,6)
    # painted sign board, lamp hanging beside it
    box(164,74,574,106,.0,.13,wood('#b59c78',21,'x',paint='#f6ecd2',wear=.12),5,rot=-1);sheet(166,82,570,90,.137,mat('#fff',.6,img='sign',alpha=True),rot=-1,th=0);nail(182,126,.13);nail(722,118,.13)
    lantern(102,150,178,.02,20)
    E=ENAMEL(OR);text('POINT',397,318,176,.03,.40,E,'anton',3,width=650,space=1.12);text('BREAK',397,516,176,.03,.40,E,'anton',3,width=650,space=1.12)
    sheet(62,634,300,308,.05,mat('#fff',.85,img='rules',bump=.15,bscale=9,bdist=.012,var=.05),rot=-2,curl=.14,seed=4);nail(210,652,.07,6)
    board(640,800,132,392,'bd2',9,.06)
    for i,(x,y,r,a) in enumerate(((388,640,2.5,'tp1'),(384,742,-3,'tp2'))):sheet(x,y,170,78,.05+.01*i,mat('#fff',.6,img=a,bump=.25,bscale=10,bdist=.012),rot=r,seed=i+3,curl=.03)
    puck(444,906,48,'wx1',.02,-12);puck(530,868,42,'wx0',.02,10)
    # doors plate: a length of driftwood hung on rope
    R_=mat('#c9ae7c',.9,bump=.8,bscale=9,noise='WAVE',stretch=(2,2,2),bdist=.03)
    box(62,994,460,70,.02,.18,wood('#b59c78',31,'x',paint='#f6ecd2',wear=.14),6)
    button(706,1040,32,'b0',.02,8);button(636,1048,31,'b3',.02,-9);button(570,1040,31,'b2',.02,5)
    render('door')
def boards(under=False):
    reset(*A4L,SM,SC)
    for i in range(4):board(40+127+i*262,384,232,726,('bu' if under else 'bd')+str(i),0,0,under)
    render('boards-under' if under else 'boards')
def chute():
    reset(714,714,SM,SC*1.1)
    m=mat('#fff',.62,0,.05,img='chute',bump=.35,bscale=30,noise='VORONOI',bdist=.006,spec=.3)
    n=256;nr=60;vs=[];uv=[];fs=[]
    for j in range(nr+1):
        for i in range(n):
            a=2*math.pi*i/n;g=(a/(math.pi/4))%1;e=abs(g-.5)*2;t=j/nr
            R=3.5*math.cos(math.pi/8)/math.cos((a%(math.pi/4))-math.pi/8);r=t*R
            # each panel puffs between its seams, and pulls in along the hem
            z=.10+.22*t*(1-e**2.6)*(1-.35*t)+.03*math.sin(g*math.pi*6+j*.12)*t**2*(1-e)
            x,y=r*math.sin(a),r*math.cos(a);vs.append((x,y,z));uv.append((.5+x/7.14,.5+y/7.14))
    for j in range(nr):
        for i in range(n):b=(i+1)%n;fs.append((j*n+i,(j+1)*n+i,(j+1)*n+b,j*n+b))
    me=bpy.data.meshes.new('c');me.from_pydata(vs,[],fs);ul=me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:ul.data[li].uv=uv[me.loops[li].vertex_index]
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.normal_update()
    b.to_mesh(me);b.free();o=link(bpy.data.objects.new('c',me));o.location=(3.57,-3.57,0);finish(o,m)
    W=webbing('#f2ead2')
    for i in range(8):
        a=i*math.pi/4;R=3.5;pr=lambda r:(357+r*math.sin(a)*100,357-r*math.cos(a)*100)
        rope([(*pr(1.03),.13),(*pr(2),.13),(*pr(3.40),.12)],2.6,W)
        x,y=pr(3.27);lathe([(5,.15),(6.5,.18),(10,.16),(10.5,.08)],x,y,CHROME(),40);_c=cyl(x,y,5.2,.10,.165,mat('#1a1a1a',.9),0)
    render('chute')
def zone():
    reset(714,714,SM,SC*1.1)
    m=mat('#fff',.8,img='zone',bump=.5,bscale=26,bdist=.012,var=.06,varscale=2);lathe([(0,.05),(180,.055),(340,.05),(352,.045),(355,.0)],357,357,m,160)
    rope([(357+350*math.cos(i*math.pi/36),357+350*math.sin(i*math.pi/36),.055) for i in range(72)],4.5,mat('#c9ae7c',.9,bump=.9,bscale=6,noise='WAVE',bdist=.03),closed=True)
    render('zone')
def cards():
    reset(646,508,SM,4)
    X=(0,333);Y=(0,176,352);sl=lambda i:(X[i%2],Y[i//2])
    x,y=sl(0);box(x,y,313,156,-.2,0,cloth('#b5251c',9,.9),0)   # Johnny: the old football jersey
    for a in(14,284):box(x+a,y,15,156,0,.015,cloth('#d9dadc',9),0)
    sheet(x+40,y+22,233,86,.014,mat('#fff',.85,img='jersey',bump=.35,bscale=30,noise='WAVE',bdist=.006),th=.02);sheet(x+66,y+122,180,22,.014,mat('#fff',.6,img='lab0'),rot=-.7,th=.012)
    x,y=sl(1);G=lambda c:mat(c,.42,0,.25,spec=.3);box(x,y,313,156,-.2,0,G('#d7e9ed'),0)   # Bodhi: the deck of his board
    box(x,y+20,313,104,-.1,.004,G('#1d6f8b'),0);box(x,y+14,313,4,-.1,.004,G(GOLD),0);box(x,y+126,313,4,-.1,.004,G(GOLD),0);box(x,y+142,313,2.4,-.1,.004,mat('#b98a4a',.4),0)
    for i,(a,b_) in enumerate(((22,138),(292,10),(18,8))):ball(x+a,y+b_,3.5+i,.012,mat('#eaf6f8',.03,0,1),.5)
    x,y=sl(2);sheet(x,y,313,156,0,mat('#fff',.55,0,.15,img='check',bump=.5,bscale=3,bdist=.05),th=0)   # Pappas: lunch
    sheet(x+36,y+20,236,116,.05,mat('#fff',.85,img='docket',bump=.1,bscale=10,bdist=.01),rot=-1.2,curl=.05,seed=3);sub(x+284,y+126,62,.02,-24)
    x,y=sl(3);box(x,y,313,156,-.2,0,mat('#17191c',.75,0,.05,bump=.35,bscale=34,bdist=.01),0)   # Tyler: her wetsuit
    box(x+14,y,5,156,0,.012,mat(TEAL,.7),0);box(x+294,y,5,156,0,.012,mat(TEAL,.7),0)
    sheet(x+34,y+28,246,98,.02,mat('#fff',.7,img='lab3',bump=.3,bscale=26,bdist=.008),th=.03)
    x,y=sl(4);box(x,y,313,156,-.2,0,cloth('#2c4a63',22,.5),0)   # Roach: a parachute pack
    for a in(8,277):box(x+a,y,28,156,0,.03,webbing('#1a1c1f'),2)
    for a in(22,291):rimframe(x+a-17,y+12,34,22,4,5,.03,.075,CHROME(),2)
    sheet(x+44,y+26,226,92,.02,mat('#fff',.7,img='lab4',bump=.2,bscale=20,bdist=.008),th=.02);ripcord(x+290,y+92,40,.03)
    x,y=sl(5);box(x,y,313,156,-.2,0,wood('#6a3d20',5,'x','#3a1d0e',rough=.35),0)   # Harp: the desk at the Bureau
    rrect(x+16,y+20,281,116,7,0,.07,mat('#2a1810',.3,0,.7),5);sheet(x+28,y+32,257,92,.075,mat('#fff',.3,.5,.35,img='plate5',bump=.2,bscale=3,stretch=(1,60,1),bdist=.004),th=.015)
    for a,b_ in((23,27),(290,27),(23,129),(290,129)):screw(x+a,y+b_,3.6,.07,mat('#b98f36',.3,.6),a=a)
    render('cards')
def rimframe(x,y,w,h,rad,t,z0,z1,m,bev=5):
    def rr(x,y,w,h,R):
        P=[]
        for cx,cy,a0 in((x+w-R,y+R,0),(x+R,y+R,90),(x+R,y+h-R,180),(x+w-R,y+h-R,270)):
            for i in range(9):a=math.radians(a0+i*11.25);P.append(((cx+R*math.cos(a))/100,-(cy-R*math.sin(a))/100))
        return P
    return outline(rr(x,y,w,h,rad),z0,z1,m,bev,holes=(rr(x+t,y+t,w-2*t,h-2*t,max(2,rad-t)),))
def evidence():
    reset(714,668,SM,SC*1.15)
    for i,k in enumerate(('mask','lunch','sky','jump')):
        x,y=(i%2)*364,(i//2)*342
        sheet(x,y,350,326,0,mat('#fff',.85,img='ev_'+k,bump=.35,bscale=8,bdist=.015,var=.05,varscale=2),th=.01)
        sheet(x,y+167,350,27,.012,mat('#fff',.3,0,.5,img='tape',bump=.06,bscale=6),th=.004)
        # the window, the thing inside it, then the film over the top
        wx,wy,ww,wh=x+226,y+206,110,106
        box(wx,wy,ww,wh,-.02,.012,mat('#cfc8b6',.9,bump=.3,bscale=5),0)
        if k=='mask':bow(wx+55,wy+55,86,.02,rot=-14)
        if k=='lunch':sub(wx+55,wy+54,94,.02,-22)
        if k=='sky':puck(wx+54,wy+55,36,'wx3',.02,-16)
        if k=='jump':ripcord(wx+52,wy+34,60,.02,12)
        P=mat('#ffffff',.06,0,1,bump=.5,bscale=1.6,bdist=.10);P.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.035
        sheet(wx,wy,ww,wh,.36,P,th=0,lift=lambda u,v:-.33*(max(abs(u-.5),abs(v-.5))*2)**6+.02*math.sin(u*9+v*5))
        rimframe(wx-3,wy-3,ww+6,wh+6,4,5,.0,.03,mat('#e4ddcb',.6),1)
    render('evidence')
def face(w=560,h=760):
    """a rubber ex-president of nobody in particular: height map and paint on one grid"""
    nx,ny=561,761;X,Y=np.meshgrid(np.linspace(-1,1,nx),np.linspace(-1.36,1.36,ny))   # y down
    G=lambda cx,cy,sx,sy,r=0:np.exp(-((((X-cx)*np.cos(r)+(Y-cy)*np.sin(r))/sx)**2+((-(X-cx)*np.sin(r)+(Y-cy)*np.cos(r))/sy)**2))
    S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));A=np.abs(X)
    M=lambda cx,cy,sx,sy,r=0:G(cx,cy,sx,sy,r)+G(-cx,cy,sx,sy,-r)
    wid=.86-.13*S(.35,1.25,Y)-.10*S(-.6,-1.3,Y);q=(A/wid)**2.5+(np.abs(Y+.02)/1.27)**3.0
    base=1.75*np.clip(1-q,0,1)**.46
    z=base+.40*M(.345,-.36,.28,.10,.12)-.20*M(.37,-.17,.17,.10)+.13*M(.37,-.17,.13,.055)          # brow, socket, lid
    z+=.42*G(0,.05,.075,.30)+.62*G(0,.29,.12,.115)+.30*M(.135,.335,.065,.06)-.10*M(.075,.405,.03,.018)                        # nose
    z+=.32*M(.50,.24,.20,.20)+.14*M(.62,.62,.16,.22)                                             # cheeks, jowls
    fold=M(.335,.46,.035,.22,.42);z-=.11*fold                                                     # smile lines
    z-=.07*sum(np.exp(-((Y+.62+k*.085+.03*np.cos(X*5))/.014)**2)*S(.50,.2,A) for k in range(3))  # forehead lines
    z-=.10*M(.64,-.15,.09,.016,-.5)+.10*M(.64,-.10,.09,.016,.1)+.09*M(.64,-.05,.08,.016,.6)      # crow's feet
    my=.665-.42*X**2;mouth=np.clip(1-((X/.335)**2+((Y-my)/.105)**2),0,1);lip=np.exp(-((np.sqrt((X/.36)**2+((Y-my)/.135)**2)-1)/.15)**2)
    z+=.15*lip;teeth=S(0,.22,mouth);z=z*(1-teeth)+teeth*(z-.10)
    tx=(X/.092+.5)%1;ga=np.exp(-((np.minimum(tx,1-tx))/.07)**2)+np.exp(-((Y-my-.01)/.012)**2);z-=.055*np.clip(ga,0,1)*teeth
    z+=.30*G(0,1.0,.20,.13)-.06*G(0,1.0,.018,.10)                                                 # chin
    # hair: a high side-parted sweep
    line=-.86+.16*X**2+.05*np.exp(-((X-.05)/.35)**2)-.11*np.exp(-((X-.36)/.05)**2);side=S(.66,.72,A+.10*np.sin(Y*3))*S(.10,-.05,Y);H=np.clip(S(line+.03,line-.03,Y)+side,0,1)*(q<1)
    TH=np.arctan2(Y+.55,X-.36);comb=np.sin(TH*34+2.2*np.sin(Y*4+X*3))*.5+.38*np.sin(TH*83+3*np.sin(X*5));z+=H*(.24+.03*comb)+.24*G(-.22,-.92,.45,.17)*H-.10*np.exp(-((X-.36)/.022)**2)*H*(Y<-.7)
    brow=np.clip(M(.35,-.385,.22,.042,.14)*1.7-.45,0,1);z+=brow*(.06+.02*np.sin((X*np.sign(X)*.8+Y)*150))
    eye=(((A-.372)/.135)**2+((Y+.165)/.06)**2)<1   # about 60mm apart, 21mm wide at print size
    col=lambda h:np.array(srgb(h)[:3]);C=np.ones((ny,nx,3))*col('#e3a37c')
    mix=lambda C,c,a:C*(1-a[...,None])+col(c)*a[...,None]
    C=mix(C,'#d4694f',.45*np.clip(M(.52,.27,.20,.17)+.6*G(0,.29,.10,.09),0,1));C=mix(C,'#a85f42',np.clip(.35*fold+.35*M(.37,-.17,.17,.09)+.8*M(.075,.405,.032,.02),0,.8));C=mix(C,'#b4483c',.85*np.clip(lip,0,1)*S(.62,.4,A));C=mix(C,'#f4efdf',teeth);C=mix(C,'#5b1a14',np.clip(ga*.8,0,.75)*teeth)
    C=mix(C,'#4a2f1d',H);C=mix(C,'#7a5433',H*np.clip(comb*.6,0,.7));C=mix(C,'#3c2616',brow)
    return X,Y,z,C,eye,q,w,h
def putface(cx,cy,sc=1,z0=0,rot=0,step=2):
    X,Y,z,C,eye,q,w,h=face();s=slice(None,None,step);X,Y,z,C,eye,q=X[s,s],Y[s,s],z[s,s],C[s,s],eye[s,s],q[s,s];ny,nx=X.shape
    ok=(q<.995)&~eye;idx=-np.ones((ny,nx),int);idx[ok]=np.arange(ok.sum());k=2.8*sc
    v=np.stack([X[ok]*k,-Y[ok]*k,z[ok]*sc],1);a=idx[:-1,:-1];b=idx[1:,:-1];c=idx[1:,1:];d=idx[:-1,1:];g=(a>=0)&(b>=0)&(c>=0)&(d>=0);fs=np.stack([a[g],b[g],c[g],d[g]],1)
    me=bpy.data.meshes.new('f');me.from_pydata(v.tolist(),[],fs.tolist());at=me.color_attributes.new('Col','FLOAT_COLOR','POINT');cc=np.concatenate([C[ok],np.ones((ok.sum(),1))],1);at.data.foreach_set('color',cc.ravel())
    m=mat('#e3a37c',.42,0,.25,bump=.18,bscale=20,bdist=.012,spec=.4);n=m.node_tree.nodes;b_=n['Principled BSDF'];va=n.new('ShaderNodeVertexColor');va.layer_name='Col';m.node_tree.links.new(va.outputs[0],b_.inputs['Base Color']);b_.inputs['Subsurface Weight'].default_value=.08
    o=link(bpy.data.objects.new('f',me));o.location=(cx/100,-cy/100,z0);o.rotation_euler[2]=math.radians(-rot);finish(o,m)
    e=cyl(0,0,1,0,.01,mat('#0b0a0a',.9),0);bpy.data.objects.remove(e);return o
def mask():
    reset(714,840,SM,SC*1.1)
    putface(357,404,1.02,.0,0,1 if SC>1 else 2)
    for s in(-1,1):   # ears with the elastic holes in them
        x=357+s*262
        def ear(u,v,s=s):
            a=u*2*math.pi;r=v;return s*(r*30*math.cos(a)+6*math.sin(a)*r),r*66*math.sin(a),.34+.16*r**3-.16*r**8*1.2
        grid(x,372,ear,40,16,mat('#dc9a74',.42,0,.25,spec=.4))
        cyl(x+s*8,372,7,.40,.46,mat('#0b0a0a',.9),0);lathe([(7,.47),(9,.50),(12,.48),(12.5,.40)],x+s*8,372,CHROME(),40)
    bow(357,800,150,.1);render('mask')
def buttons():
    reset(794,1000,SM,SC)
    for i in range(15):button(157+(i%3)*240,102+(i//3)*199,92,'b%d'%i,.1)
    render('buttons')
def flags():
    reset(*A4L,SM,SC)
    cols=('#f9b233','#7fc4c6','#f58a4b')
    for r in range(2):
        for s in range(3):
            for k in range(2):sheet(32+s*356+k*184,54+r*104,164,96,0,mat(cols[(s+r)%3],.9,bump=.3,bscale=26,noise='VORONOI',bdist=.006,var=.05,varscale=1.2),th=.004,lift=lambda u,v,r=r,s=s:.03+.03*math.sin(u*6+r+s))
    sheet(32,290,1058,98,0,mat('#fff',.55,0,.15,img='wrap1',bump=.08,bscale=6,bdist=.012),th=.004);sheet(32,400,1058,98,0,mat('#fff',.6,0,.1,img='wrap2',bump=.12,bscale=8,bdist=.012),th=.004)
    for i in range(4):puck(170+i*262,650,112,f'wx{i}')
    render('flags')
def awards():
    reset(*A4P,SM,SC)
    G=lambda i:mat('#fff',.30,.5,.35,img=i,bump=.2,bscale=3,stretch=(1,60,1),bdist=.004);W=lambda s:wood('#7d5636',s,'x','#40281a',rough=.5)
    rrect(40,38,714,190,14,-.05,.10,W(1),9);rrect(68,56,658,154,6,.08,.13,G('plaque'),2);sheet(72,60,650,146,.133,G('plaque'),th=0)
    for x,y in((80,68),(714,68),(80,198),(714,198)):screw(x,y,5,.13,mat('#b98f36',.3,.6),a=x%90)
    for i in range(4):
        x,y=40+(i%2)*363,272+(i//2)*176;rrect(x,y,351,164,12,-.05,.09,W(i+3),8);sheet(x+30.5,y+26,290,112,.10,G(f'aw{i}'),th=.02)
        for a,b in((39,34),(312,34),(39,130),(312,130)):screw(x+a,y+b,4,.105,mat('#b98f36',.3,.6),a=a%90)
    for i in range(6):
        x,y=40+(i%3)*243.5,660+(i//3)*190;sheet(x,y,227,172,0,mat('#fff',.82,img=f'ps{i}',bump=.2,bscale=12,bdist=.012,var=.04,varscale=2),th=.008)
    render('awards')
def hangers():
    """two door hangers cut like surfboards"""
    reset(*A4P,SM,SC)
    for i,(cx,c,L,n) in enumerate(((217,TEAL,(('PADDLING',44),('OUT',84)),'hn1'),(577,OR,(('90',104),('SECONDS',44)),'hn2'))):
        w,h=324,1000;P=[]
        f=lambda t:(1-.46*(1-t/.34)**2.4) if t<.34 else 1-.38*max(0,(t-.6)/.4)**2.2
        for j in range(101):t=(j/100)**2;P.append((f(t)*w/200*(max(0,1-(1-min(1,(t+.0005)/.05))**2)**.5),h/200-t*h/100))
        Q=P+[(-x,y) for x,y in reversed(P)]
        outline(Q,-.12,.03,mat(c,.2,0,1,var=.05,varscale=1.2,spec=.4),6,(cx/100,-(34+h/2)/100),holes=(circ(.84,72,0,(h/2-170)/100),))
        Wm=mat('#fbf6e8',.25,0,.8);Ym=mat('#ffcf2e',.25,0,.8)
        y=346
        for j,(t,s) in enumerate(L):text(t,cx,y+s/2,s,.03,.10,(Ym if j==i^1 else Wm),'anton',1.4,width=250);y+=s+20
        sheet(cx-108,y+16,216,206,.05,mat('#fff',.8,img=n,bump=.15,bscale=9,bdist=.01),rot=-1.2+i*2.4,curl=.05,seed=i+2,th=.006);tape(cx-34,y+6,68,22,-3,.12)
        text('Back in 15' if i==0 else 'In and out',cx,868,54,.03,.07,Wm,'yellowtail',1.2,width=216)
        puck(cx,968,36,f'wx{i*2+1}',.03,8)
    render('hangers')
def take():
    reset(714,964,SM,SC*1.1)
    for i in range(8):
        x,y=(i%2)*363,(i//2)*241
        sheet(x,y,351,225,0,mat('#fff',.85,img=f'tk{i}',bump=.25,bscale=11,bdist=.012,var=.05,varscale=1.6),th=.005)
    render('take')
def papers():
    reset(794,1123,SM,SC*.95)
    sheet(-4,-4,802,1131,0,mat('#f4f2ec',.85,bump=.35,bscale=5,bdist=.02,var=.025,varscale=1),th=0,lift=lambda u,v:.03*math.exp(-((v-.33)/.012)**2)+.03*math.exp(-((v-.67)/.012)**2))
    render('paper')
    reset(794,1123,SM,SC*.8);box(-10,-10,820,1150,-.2,0,sand(),0);render('sand')
    reset(520,734,SM,2);sheet(0,0,520,734,0,mat('#fff',.85,img='report',bump=.2,bscale=9,bdist=.012,var=.03,varscale=1.5),th=0);render('report')
def fire(cx,cy,s,z=0,p=60):
    """campfire from above: a ring of stones, crossed logs, embers and flames. It lights the scene"""
    k=s/100;r=random.Random(5)
    for i in range(11):
        a=i*2*math.pi/11+r.random()*.2;R=(82+r.random()*8)*k;o=ball(cx+R*math.cos(a),cy+R*math.sin(a),(17+r.random()*7)*k,z+.08*k,_shift(mat('#6f6a64',.85,bump=.9,bscale=4,var=.3,varscale=3,bdist=.06),i),.7);o.scale=(1+r.random()*.3,1,1)
    cyl(cx,cy,60*k,z-.05,z+.02,mat('#1a0d07',.9,emit='#ff4a0c',estr=1.4,bump=1,bscale=9),0)
    for i in range(6):
        a=i*30+r.random()*14;L=(118+r.random()*22)*k;box(cx-L/2,cy-10*k,L,19*k,z+.06*k*(i+1),z+.06*k*(i+1)+.19*k,wood('#4b3222',i,'x','#100a07'),6*k,rot=a)
    for i in range(26):
        a=r.random()*6.28;R=r.random()**.7*44*k;hh=(.5+r.random()*1.1)*k*(1-R/(90*k));w=(9+r.random()*9)*k;x0,y0=cx+R*math.cos(a),cy+R*math.sin(a);lean=r.random()*30-6;ph=r.random()*6
        def f(u,v,w=w,hh=hh,lean=lean,ph=ph):
            b=u*2*math.pi;ww=w*math.sin(math.pi*(.12+.88*v)**.7)**.9;return math.cos(b)*ww+lean*k*v*v+4*k*math.sin(v*5+ph),math.sin(b)*ww-lean*k*v*v*.8,v*hh+.2*k
        c=('#ffe08a','#ffb22e','#ff7a14')[i%3];m=mat(c,.5,emit=c,estr=(5.5,3.6,2.4)[i%3]);m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.8;grid(x0,y0,f,14,14,m,z=z)
    for i in range(34):
        a=r.random()*6.28;R=(50+r.random()*110)*k;ball(cx+R*math.cos(a),cy+R*math.sin(a),1.1*k,z+.5+r.random(),mat('#ffb22e',.5,emit='#ff9a2a',estr=8))
    d=bpy.data.lights.new('fire','POINT');d.energy=p;d.color=(1,.47,.16);d.shadow_soft_size=.5*k;o=bpy.data.objects.new('fire',d);o.location=(cx/100,-cy/100,z+1.9*k+.6);link(o)
def invite():
    reset(1080,1920,SM,1,transparent=False,strength=.42,world=.42)
    box(-40,-40,1160,2000,-.4,0,sand('#c9b48c','#7d6a4c',.7),0)
    area((-3,3,9),(5,-9,0),6,260,(.45,.62,1),'moon')
    m=mat('#fff',.2,0,1,img='inv',spec=.45,bump=.015,bscale=2,bdist=.02)
    W,H=900,1500;f=lambda t:(max(0,1-(1-min(1,t/.42))**2.3))**.72 if t<.42 else 1-.42*max(0,(t-.62)/.38)**2.4
    def g(u,v):
        a=math.sin((u*2-1)*math.pi/2);return a*max(f(v),.004)*W/2,(v-.5)*H,.10+.42*(max(0,1-abs(a)**4))**.5*min(1,v/.05+.1)
    grid(540,800,g,60,200,m,lambda u,v:(.5+math.sin((u*2-1)*math.pi/2)*f(v)/2,1-v))
    P=[(f(i/90)*W/200,H/200-i/90*H/100) for i in range(91)];outline(P+[(-x,y) for x,y in reversed(P)],-.02,.16,mat('#f1e6c8',.3,0,1),5,(5.4,-8.0))
    fire(226,1700,150,.02,420)
    sheet(440,1604,590,220,.05,mat('#fff',.85,img='rulesblank',bump=.2,bscale=8,bdist=.012),rot=-1.5,curl=.12,seed=2)
    render('invite')
def closeups():
    def base(loc,at,lens,f=1.4,**k):
        s=reset(876,990,SM,1,transparent=False,cam=False,**k);persp(loc,at,lens,f);return s
    base((-2.0,-10.5,6.6),(3.2,-3.0,.2),56);box(-3000,-3000,6000,6000,-.4,0,sand(),0)
    for i,(x,r) in enumerate(((60,-7),(290,3),(520,10))):board(x+60,330,215,690,f'bd{(1,0,2)[i]}',r,.03)
    render('close-board')
    base((-1.0,-9.4,6.4),(2.6,-2.6,.3),50,strength=.22,world=.16);box(-3000,-3000,6000,6000,-.4,0,sand('#c9b48c','#7d6a4c'),0);fire(260,260,190,.0,170);render('close-fire')
    base((-1.4,-8.6,6.0),(2.5,-2.3,.0),58,1.0);planks(-900,-1500,2600,3000,26,0,(TEAL,'#12808c'),.4,seed=8)
    for x,y,r,b,ro in((250,80,88,'b0',6),(262,268,92,'b3',-10),(244,452,90,'b9',8),(60,190,70,'b11',-14),(440,170,74,'b2',12),(436,360,72,'b6',-6),(60,390,74,'b10',7),(250,-110,86,'b14',-4),(60,0,70,'b5',9),(440,-20,72,'b12',5)):button(x,y,r,b,.07,ro)
    render('close-buttons')
    base((-2.0,-9.0,6.4),(2.4,-2.2,.3),56,1.1);box(-3000,-3000,6000,6000,-.4,0,sand(),0)
    for x,y,a,r,z in((130,190,'wx2',-14,0),(350,120,'wx0',12,.0),(300,340,'wx3',-6,.0),(210,235,'wx1',9,.17)):puck(x,y,112,a,z+.02,r)
    render('close-wax')
def whole():
    """the kit laid out on the sand. Needs the page shots from thumbs.py in pg/"""
    reset(1200,1500,SM,SC,transparent=False);box(-50,-50,1300,1600,-.4,-.01,sand(),0)
    P=bl.O+'pg/';G=lambda f,**k:mat('#fff',.8,img=P+f,bump=.1,bscale=8,bdist=.01,**k)
    sheet(24,280,500,707,.13,G('w-door0.png'),rot=-3.5,curl=.05)
    sheet(590,130,560,560,.02,mat('#fff',.65,img=bl.O+'out/chute.png',alpha=True,bump=.2,bscale=20,bdist=.01),rot=9,th=0,lift=lambda u,v:.42*max(0,1-((u-.5)**2+(v-.5)**2)*4)**.6)
    sheet(780,1010,392,554,.03,G('w-game0.png'),rot=5,curl=.07);sheet(130,-150,370,523,.01,G('w-jobs0.png'),rot=5,curl=.02)
    putface(985,880,.60,.10,8,2);bow(955,1078,130,.25,rot=6)
    for i,(x,y,r) in enumerate(((150,1130,-20),(330,1110,-7),(505,1120,7))):board(x,y,150,520,f'bd{(0,1,3)[i]}',r,.20+.02*i)
    for i,(x,y,r) in enumerate(((560,690,5),(640,1120,-4),(610,1255,5),(20,1370,-5),(270,1385,4),(530,1390,-4))):sheet(x,y,240,120,.14+.01*i,mat('#fff',.5,0,.2,img=P+f'w-card{i}.png'),rot=r,th=.02)
    for x,y,rr,f in((600,850,-7,'w-bag0.png'),):sheet(x,y,205,191,.12,mat('#fff',.85,img=P+f,bump=.3,bscale=8,bdist=.012),rot=rr,curl=.05)
    for x,y,a,r in((1125,690,'wx2',10),(600,60,'wx1',-12),(1130,1150,'wx3',8)):puck(x,y,56,a,.06,r)
    for x,y,r,b,ro in((565,330,40,'b0',-8),(1130,190,42,'b3',10),(860,725,40,'b9',-6),(60,60,40,'b2',8),(780,60,38,'b7',-10),(960,1440,40,'b5',-6),(590,1075,36,'b14',9),(1000,60,38,'b6',6)):button(x,y,r,b,.1,ro)
    render('whole')
ALL=dict(door=door,boards=boards,under=lambda:boards(True),chute=chute,zone=zone,cards=cards,evidence=evidence,mask=mask,buttons=buttons,flags=flags,awards=awards,hangers=hangers,take=take,papers=papers,invite=invite,closeups=closeups)   # whole() runs after thumbs.py shots
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL):
        try:dict(ALL,whole=whole)[k]()
        except Exception:
            import traceback;traceback.print_exc()
