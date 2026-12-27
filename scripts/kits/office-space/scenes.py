import sys;sys.path.insert(0,'/home/claude/osk')
from bl import *
A4P=(794,1123);A4L=(1123,794)
SC=float(os.environ.get('SC','2'));SM=int(os.environ.get('SM','56'))
def flair(cx,cy,r,art,z=.02,rot=0,tilt=0):
    """tin pin-back button: domed face with its art, rolled edge"""
    m=mat('#fff',.22,0,1,img=art,spec=.4);k=r/100
    prof=[(0,z+.17*k)]+[(r*.94*math.sin(a/12*math.pi/2),z+.09*k+.08*k*math.cos(a/12*math.pi/2)) for a in range(1,13)]+[(r*.985,z+.05*k),(r,z+.01*k),(r*.97,z-.02*k)]
    o=lathe(prof,cx,cy,m,120);o.rotation_euler=(math.radians(tilt),0,math.radians(-rot));return o
def floppy(px,py,s,label,rot=0,c='#17181b',z=0):
    """3.5 inch disk, face up. label art is 190x118 of a 245 wide disk"""
    k=s/245;K=mat(c,.42,0,.15,bump=.18,bscale=70,bdist=.004)
    def mk():
        W,H=s/100,s*1.04/100;x,y=W/2,H/2;top=-s*.52
        outline([(-x+.04,-y),(x-.04,-y),(x,-y+.04),(x,y-.13*k),(x-.13*k,y),(-x+.04,y),(-x,y-.04),(-x,-y+.04)],0,.09*k,K,2.2)
        ms=mat('#c9cdd0',.33,.55,bump=.2,bscale=3,stretch=(60,1,1),bdist=.006)
        box(-78*k,top-1*k,150*k,80*k,.086*k,.118*k,ms,3*k);box(12*k,top+9*k,36*k,62*k,.112*k,.121*k,mat('#0c0c0d',.6),2*k)
        sheet(-95*k,s*.52-16*k-118*k,190*k,118*k,.097*k,mat('#fff',.62,img=label,bump=.1,bscale=16,bdist=.006),th=0)
        rrect(-x*100+8*k,y*100-22*k,12*k,12*k,2*k,.085*k,.094*k,mat('#050505',.8),1);rrect(x*100-20*k,y*100-22*k,12*k,12*k,2*k,.085*k,.094*k,mat('#050505',.8),1)
    os_=newobjs(mk);e=group(os_);e.location=((px+s/2)/100,-(py+s*.52)/100,z);e.rotation_euler[2]=math.radians(-rot);return e
def mug(cx,cy,r,z=0,c='#eeeeea'):
    """top-down or side: a plain white office mug, standing up the z axis"""
    m=mat(c,.2,0,1);k=r/100
    o=lathe([(0,z+.05*k),(r*.9,z+.05*k),(r*.97,z+.02*k),(r,z+.12*k),(r,z+2.0*k),(r*.98,z+2.06*k),(r*.93,z+2.03*k),(r*.92,z+.2*k),(0,z+.16*k)],cx,cy,m,96)
    lathe([(0,z+1.72*k),(r*.925,z+1.72*k)],cx,cy,mat('#2a1509',.08,0,.6),64)
    c_=bpy.data.curves.new('h','CURVE');c_.dimensions='3D';c_.bevel_depth=.13*k;c_.bevel_resolution=6;s=c_.splines.new('BEZIER');P=[(.95,1.65),(1.6,1.5),(1.62,.75),(.95,.45)];s.bezier_points.add(3)
    for i,p in enumerate(P):
        q=s.bezier_points[i];q.co=(p[0]*k,0,p[1]*k);q.handle_left_type=q.handle_right_type='AUTO'
    h=link(bpy.data.objects.new('h',c_));h.location=(cx/100,-cy/100,z);h.rotation_euler[2]=math.radians(-28);h.data.materials.append(m);return o
