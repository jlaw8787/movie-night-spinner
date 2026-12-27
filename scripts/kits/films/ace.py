"""Ace Ventura: Pet Detective (1994). A Miami pet detective hunts for the Dolphins' kidnapped mascot, a bottlenose dolphin called Snowflake, before the Super Bowl.
Showpiece: the missing dolphin poster for Snowflake. Door: the pet detective's office door. Place: a bone shaped pet tag. Game: a logic grid, whose pet is whose. Invite: the landlord's no pets notice."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Ace Ventura: Pet Detective (1994)";KEY='ace-ventura-pet-detective-1994';PRE='av'
STILLS={
 'ace':(2,),
 'melissa':(7,),
 'einhorn':(20,),
 'camp':(34,),
 'landlord':(33,),
 'tank':(22,),
 'pets':(38,),
 'parcel':(28,),
 'tutu':(26,),
 'tank2':(29,),
 'parrot':(4,)
}
CREDIT="Ace Ventura: Pet Detective (1994), Morgan Creek, Warner Bros. Still via TMDB.";SHORT='Ace Ventura (1994). Still via TMDB.'
INK=(24,28,34);TEAL=(0,124,134);ORG=(236,110,38);PINK=(214,64,118);YEL=(250,212,72);CREAM=(250,246,234);RED=(200,40,40);HALL=(118,150,128)
TAG=[(214,172,84),(206,62,58),(0,132,140),(62,108,188),(220,104,150),(186,190,196)]
S=lambda i:f'av-{i}'
CAST=[dict(n='Ace Ventura',st='ace',crop=(0.42,0.0,0.9,1),g=1.0,job='You are the pet detective and the best one in Miami. Make a big entrance. Say alrighty then at least three times, and talk to any animal you meet.'),
 dict(n='Melissa Robinson',st='melissa',crop=(0.36,0.0,0.76,0.78),g=1.0,job='You run publicity for the Miami Dolphins. Keep the evening on schedule. Roll your eyes at the pet detective, then laugh anyway.'),
 dict(n='Lt. Lois Einhorn',st='einhorn',crop=(0.44,0.0,0.84,0.72),g=1.0,job='You are the police lieutenant on the case and you have no time for pet detectives. Shoot down every theory at the table. You have a secret. Keep it.'),
 dict(n='Ronald Camp',st='camp',crop=(0.33,0.05,0.58,0.55),g=1.0,job='You are very rich and you collect rare animals, a shark included. Host as if this is your party. Show off one thing you own, at length.'),
 dict(n='Mr. Shickadance',st='landlord',crop=(0.06,0.25,0.4,0.95),g=1.0,job='You are the landlord and the rule is no pets. Check under the table at least once. If you hear a noise, ask who is in there.'),
 dict(n='Snowflake',st='tank',crop=(0.25,0.15,0.85,1),g=1.0,job='You are the missing dolphin. Slip away from the table once without anyone noticing. Come back as if nothing happened.')]
stock=lambda k:CREAM
NAME=dict(x=420,y=318,w=540,s=104)
GSTOCK=[CREAM,(240,246,244)]
DISH=dict(x=130,y=(750,825),w=560,s=38)
FIELDS=dict(guest=dict(x=560,y=1310,w=600,s=100,f='felt',rot=-1,col=[24,28,34],a='m'),host=dict(x=330,y=1500,w=560,s=74),day=dict(x=330,y=1610,w=330,s=74),time=dict(x=790,y=1610,w=200,s=74))
def paw(d,x,y,r,fill=255,w=0):
    """a paw print: one pad and four toes"""
    o=dict(fill=fill) if not w else dict(outline=255,width=w)
    d.ellipse((x-r*.62,y-r*.2,x+r*.62,y+r*.72),**o)
    for a,b,s in((-.78,-.42,.27),(-.3,-.86,.29),(.3,-.86,.29),(.78,-.42,.27)):d.ellipse((x+a*r-s*r,y+b*r-s*r*1.2,x+a*r+s*r,y+b*r+s*r*1.2),**o)
def bone(d,x0,y0,x1,y1,fill=255,w=0):
    h=y1-y0;r=h*.27;o=dict(fill=fill) if not w else dict(outline=255,width=w)
    if not w:
        d.rectangle((x0+r,y0+h*.2,x1-r,y1-h*.2),fill=fill)
        for cx in(x0+r,x1-r):
            for cy in(y0+r,y1-r):d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=fill)
    else:
        m=Image.new('L',(int(x1-x0+2*w),int(y1-y0+2*w)),0);q=ImageDraw.Draw(m);bone(q,w,w,x1-x0+w,y1-y0+w);a=np.asarray(m)>0
        e=a&~cv2.erode(a.astype(np.uint8),np.ones((w,w),np.uint8)).astype(bool);d.bitmap((x0-w,y0-w),Image.fromarray((e*255).astype(np.uint8)),fill=255)
def door(low):
    p=Page(2480,3508,(250,230,150) if not low else (250,250,250),511,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(150,150,2330,980,TEAL,24);p.box(190,190,2290,940,p.on(CREAM,TONER),6,16)
    p.text(1240,430,'ACE VENTURA','Bangers',200,p.on(CREAM,TONER),'ms',1900,sp=10)
    p.text(1240,700,'PET DETECTIVE','Bangers',260,p.on(YEL,TONER),'ms',2000,sp=12)
    p.text(1240,850,'MISSING PETS FOUND. DINNER SERVED.','BarlowCondensed-Bold',80,p.on(CREAM,TONER),'ms',1900)
    p.photo(S('pets'),(.0,.0,1,1),1800,1012,1240,1640,1.5,1.15,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Animals welcome. Humans by appointment.','If the landlord asks, there are no pets in here.','Mind the penguins on the way in.','The case is open until dessert.')):p.text(1240,2440+i*150,t,'BarlowCondensed-Medium',100,INK,'ms',2000)
    p.draw(lambda d:[paw(d,x,3120+(i%2)*40,44) for i,x in enumerate(range(260,2300,170))],p.on(ORG,TONER))
    p.text(1240,3360,'ACE VENTURA TONIGHT, WITH DINNER','Bangers',110,p.on(PINK,TONER),'ms',2100,sp=4)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,246),513,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.block(110,110,2370,700,INK,0);p.text(1240,600,'MISSING','Bangers',520,p.on(CREAM,TONER),'ms',2160,sp=24)
    p.text(1240,960,'DOLPHIN','Bangers',300,RED,'ms',2200,sp=18)
    p.text(1240,1070,'ANSWERS TO SNOWFLAKE. VERY FRIENDLY. LOVES AN AUDIENCE.','BarlowCondensed-Bold',70,INK,'ms',2200)
    p.photo(S('tank'),(.0,.0,1,1),1560,878,1240,1690,-1.2,1.0,border=24,tapes=((-.9,-1,-30),(.9,-1,30)))
    p.hand(2330,2245,'her tank. last seen here.',size=90,col=BIRO,rot=-2,seed=3,w=1000,a='r')
    R=[('KIND','Bottlenose dolphin'),('JOB','Mascot, Miami Dolphins'),('LAST SEEN','Her tank at the stadium'),('FOUND IN THE TANK','One small amber stone'),('NEEDED BACK BY','The Super Bowl. No pressure.')]
    for i,(a,b) in enumerate(R):
        y=2350+i*104;p.text(170,y,a,'BarlowCondensed-Bold',58,TEAL,'ls',560);p.text(760,y,b,'BarlowCondensed-Medium',66,INK,'ls',1100);p.lines([(170,y+26,1880,y+26)],(190,190,190),3)
    Q=[(2150+230*(1 if i%2==0 else .78)*np.sin(np.pi*i/14),2595-230*(1 if i%2==0 else .78)*np.cos(np.pi*i/14)) for i in range(28)]
    if not p.low:p.draw(lambda d:d.polygon(Q,fill=255),YEL,1.)
    p.draw(lambda d:d.line(Q+Q[:1],fill=255,width=7),INK)
    p.text(2150,2575,'REWARD','Bangers',92,INK,'ms',300);p.text(2150,2665,'ask for Ace','BarlowCondensed-Bold',50,INK,'ms',300)
    p.hand(170,2970,'she cannot have gone far. she is a dolphin.',size=84,col=RED,rot=-1,seed=7,w=1700)
    y0,y1=3060,3508;n=8;w=(2370-110)/n
    p.lines([(110,y0,2370,y0)],INK,4);p.lines([(110+i*w,y0,110+i*w,y1) for i in range(1,n)],(120,120,120),3)
    for i in range(n):
        x=110+i*w+w/2
        if i==5:
            if not p.low:p.draw(lambda d:d.polygon([(110+i*w+3,y0+60)]+[(110+i*w+3+t*(w-6),y0+60+(14 if t*10%2<1 else -6)) for t in np.linspace(0,1,11)]+[(110+(i+1)*w-3,y0+60),(110+(i+1)*w-3,y1),(110+i*w+3,y1)],fill=255),(214,214,206),1.)
            continue
        p.text(x-26,y0+230,'Ace Ventura','BarlowCondensed-Bold',58,INK,'mm',rot=90);p.text(x+38,y0+230,'Pet Detective','BarlowCondensed-Medium',50,INK,'mm',rot=90)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,TEAL,4,10)
    col=TAG[k];x0,y0,x1,y1=70,95,1110,455
    if not p.low:p.draw(lambda d:bone(d,x0,y0,x1,y1),col,1.)
    p.draw(lambda d:bone(d,x0,y0,x1,y1,w=7),p.on(tuple(int(v*.55) for v in col),TONER))
    p.draw(lambda d:d.ellipse((1030-22,275-22,1030+22,275+22),outline=255,width=7),INK)
    p.cut(S(c['st']),c['crop'],280,280,235,275,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((235-142,275-142,235+142,275+142),outline=255,width=8),INK)
    p.text(420,200,'IF FOUND, PLEASE RETURN TO','BarlowCondensed-Bold',30,INK,'ls',540)
    p.lines([(420,338,960,338)],INK,3)
    p.text(420,385,c['n'].upper(),'Bangers',40,INK,'ls',540,sp=2)
    p.draw(lambda d:paw(d,1060,500,22),p.on(ORG,TONER))
def back(p,k,c):
    p.text(60,120,'YOUR CASE NOTES','Bangers',70,TEAL,'ls',640,sp=3);p.text(CW-60,115,c['n'],'BarlowCondensed-Bold',44,INK,'rs',440)
    p.lines([(60,150,CW-60,150)],INK,4)
    job(p,c,60,225,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Keep it quiet. The landlord is listening.','BarlowCondensed-Medium',34,PINK,'ls',1060)
PUZ=[dict(pets=['parrot','iguana','raccoon','penguin'],spots=['wardrobe','bathtub','fridge','under the bed'],
 clues=['The penguin is not in Flat 1 or Flat 4.','The parrot lives one flat below the penguin.','The iguana is in the bathtub.','Flat 4 hides its pet under the bed.','The parrot is not in the fridge.','Nothing in Flat 2 is in the fridge.'],
 ans='Flat 1 iguana, bathtub. Flat 2 parrot, wardrobe. Flat 3 penguin, fridge. Flat 4 raccoon, under the bed.'),
 dict(pets=['cat','dog','monkey','tortoise'],spots=['laundry basket','linen cupboard','under the sink','behind the couch'],
 clues=['The monkey is in Flat 2 or Flat 3.','The monkey hides in the linen cupboard.','The dog lives two flats above the cat.','Nothing in Flat 1 is under the sink, and neither is the tortoise.','The cat sleeps in the laundry basket.','The tortoise is not in Flat 4.'],
 ans='Flat 1 tortoise, behind the couch. Flat 2 cat, laundry basket. Flat 3 monkey, linen cupboard. Flat 4 dog, under the sink.')]
def card(p,n):
    c1=(TEAL,PINK)[n];P=PUZ[n]
    p.block(90,60,760,170,c1,14);p.text(425,140,'CASE FILE No. '+str(n+1),'Bangers',66,p.on(CREAM,TONER),'ms',620,sp=4)
    p.lines([(90,170,1570,170)],c1,8)
    p.text(90,350,'WHOSE PET IS WHOSE?','Bangers',150,INK,'ls',1480,sp=4)
    p.para(90,415,'Mr Shickadance says no pets. Four flats are hiding one each anyway. Use the clues to work out which pet lives in which flat, and where it hides. Tick for yes, cross for no. First to crack the case picks the film.','BarlowCondensed-Medium',44,1480,INK,1.26)
    p.box(90,630,1570,865,INK,4,12)
    p.text(130,690,'PAW PRINTS FOR THE FOOD, OUT OF FIVE','Bangers',44,c1,'ls',900,sp=2)
    for i in(0,1):
        for q in range(5):p.draw(lambda d,x=860+q*140,y=DISH['y'][i]-16:paw(d,x,y,32,w=5),INK)
    y=945
    for i,t in enumerate(P['clues']):p.text(90,y+i*62,str(i+1)+'.','Bangers',44,c1,'ls');p.text(150,y+i*62,t,'BarlowCondensed-Medium',44,INK,'ls',1400)
    LW,C,HH=330,100,230;gx,gy=90,1265;cols=P['pets']+P['spots'];rows=['Flat '+str(i) for i in range(1,5)]+P['spots']
    X=lambda j:gx+LW+j*C;Y=lambda i:gy+HH+i*C
    for j,t in enumerate(cols):p.text(X(j)+C/2+14,gy+HH-16,t,'BarlowCondensed-Bold',38,c1 if j<4 else INK,'ls',HH-30,rot=90)
    for i,t in enumerate(rows):p.text(gx+LW-18,Y(i)+C/2+14,t,'BarlowCondensed-Bold',40,INK if i<4 else c1,'rs',LW-30)
    L=[]
    for i in range(9):L.append((gx+LW,Y(i),X(8 if i<=4 else 4),Y(i)))
    for j in range(9):L.append((X(j),gy+HH,X(j),Y(8 if j<=4 else 4)))
    p.lines(L,INK,3);p.lines([(X(4),gy+HH,X(4),Y(8)),(gx+LW,Y(4),X(8),Y(4)),(gx+LW,gy+HH,X(8),gy+HH),(gx+LW,gy+HH,gx+LW,Y(8))],INK,7)
    p.text(X(5)-20,Y(5)+40,'CASE NOTES','Bangers',48,c1,'ls',440,sp=2)
    p.lines([(X(5)-20,Y(5)+40+k*90,1570,Y(5)+40+k*90) for k in(1,2,3)],(150,150,150),3)
    p.hand(X(5)-10,Y(5)+120,'follow the clues.',size=64,col=BIRO,seed=n,w=440,rot=-2)
    p.hand(X(5)-10,Y(5)+210,'and the smell.',size=64,col=BIRO,seed=n+4,w=440,rot=-2)
    p.text(GW-90,2362,'Answers: '+P['ans'],'BarlowCondensed-Medium',30,(120,120,120),'la',rot=180)
IST=['landlord','parcel','pets','tutu','tank2','parrot'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['the pets stay hidden','handle with care','bring your own penguin','dress for a disguise','the dolphin is optional','talk to the parrot']
def invite(k):
    p=Page(IW,IH,HALL,540+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(70,90,1010,1830,(250,248,240),4)
    for x in(130,950):p.draw(lambda d,x=x:d.ellipse((x-22,128,x+22,172),fill=255),RED)
    p.text(540,250,'NOTICE TO ALL TENANTS','SpecialElite',58,INK,'ms',820)
    p.text(540,420,'NO PETS.','Bangers',190,RED,'ms',860,sp=8)
    p.text(540,500,'No dogs. No cats. No birds. No exceptions.','SpecialElite',34,INK,'ms',840)
    p.photo(S(IST[k]),ICR[k],720,405,540,790,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,1070,'Dinner, however, is allowed.','SpecialElite',44,INK,'ms',840)
    p.hand(540,1160,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,760,'m')
    p.lines([(230,1330,890,1330)],INK,3)
    p.text(540,1400,'TENANT. PLAYING AS '+CAST[k]['n'].upper(),'SpecialElite',32,TEAL,'ms',820)
    for y,s in((1500,'HOST'),(1610,'WHEN')):p.text(160,y,s,'SpecialElite',32,INK,'ls',160);p.lines([(320,y+16,900,y+16)],INK,3)
    p.text(540,1740,'The management. Ace Ventura, with dinner.','SpecialElite',32,INK,'ms',840)
    return p
TABLE=(0,96,104);ORDER='key lime|mojito|cuban|croquet|wings|animal|fruit'
META={'host':'the best pet detective in Miami','door':('Door sign: the pet detective\'s office','The pet detective\'s office door: animals welcome, humans by appointment, mind the penguins. Ace Ventura tonight.'),'show':('The missing dolphin poster','A missing poster for Snowflake the dolphin: last seen in her tank at the stadium, one amber stone found, needed back by the Super Bowl, with tear-off tabs'),'place':('Bone shaped pet tag place cards with a secret job','Six bone shaped pet tags with a round photo and a secret job on the back'),'game':('Whose pet is whose','A logic grid: four flats, four hidden pets, four hiding places, a different case on each card, then paw prints for the food'),'whole':'The Ace Ventura kit laid out flat: the pet detective\'s door sign, the missing dolphin poster, bone shaped pet tag place cards, a logic grid card and a no pets notice invite','inside':['A pet detective\'s sign for the door','A missing poster for Snowflake the dolphin','A bone shaped pet tag and a secret job for each guest','A logic grid card for every two guests','A no pets notice invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
