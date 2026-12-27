import sys;sys.path.insert(0,'/home/claude/osk')
from scenes import *
def whole():
    s=reset(1200,1500,int(os.environ.get('SM','24')),float(os.environ.get('SC','1')),transparent=False)
    box(-50,-50,1300,1600,-.4,-.02,mat('#9aa3a8',.42,0,.2,bump=.12,bscale=45,var=.07,varscale=1.4),0)
    P='/home/claude/osk/pg/'
    def pap(x,y,w,h,f,r,z,cu=.06):sheet(x,y,w,h,z,mat('#fff',.8,img=P+f,bump=.1,bscale=8,bdist=.01),rot=r,curl=cu)
    pap(20,40,470,665,'w-door0.png',-4,.02)
    pap(690,560,430,608,'w-mat0.png',5,.02)
    pap(60,900,400,566,'w-game-card.png',-7,.03)
    pap(760,1080,380,538,'w-jobs0.png',-5,.20)
    # the printer, standing proud of the desk
    e=group(newobjs(lambda:None));before=set(bpy.data.objects)
    box(520,30,650,455,.0,1.1,PLASTIC('#d5cebb'),22)
    sheet(520,30,650,455,1.115,mat('#fff',.45,0,.1,img=P+'w-printer.png',alpha=True),th=0)
    g=stapler(330,735,470);
    for o in g:o.location.z+=.42
    for i,(x,y,r) in enumerate(((36,690,-6),(500,520,3),(486,930,-4),(500,1112,5),(300,1290,-3),(500,1290,4))):
        sheet(x,y,232,116,.12+.01*i,mat('#fff',.5,0,.2,img=P+f'w-card{i}.png'),rot=r,th=.02)
    for x,y,w,r,t in((210,560,190,8,'env_cake'),):sheet(x,y,w*1.1,w*1.02,.16,mat('#fff',.85,img=t,bump=.3,bscale=11,bdist=.012),rot=r,curl=.05)
    for i,(x,y,r,b,ro) in enumerate(((560,745,40,'b0',8),(640,700,38,'b8',-9),(500,850,38,'b2',6),(60,860,38,'b7',-10),(700,1240,40,'b3',12),(1130,690,40,'b13',8),(1140,1010,38,'b12',-6),(470,1440,38,'b10',9))):flair(x,y,r,b,.14,ro)
    floppy(560,1385,104,'fl0',-10,z=.14);floppy(676,1360,104,'fl2',8,z=.16)
    mug(1085,545,62,.02)
    sheet(640,500,92,84,.2,mat('#fff',.8,img='st4'),rot=-8,seed=3,lift=lambda u,v:.15*(1-v)**2.2)
    render('whole')
whole()