def rimframe(x,y,w,h,rad,t,z0,z1,m,bev=5):
    def rr(x,y,w,h,R):
        P=[]
        for cx,cy,a0 in((x+w-R,y+R,0),(x+R,y+R,90),(x+R,y+h-R,180),(x+w-R,y+h-R,270)):
            for i in range(9):a=math.radians(a0+i*11.25);P.append(((cx+R*math.cos(a))/100,-(cy-R*math.sin(a))/100))
        return P
    return outline(rr(x,y,w,h,rad),z0,z1,m,bev,holes=(rr(x+t,y+t,w-2*t,h-2*t,max(2,rad-t)),))
def nameplate(x,y,w,h,z=.02,face='#1b1d20'):
    A=BRUSHED();box(x-7,y-8,w+14,11,z,z+.17,A,3);box(x-7,y+h-3,w+14,11,z,z+.17,A,3);box(x,y,w,h,z,z+.07,mat(face,.38,0,.2,bump=.08,bscale=50,bdist=.004),2);box(x-7,y-4,9,h+8,z,z+.12,A,3);box(x+w-2,y-4,9,h+8,z,z+.12,A,3)
def door():
    reset(*A4P,SM,SC)
    rrect(16,14,762,1095,20,-.25,-.02,mat('#33373b',.5),3)
    box(30,28,734,1067,-.1,0,fabric(),0)
    rimframe(16,14,762,1095,22,20,-.1,.20,mat('#1d1f22',.42,0,.25,bump=.1,bscale=60,bdist=.004),7)
    # the light under the overhead shelf: the only thing in the picture that glows
    box(58,46,678,30,0,.45,mat('#24272a',.45,0,.2),6);box(76,74,642,9,.1,.3,mat('#ffffff',.5,emit='#eef6ff',estr=6),4)
    area((3.97,-.95,.45),(3.97,-2.2,0),5.8,9,(.9,.96,1),'tube',.12)
    V=mat('#fff',.36,0,.35,img='banner',bump=.05,bscale=3,bdist=.03)
    sheet(70,104,654,122,.05,V,rot=-.5,curl=.05,th=.012,lift=lambda u,v:.035*math.sin(u*9)*(.3+.7*v))
    for x,y in((84,121),(710,114),(86,212),(711,206)):lathe([(4,.15),(6,.17),(9.5,.15),(10,.10)],x,y,CHROME(),40)
    text('OFFICE',397,322,142,.02,.42,ENAMEL(),bev=3,width=650,space=1.07);text('SPACE',397,497,142,.02,.42,ENAMEL(),bev=3,width=650,space=1.07)
    P=mat('#fff',.8,img='memo',bump=.12,bscale=12,bdist=.01)
    sheet(58,606,322,358,.03,P,rot=-2.4,curl=.13,seed=3);pin(218,626,'#0f8f7f',.06,1.25)
    for i,(x,y,r) in enumerate(((398,600,3),(573,614,-3),(402,764,-2.5),(577,774,3))):
        sheet(x,y,168,148,.02+.012*i,mat('#fff',.8,img=f'st{i+1}',bump=.06,bscale=9,bdist=.01),rot=r,seed=i+5,lift=lambda u,v:.20*(1-v)**2.4+.03*math.sin(u*3))
    flair(690,960-8,33,'b0',.02,8);flair(622,952,30,'b2',.02,-8);flair(556,956,32,'b8',.02,4);flair(488,950,31,'b7',.02,-5)
    # ledge, nameplate for the doors time, and the stapler sitting on it
    A=BRUSHED();box(44,1066,706,18,0,.55,A,4)
    nameplate(62,1000,346,54)
    g=stapler(440,966,292)
    for o in g:o.location.z+=.32
    render('door')
def printer_body(x0=0,y0=0,side=False):
    B=PLASTIC('#ddd6c3');B2=PLASTIC('#c4bdaa');D=mat('#26282a',.5,0,.1)
    return B,B2,D
