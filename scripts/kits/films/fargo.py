"""Fargo (1996). A car salesman's plan to have his wife kidnapped goes horribly wrong in snowy Minnesota, and a very pregnant, very polite police chief follows the trail.
Showpiece: Jerry's car finance form, with serial numbers nobody can read. Door: the snowed in car park. Place: a car park ticket stub. Game: police notebook. Invite: an envelope with Norm's three cent stamp."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Fargo (1996)";KEY='fargo-1996';PRE='fg'
STILLS={'marge':(33,),'margeb':(3,),'jerry':(17,),'carl':(23,),'wade':(16,),'norm':(32,),'quiet':(26,),'park':(9,),'lot':(4,),'smile':(27,)
}
CREDIT="Fargo (1996), Gramercy Pictures. Still via TMDB.";SHORT='Fargo (1996). Still via TMDB.'
INK=(28,30,38);RED=(176,40,40);NAVY=(40,54,80);BROWN=(120,86,52);SNOW=(238,242,246);CREAM=(244,242,238);DARK=(30,34,46)
S=lambda i:f'fg-{i}'
RED=(186,36,38);NAVY=(36,52,84);BROWN=(120,86,52);SNOW=(244,247,250);CREAM=(246,243,234);DARK=(30,34,46);CARD_=(246,226,150);GREEN=(40,104,76)
CAST=[dict(n='Marge',st='marge',f=(.615,.215,.43),job='You are polite, patient and never miss a thing. Ask friendly questions until someone confesses who ate the last bite.'),
 dict(n='Jerry',st='jerry',f=(.46,.31,.62),job='You are always selling something. Talk up the side dishes like they are a great deal.'),
 dict(n='Carl',st='carl',f=(.46,.35,.7),job='You never stop talking. Keep the conversation going, even when nobody asks.'),
 dict(n='Wade',st='wade',f=(.51,.4,.8),job='You like to be in charge of the money. Insist on paying for dessert, then make a big deal of it.'),
 dict(n='Norm',st='norm',f=(.21,.25,.5),job='You are quiet and kind. Make sure everyone got their favourite dish from the buffet.'),
 dict(n='The Quiet One',st='quiet',f=(.58,.34,.66),job='You say nothing at all. Communicate only by nodding until dessert.')]
stock=lambda k:CARD_
NAME=dict(x=80,y=306,w=470,s=118)
FIELDS=dict(guest=dict(x=140,y=1130,w=800,s=130,f='felt',rot=-1,col=[28,30,38]),host=dict(x=360,y=1300,w=560,s=88),day=dict(x=360,y=1430,w=330,s=88),time=dict(x=780,y=1430,w=220,s=88))
GSTOCK=[CREAM,(232,236,240)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def pine(p,x,y,s=1.):
    """a little pine tree, for scores"""
    p.draw(lambda d:d.polygon([(x,y-26*s),(x-18*s,y+8*s),(x+18*s,y+8*s)],outline=255,width=3),INK,1.)
    p.lines([(x,y+8*s,x,y+22*s)],INK,3)
def card(p,n):
    c1=(NAVY,RED)[n];c2=(RED,NAVY)[n]
    p.text(90,240,'Police notebook','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TWENTY QUESTIONS TO CRACK THE CASE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the detective. The detective leaves the room while the table picks one thing on the table, like a fork or the salt. The detective comes back and asks yes or no questions, politely, and tallies them below. Crack it in ten or fewer for two points, twenty or fewer for one.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'QUESTIONS ASKED','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Detective '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',320);p.lines([(440,y+10,1000,y+10)],(150,150,160),2)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PINE TREES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,150,160),2)
        for q in range(5):pine(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points shovels the dishes. Nicely.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,SNOW,7801,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.C[1180:3508]=p.still(S('park'),(.12,0,.72,1),2480,2328,1.12,5,.9,True)*(1+p.g[1180:3508]*.2)[...,None]
    if not p.low:
        f=np.clip((np.arange(3508)-1180)/420,0,1)[:,None,None]**1.2;base=np.array(SNOW[::-1],np.float32);p.C=p.C*np.where(np.arange(3508)[:,None,None]<1180,1,f)+base*np.where(np.arange(3508)[:,None,None]<1180,0,1-f)
    p.text(160,480,'LONG WALK','ArchivoBlack',330,INK,'ls',2160);p.text(160,800,'FROM THE CAR','ArchivoBlack',330,INK,'ls',2160)
    p.text(166,960,'Come in out of the cold then. There is a buffet and everything.','BarlowCondensed-Medium',110,INK,'ls',2100)
    p.text(166,1130,'FARGO TONIGHT, WITH DINNER','Oswald',120,p.on(RED),'ls',2100,wt=600)
    p.slip(640,3230,860,250,-2,(255,240,150),lambda q:(q.hand(50,116,'scraper is by the door.',size=118,seed=3,w=770),q.hand(50,214,'please put it back',size=112,seed=5,w=770)),6)
    return p.out('door-black' if low else 'door')
def smudge(p,x,y,w,h,seed):
    """a number that got wet, then got rubbed, then got faxed"""
    r=np.random.default_rng(seed);im=Image.new('L',(int(w),int(h)),0);d=ImageDraw.Draw(im)
    t=''.join(r.choice(list('0368BSG5'),15));d.text((20,h*.72),t,font=ft('CourierPrime-Bold',int(h*.72)),fill=255,anchor='ls');m=np.asarray(im,np.float32)/255
    k=np.ones((1,int(38+seed%3*14)),np.float32);k/=k.sum();a=cv2.filter2D(m,-1,k);b=np.roll(blur(m,5),int(r.integers(6,16)),1);m=np.clip(a*1.5+b*.8,0,1)*np.clip(.75+.3*noise(int(h),int(w),24,seed),.2,1);p.paint(np.clip(blur(m,2.2),0,.95),p.c((36,38,50)),.95,x,y,False)
def show(low):
    p=Page(2480,3508,CREAM,7803,low,folds=(1754,));p.CREDIT=CREDIT
    p.text(130,250,'VEHICLE FINANCE','ArchivoBlack',170,NAVY,'ls',1700);p.text(134,340,'SCHEDULE OF CARS. PLEASE TYPE CLEARLY','Oswald',66,NAVY,'ls',1600,wt=600,sp=3);p.text(2350,230,'PAGE 1','CourierPrime-Bold',60,INK,'rs');p.text(2350,300,'by fax','CourierPrime-Regular',50,INK,'rs')
    p.lines([(130,390,2350,390)],NAVY,12)
    for i,(a,b) in enumerate((('DEALER','Jerry Lundegaard, sales'),('LENDER','The people who keep ringing'),('AMOUNT','$320,000'),('FOR','Oh, just some cars there'))):
        y=500+i*118;p.text(130,y,a,'Oswald',54,NAVY,'ls',wt=600);p.text(520,y,b,'SpecialElite',78,INK,'ls',1100);p.lines([(130,y+36,1560,y+36)],(170,176,190),3)
    p.photo(S('jerry'),(.12,0,.88,.92),620,430,1990,660,3,1.15,border=26,tapes=((.9,-.94,36),))
    y0=1040;p.block(130,y0,2350,y0+110,NAVY,0,1.)
    for x,t in((160,'CAR'),(900,'SERIAL NUMBER'),(1900,'READABLE?')):p.text(x,y0+80,t,'Oswald',62,p.on(WHITE),'ls',wt=600)
    for i,(c,n) in enumerate((('Tan sedan','no'),('Other tan sedan','no'),('Burnt umber sedan','no'),('One with undercoating','no'),('Demo car','is this a thumb?'))):
        y=y0+110+i*176;p.lines([(130,y+176,2350,y+176)],(170,176,190),3);p.text(160,y+116,c,'SpecialElite',72,INK,'ls',690);smudge(p,900,y+20,930,134,i+3);p.hand(1910,y+122,n,size=126,col=RED,seed=i+2,w=430)
    p.lines([(870,y0,870,y0+990),(1870,y0,1870,y0+990),(130,y0,130,y0+990),(2350,y0,2350,y0+990)],(170,176,190),4)
    p.draw(lambda d:[d.ellipse((840+j*8,y0+106+j*5,1880-j*6,y0+1010-j*8),outline=255,width=13) for j in(0,1)],RED)
    p.hand(130,2260,'Jerry, we cannot read a single one of these.',size=170,col=RED,seed=4,w=1500);p.hand(130,2420,'third time we have asked. call us.',size=150,col=RED,seed=6,w=1300)
    p.lines([(130,2520,2350,2520)],NAVY,6);p.text(130,2630,"THE DEALER'S ANSWER",'Oswald',62,NAVY,'ls',wt=600)
    for i,t in enumerate(('Yah, you bet. I will fax that right over there.','Same numbers, bit bigger. Should be fine then.','Got to go. My father in law is here, and there is supper.')):p.hand(130,2780+i*150,t,size=140,seed=i+8,w=1560)
    p.photo(S('smile'),(.2,0,1,.95),560,430,2010,2900,-3,1.1,border=26,tapes=((-.88,-.94,-40),));p.hand(2010,3240,'just a few questions',size=108,seed=5,a='m')
    p.stamp('RETURNED TO SENDER',700,3330,-3,110,RED)
    return p.out('show-black' if low else 'show')
def bars(p,x,y0,y1,w,seed,col):
    r=np.random.default_rng(seed);z=x
    while z<x+w:q=int(r.choice([4,4,8,12]));p.lines([(z,y0,z,y1)],col,q);z+=q+int(r.choice([8,10,16]))
def front(p,k,c):
    p.block(0,0,CW,96,NAVY,0,1.);p.text(60,72,'LONG TERM PARKING','ArchivoBlack',58,p.on(WHITE),'ls',760);p.text(1120,72,'$4.00','CourierPrime-Bold',62,p.on(CARD_),'rs')
    p.lines([(780,y,780,y+14) for y in range(110,F-10,30)],NAVY,5)
    p.cut(S(c['st']),face(c['f'],.86),318,370,962,316,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.12);p.box(803,131,1121,501,p.on(NAVY),7)
    p.text(64,166,'DRIVER','Oswald',38,NAVY,'ls',wt=600);p.block(60,186,740,340,(255,248,214),6,1.);p.box(60,186,740,340,p.on(NAVY),4,6)
    p.text(64,412,c['n'].upper(),'Oswald',62,INK,'ls',420,wt=600);p.text(64,482,'Lost the car? It is the white one','BarlowCondensed-Medium',42,INK,'ls',430);bars(p,520,376,500,220,k+2,INK)
def back(p,k,c):
    p.block(0,0,CW,F,(250,250,246),0,1.,0);p.text(60,106,'TERMS OF PARKING','ArchivoBlack',62,p.on(NAVY),'ls',740);p.text(1120,106,c['n'],'Oswald',46,INK,'rs',330,wt=600);p.lines([(60,136,1120,136)],p.on(NAVY),6);job(p,c,60,176,1060,60,'BarlowCondensed-Medium',lead=1.22);p.text(60,500,'Keep it to yourself now. Okay then.','BarlowCondensed-Medium',48,p.on(RED),'ls',1060)
def invite(k):
    p=Page(IW,IH,(238,226,200),7840+k,tex='Paper006',amt=.7);p.CREDIT=SHORT
    if not p.low:
        for i in range(-2,60):
            for y in(0,IH-44):poly(p,[(i*60,y),(i*60+34,y),(i*60+14,y+44),(i*60-20,y+44)],(RED,NAVY)[i%2],1.)
    # Norm's stamp: teeth, picture, three cents
    w,h=640,720;x,y=360,120;m=Image.new('L',(w+2,h+2),255);d=ImageDraw.Draw(m)
    for q in range(0,w+40,40):[d.ellipse((q-12,v-12,q+12,v+12),fill=0) for v in(0,h)]
    for q in range(0,h+40,40):[d.ellipse((u-12,q-12,u+12,q+12),fill=0) for u in(0,w)]
    a=Page(w+2,h+2,(252,250,242),k+3,tex='Paper001',amt=.3);a.CREDIT=SHORT;a.bleed(S(CAST[k]['st']),face(CAST[k]['f'][:2]+(min(1,CAST[k]['f'][2]*1.1),),550/560),46,46,550,560,1.1);a.text(46,680,CAST[k]['n'].upper(),'Oswald',50,GREEN,'ls',330,wt=600);a.text(596,684,'3c','DMSerifDisplay',84,GREEN,'rs')
    p.place(a.C,np.asarray(m,np.float32)/255,x+w/2,y+h/2,-1.5,.4,8)
    p.draw(lambda d:[d.ellipse((210-q,260-q,210+q,260+q),outline=255,width=6) for q in(150,126)],(60,60,76),.75);p.text(210,232,'BRAINERD','Oswald',46,(60,60,76),'ms',210,wt=600);p.text(210,290,'MINN','Oswald',42,(60,60,76),'ms',wt=600);p.text(210,336,'SNOW','CourierPrime-Bold',34,(60,60,76),'ms')
    for j in range(5):t=np.linspace(350,440,30);path(p,np.c_[t,180+j*44+12*np.sin((t-350)/38)],(60,60,76),5)
    p.text(140,960,'TO','Oswald',44,INK,'ls',wt=600);p.lines([(140,1156,960,1156)],INK,3)
    for y,s in((1300,'HOST'),(1430,'WHEN')):p.text(140,y,s,'Oswald',46,INK,'ls',wt=600);p.lines([(360,y+20,960,y+20)],INK,3)
    p.hand(540,1590,'supper, then the film. dress warm',size=112,seed=k+3,a='m',w=880);p.text(540,1720,'FARGO','ArchivoBlack',120,RED,'ms',800);p.text(540,1800,'Norm got the three cent. Everybody needs the little ones','BarlowCondensed-Medium',46,INK,'ms',860);return p
TABLE=(30,36,50);ORDER="cheese curds|hotdish bites|relish tray|roast beef|walleye|apple pie|mocha"
META={'host':'the nicest police chief in Minnesota','door':('Door sign: the snowed in car park','A white door sign over a still of one car and one man in a huge snowy car park. Come in out of the cold.'),'show':("Jerry's finance form","Jerry's car finance form with five serial numbers too smudged to read, red notes from the lender and a very cheerful answer"),'place':('Car park ticket place cards','Six long term parking tickets with a photo on the stub, and the terms on the back'),'game':('Police notebook','One detective asks twenty polite yes or no questions to find the thing the table picked, then pine trees for the food'),'whole':"The Fargo kit laid out flat: the snowed in car park door sign, Jerry's smudged finance form, car park ticket place cards, a police notebook game card and an envelope with a three cent stamp",'inside':['The snowed in car park for the door',"Jerry's finance form",'A car park ticket and a job for each guest','A police notebook card for the table',"An envelope with a three cent stamp for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