def printer():
    reset(*A4L,SM,SC)
    B,B2,D=printer_body()
    rrect(16,16,1091,762,26,-1,0,B2,8)
    # lid, body, tray: three mouldings with shadow gaps
    rrect(20,20,1083,150,24,-.1,.22,B,9);rrect(20,178,1083,352,14,-.1,.16,B,8);rrect(20,538,1083,206,16,-.1,.26,B,9)
    rrect(40,744,120,32,8,-.1,.1,D,4);rrect(963,744,120,32,8,-.1,.1,D,4)
    for i in range(16):box(52+i*15,58,7,74,.20,.225,mat('#3a382f',.8),2)
    # control panel
    rrect(556,36,520,118,12,.2,.30,mat('#4a4d4f',.45,0,.2,bump=.1,bscale=60,bdist=.004),5)
    rrect(576,54,300,52,6,.28,.33,mat('#121315',.3),3)
    sheet(584,60,284,40,.335,mat('#0a120a',.35,img='lcd',imgemit=.95),th=0)
    area((7.26,-.8,.9),(7.26,-1.6,.2),2.4,5,(.45,1,.42),'lcdglow',.5)
    for i,c in enumerate(('#3f8f46','#c98a18','#b80f17')):ball(596+i*62,128,6,.31,mat(c,.2,0,1,emit=c,estr=2.2 if i==1 else .0),.7);
    for i in range(3):
        for j in range(2):rrect(898+i*56,54+j*44,46,33,7,.28,.38,PLASTIC('#d9d3c2' if (i,j)!=(2,1) else '#b23a36'),4)
    # the mouth, with a jam in it
    rrect(92,214,940,92,14,.10,.175,B2,6);box(112,226,900,64,.13,.18,mat('#070707',.9),4)
    for i in range(30):box(140+i*29,229,3,20,.17,.20,mat('#3c3f42',.4),1)
    rnd=random.Random(4)
    for i,(x,w,r,z) in enumerate(((322,470,-5,.18),(312,480,4.5,.42),(352,452,-1.5,.68))):
        ph=rnd.random()*6
        sheet(x,262,w,300,z,mat('#fff',.8,img='jam',bump=.15,bscale=9,bdist=.012),rot=r,seed=i+1,lift=lambda u,v,ph=ph:.045*math.sin(u*15+ph)*v**1.5+.05*math.sin(u*7-v*9+ph)+.12*(1-abs(2*(1-v)-1)**2))
    rrect(92,190,940,40,12,.12,1.0,B,8)
    # door seams, tray, label
    for y in(330,346,362):
        box(60,y,150,4,.15,.168,B2,1);box(913,y,150,4,.15,.168,B2,1)
    rrect(402,664,320,56,20,.20,.27,mat('#8f8874',.6),4);rrect(418,674,288,36,14,.2,.275,mat('#211f1a',.8),3)
    sheet(66,672,236,52,.268,mat('#fff',.5,img='a4label'),th=.004)
    sheet(846,392,150,132,.18,mat('#fff',.8,img='kick',bump=.06,bscale=9,bdist=.01),rot=4,seed=9,lift=lambda u,v:.18*(1-v)**2.2)
    rrect(1000,700,66,20,5,.24,.30,mat('#3f8f46',.35,0,.4),3)
    render('printer')
def side():
    reset(1123,640,SM,SC)
    B,B2,D=printer_body()
    rrect(16,14,1091,612,26,-1,0,B2,8);rrect(20,18,1083,470,24,-.1,.20,B,9)
    rrect(20,496,1083,126,16,-.1,.24,B,9)
    for r in range(2):
        for i in range(17):box(664+i*22,74+r*92,10,76,.17,.205,mat('#2c2a24',.8),3)
    # bat marks: pushed-in crescents with scuffs
    def dent(cx,cy,r):
        lathe([(0,.165),(r*.5,.175),(r*.85,.197),(r,.212),(r*1.08,.203)],cx,cy,PLASTIC('#b9b29e'),64)
        rnd=random.Random(cx)
        for i in range(6):
            a=rnd.random()*6.28;L=r*(.5+rnd.random()*.7);x=cx+math.cos(a)*r*.7;y=cy+math.sin(a)*r*.7
            box(x,y,L,1.3,.2,.214,mat('#6d6757',.9),0,rot=math.degrees(a)+rnd.random()*50-25)
    sheet(690,262,250,250,.215,mat('#fff',.7,img='dent0',alpha=True),th=0);sheet(900,240,190,190,.216,mat('#fff',.7,img='dent1',alpha=True),th=0);sheet(540,60,130,130,.216,mat('#fff',.7,img='dent2',alpha=True),th=0)
    sheet(560,300,92,200,.215,mat('#fff',.85,img='foot',alpha=True),rot=24,th=0);sheet(935,366,60,130,.215,mat('#fff',.85,img='foot',alpha=True),rot=-14,th=0)
    sheet(118,70,392,360,.215,mat('#fff',.8,img='ooo',bump=.14,bscale=10,bdist=.012),rot=-2.2,curl=.10,seed=5)
    T_=mat('#e9dfae',.35,0,.5,var=.1)
    for x,y,r in((112,66,-42),(498,52,40),(126,424,38),(512,410,-44)):
        o=box(x-34,y-12,80,26,.30,.306,T_,0,rot=r)
    screw(50,48,9,.2);screw(1072,48,9,.2);screw(50,458,9,.2,a=70);screw(1072,458,9,.2,a=10)
    rrect(60,540,170,38,8,.22,.27,mat('#3a3d3f',.4),3)
    render('side')
def stapl():
    reset(714,560,SM,SC*1.1);stapler(7,14,700);stapler(7,292,700,flip=True);render('staplers')
def cards():
    # six blanks, 313x156, two across
    reset(646,508,SM,4)
    X=(0,333);Y=(0,176,352);sl=lambda i:(X[i%2],Y[i//2])
    x,y=sl(0);box(x,y,313,156,-.2,0,fabric(sc=30),0);nameplate(x+22,y+34,269,84,.0);pin(x+158,y+16,'#b80f17',.0,.8);sheet(x+62,y+126,190,20,.02,mat('#fff',.8,img='sat'),rot=.6);   # Peter: cubicle nameplate
    x,y=sl(1);box(x,y,313,156,-.2,0,ENAMEL(),0);sheet(x+58,y+13,196,27,.012,mat('#141414',.25,0,.6,img='dymo'),rot=-1.2,th=.01);sheet(x+63,y+124,186,22,.012,mat('#141414',.25,0,.6,img='dymo2'),rot=.8,th=.01)
    rrect(x+18,y+46,277,70,3,.0,.035,mat('#141414',.24,0,.7,bump=.05,bscale=4,bdist=.02),2);cyl(x+18,y+20,7,0,.06,CHROME(),2);cyl(x+296,y+138,7,0,.06,CHROME(),2)
    x,y=sl(2);box(x,y,313,156,-.2,0,mat('#8b8d8c',.9,bump=.6,bscale=25,var=.2,varscale=9),0);rrect(x+6,y+6,301,144,10,0,.05,mat('#e9eae6',.3,0,.6),4);sheet(x+8,y+8,297,140,.056,mat('#fff',.28,0,.7,img='resv'),th=0);screw(x+20,y+20,5,.05);screw(x+294,y+20,5,.05,a=70)
    x,y=sl(3)
    for i in range(12):box(x+i*26.1,y,26.1,156,-.2,0,mat('#0c6b46' if i%2 else '#e9ebe6',.9,bump=.5,bscale=60,stretch=(3,1,1)),0)
    box(x+14,y,30,156,0,.03,mat('#b80f17',.8,bump=.5,bscale=50),3);box(x+269,y,30,156,0,.03,mat('#b80f17',.8,bump=.5,bscale=50),3)
    rrect(x+42,y+22,229,114,9,.02,.08,mat('#fbfaf6',.3,0,.8),3);sheet(x+49,y+28,214,102,.082,mat('#fff',.3,0,.8,img='hi'),th=0)
    flair(x+29,y+28,20,'b0',.03);flair(x+27,y+80,18,'b13',.03,10);flair(x+31,y+128,20,'b8',.03,-8);flair(x+285,y+32,19,'b10',.03,6);flair(x+283,y+84,20,'b2',.03,-7);flair(x+286,y+130,18,'b7',.03)
    x,y=sl(4);box(x,y,313,156,-.2,0,PLASTIC('#cfc8b4'),0);rrect(x+16,y+16,281,96,9,0,.06,mat('#1a1c1e',.35,0,.3),4);sheet(x+25,y+25,263,78,.065,mat('#7fe07a',.3,emit='#7fe07a',estr=.18),th=0)
    ball(x+34,y+134,6,.02,mat('#3f8f46',.25,0,.8),.7);ball(x+58,y+134,6,.02,mat('#ffb01e',.25,0,.8,emit='#ffb01e',estr=1.6),.7)
    for i in range(3):rrect(x+158+i*46,y+122,38,22,6,0,.09,PLASTIC('#e2dcca' if i<2 else '#b23a36'),4)
    x,y=sl(5);K=mat('#1a1b1e',.42,0,.15,bump=.18,bscale=70,bdist=.004);box(x,y,313,156,-.2,0,K,0)
    ms=mat('#c3c7ca',.33,.55,bump=.2,bscale=3,stretch=(1,60,1),bdist=.006);sheet(x+30,y+44,252,108,.012,mat('#fff',.62,img='fl_blank',bump=.1,bscale=16,bdist=.006),th=.006);box(x+78,y-6,150,42,0,.05,ms,2);box(x+166,y-6,36,34,.04,.055,mat('#0c0c0d',.6),1);box(x+290,y+130,14,14,-.02,.012,mat('#050505',.9),1);box(x+9,y+130,14,14,-.02,.012,mat('#050505',.9),1)
    render('cards')
def envs():
    reset(714,668,SM,SC*1.15)
    for i,k in enumerate(('jams','monday','bobs','cake')):
        x,y=(i%2)*364,(i//2)*342
        sheet(x,y,350,326,0,mat('#fff',.85,img='env_'+k,bump=.35,bscale=11,bdist=.012,var=.07,varscale=2),th=.01)
        # string and button clasp, and the wear of a hundred trips upstairs
        R_=mat('#8c1b17',.6);lathe([(0,.055),(9,.05),(13,.04),(13.5,0)],x+306,y+206,R_,48);lathe([(0,.075),(3,.072),(4,.05)],x+306,y+206,CHROME(),24);lathe([(0,.055),(9,.05),(13,.04),(13.5,0)],x+306,y+288,R_,48);lathe([(0,.075),(3,.072),(4,.05)],x+306,y+288,CHROME(),24)
        c=bpy.data.curves.new('s','CURVE');c.dimensions='3D';c.bevel_depth=.013;s=c.splines.new('NURBS');P=[(306,196),(318,206),(306,217),(295,206),(305,196),(318,212),(317,250),(316,284),(306,299),(295,288),(306,277),(317,290),(300,312),(286,318)];s.points.add(len(P)-1);s.use_endpoint_u=True
        for q,p in zip(s.points,P):q.co=((x+p[0])/100,-(y+p[1])/100,.045,1)
        link(bpy.data.objects.new('s',c)).data.materials.append(mat('#f1ead8',.9))
        for j in range(4):lathe([(5,.012),(7,.0)],x+0,y+0,R_,3) if False else None
    render('envs')
def mat_():
    reset(*A4P,SM,SC)
    rrect(18,18,758,1087,24,-.2,-.06,mat('#1f2022',.6),4)
    sheet(16,16,762,1091,.004,mat('#fff',.40,0,.35,img='mat',alpha=True,bump=.35,bscale=34,bdist=.006,var=.05,varscale=1.5),th=0,lift=lambda u,v:.01+.01*math.sin(v*26))
    rimframe(16,16,762,1091,26,13,-.05,.07,mat('#1f2022',.55,bump=.4,bscale=40),5)
    render('mat')
def flairs():
    reset(794,1000,SM,SC)
    for i in range(15):flair(157+(i%3)*240,102+(i//3)*199,92,'b%d'%i,.1)
    render('flair')
def flags():
    reset(*A4L,SM,SC)
    cols=('#ffe04a','#f7a8bd','#a9dfa0')
    for r in range(2):
        for s in range(3):
            for k in range(2):
                x=32+s*356+k*184;sheet(x,54+r*104,164,96,0,mat(cols[(s+r)%3],.8,bump=.12,bscale=9,bdist=.01,var=.05,varscale=1.2),th=.004,lift=lambda u,v:.05*(1-v)**2.2+.012*math.sin(u*4+r))
    sheet(32,290,1058,98,0,mat('#fff',.55,0,.15,img='wrap1',bump=.08,bscale=6,bdist=.012),th=.004)
    sheet(32,400,1058,98,0,mat('#fff',.78,0,0,img='wrap2',bump=.12,bscale=8,bdist=.012),th=.004)
    for i in range(4):floppy(56+i*262+2,530,222,f'fl{i}')
    render('flags')
def awards():
    reset(*A4P,SM,SC)
    W=mat('#5a3520',.42,0,.4,bump=.3,bscale=2.2,noise='WAVE',stretch=(.5,7,1),bdist=.01,var=.3,varscale=2)
    G=lambda i:mat('#fff',.30,.5,.35,img=i,bump=.2,bscale=3,stretch=(1,60,1),bdist=.004)
    rrect(40,38,714,190,10,-.05,.10,W,9);rrect(68,56,658,154,6,.08,.13,G('plaque'),2);sheet(72,60,650,146,.133,G('plaque'),th=0)
    for x,y in((80,68),(714,68),(80,198),(714,198)):screw(x,y,5,.13,mat('#b98f36',.3,.6),a=x%90)
    for i in range(4):
        x,y=40+(i%2)*363,272+(i//2)*176;rrect(x,y,351,164,9,-.05,.09,W,8);sheet(x+30.5,y+26,290,112,.10,G(f'aw{i}'),th=.02)
        for a,b in((39,34),(312,34),(39,130),(312,130)):screw(x+a,y+b,4,.105,mat('#b98f36',.3,.6),a=a%90)
    for i in range(6):
        x,y=40+(i%3)*243.5,660+(i//3)*190;sheet(x,y,227,172,0,mat('#fff',.82,img=f'tc{i}',bump=.2,bscale=12,bdist=.012,var=.05,varscale=2),th=.008)
    render('awards')
def hangers():
    reset(*A4P,SM,SC)
    for i,(x,c,L,n) in enumerate(((60,'#b00a11',("MEETING","WITH","THE BOBS"),'hn1'),(420,'#0b7f70',("GONE","FISHING"),'hn2'))):
        w,h=314,985;ox,oy=x+w/2,34+h/2;hole=circ(.86,72,0,(h/2-150)/100)
        R=.2;P=[]
        for cx,cy,a0 in((w/200-R,h/200-R,0),(-w/200+R,h/200-R,90),(-w/200+R,-h/200+R,180),(w/200-R,-h/200+R,270)):
            for k in range(9):a=math.radians(a0+k*11.25);P.append((cx+R*math.cos(a),cy+R*math.sin(a)))
        outline(P,-.12,.03,ENAMEL(c),5,(ox/100,-oy/100),holes=(hole,))
        Wm=mat('#f4f3ee',.25,0,.8)
        if i==0:text(L[0],ox,346,56,.03,.12,Wm,width=264,bev=1.6);text(L[1],ox,422,44,.03,.12,Wm,width=264,bev=1.6);text(L[2],ox,504,64,.03,.12,mat('#ffcf2e',.25,0,.8),width=264,bev=1.6)
        else:text(L[0],ox,370,90,.03,.12,Wm,width=264,bev=1.6);text(L[1],ox,478,64,.03,.12,mat('#ffcf2e',.25,0,.8),width=264,bev=1.6)
        rrect(x+32,566,250,240,6,.02,.06,mat('#1a1b1d',.4),2);sheet(x+39,573,236,226,.062,PAPER(n),th=.004,curl=.02)
        text('In a minute' if i==0 else 'Back in 15',ox,884,58,.03,.07,Wm,'yellowtail',1.2,width=250)
    render('hangers')
def moves():
    reset(714,964,SM,SC*1.1)
    for i in range(4):
        x,y=(i%2)*364,(i//2)*488
        for k in range(2):sheet(x+3,y+3,344,470,-.012-.01*k,mat(['#ffe98a','#f7c4ce','#cfe3c6','#fbfaf4'][(i+k)%4],.85),th=.004)
        sheet(x+3,y+3,344,470,0,mat('#fff',.84,img=f'dm{i}',bump=.2,bscale=10,bdist=.012,var=.03,varscale=1.5),th=.004)
        c=CHROME();box(x+150,y+12,46,3.4,.01,.03,c,1)
    render('moves')
def papers():
    reset(794,1123,SM,SC*.95)
    sheet(-4,-4,802,1131,0,mat('#f4f2ec',.85,bump=.35,bscale=5,bdist=.02,var=.025,varscale=1),th=0,lift=lambda u,v:.03*math.exp(-((v-.33)/.012)**2)+.03*math.exp(-((v-.67)/.012)**2))
    r=mat('#b98a5a',.6);nt=r.node_tree
    b=nt.nodes.get('Principled BSDF');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.4;cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.34;cr.color_ramp.elements[1].position=.75;cr.color_ramp.elements[1].color=(.5,.5,.5,1);nt.links.new(n.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],b.inputs['Alpha'])
    lathe([(80,.05),(86,.05)],640,1000,r,96);lathe([(75,.05),(77,.05)],642,1001,r,96)
    box(44,40,44,4,.03,.06,CHROME(),1.4,rot=-32)
    render('paper')
    reset(794,1123,SM,SC*.8);box(-10,-10,820,1150,-.2,0,fabric(),0);render('cloth')
    reset(520,734,SM,2);sheet(0,0,520,734,0,mat('#fff',.85,img='greenbar',bump=.2,bscale=9,bdist=.012,var=.03,varscale=1.5),th=0);render('greenbar')

def invite():
    reset(1080,1920,SM,1,transparent=False)
    box(-20,-20,1120,1500,-.6,-.4,fabric(),0)
    B=PLASTIC('#ddd6c3');D=mat('#26282a',.5)
    # the note on the partition
    sheet(150,64,780,176,-.36,mat('#fff',.8,img='inv_top',bump=.1,bscale=8,bdist=.012),rot=-1.2,curl=.10,seed=2);pin(540,84,'#b80f17',-.34,1.8)
    # monitor
    rrect(330,1150,420,130,20,-.4,.1,PLASTIC('#c4bdaa'),8);rrect(220,1262,640,60,24,-.4,.5,B,12)
    rrect(48,292,984,880,46,-.4,.55,B,22);rrect(104,344,872,734,34,.50,.57,mat('#8f8a7c',.55),4);
    rimframe(104,344,872,734,34,30,.5,.66,PLASTIC('#cbc4b1'),10)
    sheet(130,370,820,682,.575,mat('#06142e',.06,0,1,img='crt',imgemit=1.0),th=0)
    area((5.4,-7.1,2.2),(5.4,-13.5,0),7,30,(.35,.55,1),'screen',3).visible_glossy=False
    for i in range(4):rrect(640+i*54,1106,40,26,7,.52,.60,B,4)
    rrect(884,1096,70,44,8,.52,.62,B,5);ball(860,1119,8,.55,mat('#59ff6a',.3,emit='#59ff6a',estr=3),.6)
    # desk edge, drawer, nameplate, the stapler
    box(-20,1420,1120,46,-.6,.9,mat('#8d9499',.5,0,.2,bump=.15,bscale=30,var=.08),8);box(-20,1462,1120,500,-.6,.55,mat('#777f85',.55,0,.1,bump=.1,bscale=40,var=.05),4)
    A=BRUSHED();
    nameplate(96,1322,888,100,.9)
    for y in(1500,):
        rrect(60,1500,960,372,16,.5,.72,mat('#868e94',.5,0,.15,bump=.1,bscale=40,var=.05),8);rrect(400,1524,280,34,12,.70,.98,A,8)
    sheet(150,1590,780,250,.735,mat('#fff',.8,img='inv_note',bump=.1,bscale=8,bdist=.012),rot=1.2,seed=4,lift=lambda u,v:.35*(1-v)**2.4)
    render('invite')
def closeups():
    lam=lambda:mat('#a7afb3',.45,0,.15,bump=.12,bscale=40,var=.06,varscale=2)
    def base(loc,at,lens,f=2.2):
        s=reset(876,990,SM,1,transparent=False,cam=False);persp(loc,at,lens,f);return s
    # the stapler on a stack of cover sheets
    base((-2.2,-9.2,5.2),(3.3,-1.35,1.2),62,1.1)
    box(-3000,-3000,6000,6000,-.4,-.2,fabric(),0)
    for i in range(14):sheet(-120+7*math.sin(i*2.1),-120+6*math.cos(i*1.7),900,620,-.18+i*.05,mat('#fff',.85,img='jam',bump=.1,bscale=9,bdist=.01),rot=4*math.sin(i*1.3),th=.045)
    # the model lies on its side: stand it up
    g=stapler(0,0,700,hw=.62);e=group(g);e.rotation_euler=(math.radians(90),0,math.radians(0));e.location=(-.2,-1.4,3.02)
    render('close-stapler')
    base((-2.5,-10.5,7.5),(5.6,-2.6,.4),58,1.2)
    B,B2,D=printer_body();rrect(16,16,1091,762,26,-1,0,B2,8);rrect(20,20,1083,150,24,-.1,.22,B,9);rrect(20,178,1083,352,14,-.1,.16,B,8);rrect(20,538,1083,206,16,-.1,.26,B,9);rrect(556,36,520,118,12,.2,.30,mat('#4a4d4f',.45,0,.2),5);rrect(576,54,300,52,6,.28,.33,mat('#121315',.3),3)
    sheet(584,60,284,40,.335,mat('#0a120a',.35,img='lcd',imgemit=.95),th=0)
    for i,c in enumerate(('#3f8f46','#c98a18','#b80f17')):ball(596+i*62,128,6,.31,mat(c,.2,0,1,emit=c,estr=2.2 if i==1 else .0),.7)
    for i in range(3):
        for j in range(2):rrect(898+i*56,54+j*44,46,33,7,.28,.38,PLASTIC('#d9d3c2' if (i,j)!=(2,1) else '#b23a36'),4)
    box(112,226,900,64,.13,.18,mat('#070707',.9),4);rrect(92,190,940,40,12,.12,1.0,B,8)
    for i,(x,w,r,z) in enumerate(((322,470,-5,.18),(312,480,4.5,.42),(352,452,-1.5,.68))):
        sheet(x,262,w,300,z,mat('#fff',.8,img='jam',bump=.15,bscale=9,bdist=.012),rot=r,seed=i+1,lift=lambda u,v:.045*math.sin(u*15)*v**1.5+.05*math.sin(u*7-v*9)+.12*(1-abs(2*(1-v)-1)**2))
    box(-3000,-3000,6000,6000,-1.2,-1.0,mat('#5d7a35',.9,bump=1,bscale=8,var=.4,varscale=3),0)
    render('close-printer')
    base((-1.4,-8.6,6.0),(2.5,-2.3,.0),58,1.0)
    for i in range(40):box(-700+i*52,-1500,52,3000,-.3,0,mat('#0c6b46' if i%2 else '#e9ebe6',.9,bump=.5,bscale=60,stretch=(3,1,1)),0)
    box(140,-1500,230,3000,0,.05,mat('#b80f17',.8,bump=.6,bscale=40),4)
    for i,(x,y,r,b,ro) in enumerate(((250,80,88,'b0',6),(262,268,92,'b13',-10),(244,452,90,'b2',8),(60,190,70,'b7',-14),(440,170,74,'b8',12),(436,360,72,'b10',-6),(60,390,74,'b4',7),(250,-110,86,'b12',-4),(60,0,70,'b6',9),(440,-20,72,'b3',5))):flair(x,y,r,b,.07,ro)
    render('close-flair')
    base((-2.0,-10.0,6.4),(2.6,-1.9,1.0),60,1.2)
    box(-3000,-3000,6000,6000,-.3,-.02,lam(),0)
    for i in range(5):sheet(-60+9*i,-150+5*i,560,453,0+.02*i,mat('#fff',.85,img='jam',bump=.1,bscale=9,bdist=.01),rot=-9+3*i,th=.012)
    mug(300,230,108,.12)
    sheet(470,60,170,150,.12,mat('#fff',.8,img='st2',bump=.06,bscale=9,bdist=.01),rot=12,seed=3,lift=lambda u,v:.18*(1-v)**2.2)
    render('close-mug')
ALL=dict(invite=invite,closeups=closeups,door=door,printer=printer,side=side,stapl=stapl,cards=cards,envs=envs,mat=mat_,flair=flairs,flags=flags,awards=awards,hangers=hangers,moves=moves,papers=papers)
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL):
        try:ALL[k]()
        except Exception as e:
            import traceback;traceback.print_exc()
