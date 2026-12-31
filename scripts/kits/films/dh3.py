"""Die Hard with a Vengeance (1995). A detective and a Harlem shopkeeper race around New York on one very long hot day, answering riddles at payphones.
Showpiece: a street map of the day, marked up in pen. Door: Simon says. Place: a subway station sign. Game: riddles against the clock, plus a water jug puzzle. Invite: a bar of gold from the vault."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Die Hard with a Vengeance (1995)";KEY='die-hard-with-a-vengeance-1995';PRE='dv'
STILLS={'john':(11,),'zeus':(6,),'phone':(2,),'traffic':(22,),'harbour':(23,),'park':(25,),'bridge':(5,),'listen':(26,)
}
CREDIT="Die Hard with a Vengeance (1995), 20th Century Fox. Still via TMDB.";SHORT='Die Hard with a Vengeance (1995). Still via TMDB.'
INK=(22,22,24);BLUE=(30,80,150);RED=(204,52,36);CREAM=(246,242,230);YEL=(244,200,40);STEEL=(110,120,130)
S=lambda i:f'dv-{i}'
WATER=(170,206,226);LAND=(246,240,222);PARK=(168,204,150);AU=(222,178,64);LAU=(248,220,130);DAU=(104,68,8);BLK=(24,24,26)
LINE=((208,46,40),(24,100,180),(240,130,30),(20,140,80),(130,60,150),(236,190,40))
stock=lambda k:BLK
NAME=dict(x=530,y=290,w=560,s=120)
FIELDS=dict(guest=dict(x=540,y=1080,w=760,s=128,f='felt',rot=-1,col=[70,46,8],a='m'),host=dict(x=390,y=1390,w=540,s=90,col=[70,46,8]),day=dict(x=390,y=1510,w=310,s=90,col=[70,46,8]),time=dict(x=730,y=1510,w=200,s=90,col=[70,46,8]))
CAST=[dict(n='John McClane',st='john',f=(.63,.34,.66),job='You are having a very long day. Sigh loudly once during dinner, then carry on like a hero.'),
 dict(n='Zeus',st='zeus',f=(.54,.3,.6),job='You did not ask to be here. Question every plan at the table tonight, then help anyway.'),
 dict(n='The Payphone',st='zeus',f=(.17,.76,.48),job='You always ring at the worst time. Ask someone a riddle just as they take a big bite.'),
 dict(n='The Traffic',st='traffic',f=(.56,.62,.7),job='You slow everyone down. Whenever food is passed around, make it stop at you first.'),
 dict(n='The Harbour',st='harbour',f=(.5,.5,.9),job='You are calm and cool. When the table gets loud, bring the volume back down with a quiet word.'),
 dict(n='The Park',st='park',f=(.34,.42,.8),job='You are where people catch their breath. Make sure everyone gets a break between courses.')]
GSTOCK=[CREAM,(244,238,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def jug(p,x,y,s=1.):
    """a water jug, for scores"""
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-20*s,y-18*s,x+20*s,y+24*s),6,fill=255),CREAM,1.)
    p.draw(lambda d:d.rounded_rectangle((x-20*s,y-18*s,x+20*s,y+24*s),6,outline=255,width=3),INK)
    p.draw(lambda d:d.rectangle((x-8*s,y-28*s,x+8*s,y-18*s),outline=255,width=3),INK)
    p.draw(lambda d:d.arc((x+12*s,y-12*s,x+32*s,y+12*s),-90,90,fill=255,width=3),INK)
RID=[('What has keys but cannot open a lock?','A piano'),('What gets wetter the more it dries?','A towel'),('What has hands but cannot clap?','A clock'),('What can you catch but not throw?','A cold'),('The more you take, the more you leave behind.','Footsteps'),('What has a neck but no head?','A bottle'),('What goes up and never comes down?','Your age'),('What has one eye but cannot see?','A needle')]
def card(p,n):
    c1=(BLUE,RED)[n];c2=(RED,BLUE)[n]
    p.text(90,240,'Answer the phone','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'ONE CALLER, EVERYONE ELSE RACES','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The caller reads out a riddle and counts slowly to ten. First to shout the right answer scores a point and becomes the next caller. Nobody gets it by ten? The caller scores. Answers are printed upside down at the bottom, so no peeking.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,(q,a) in enumerate(RID):p.text(110,790+i*72,str(i+1)+'.  '+q,'BarlowCondensed-Medium',44,INK,'ls',1400)
    p.text(90,1400,'BONUS: WITH A 5 LITRE JUG AND A 3 LITRE JUG, MEASURE EXACTLY 4 LITRES.','Oswald',34,c2,'ls',1480,wt=600)
    p.text(90,1490,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1530,300+i*240,1640,INK,3,6)
    p.text(90,1790,'WATER JUGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):jug(p,960+q*120,DISH['y'][i]-6,1.)
    ans='  '.join(str(i+1)+'. '+a for i,(q,a) in enumerate(RID))
    p.text(800,2150,ans,'BarlowCondensed-Medium',32,(120,120,120),'ms',1500,rot=180)
    p.text(800,2090,'Jug: fill the 5, pour into the 3, empty the 3, pour the 2 left into the 3, fill the 5, top up the 3. 4 left.','BarlowCondensed-Medium',30,(120,120,120),'ms',1500,rot=180)
def door(low):
    p=Page(2480,3508,BLK,4701,low,amt=.3);p.CREDIT=CREDIT
    p.bleed(S('listen'),(0,0,1,1),0,0,2480,1395,1.12);p.block(0,1395,2480,1425,RED,0,1.)
    R=p.on((240,60,44));W=p.on(WHITE)
    p.text(1240,1790,'SIMON SAYS','ArchivoBlack',330,R,'ms',2240)
    for i,(a,b) in enumerate((('SIMON SAYS','come in.'),('SIMON SAYS','wipe your feet.'),('SIMON SAYS','answer the phone.'),('','Eat the last bread roll.'))):
        y=2050+i*230
        if a:p.text(130,y,a,'ArchivoBlack',84,R,'ls');p.text(850,y,b,'ArchivoBlack',150,W,'ls',1500)
        else:p.text(130,y,b,'ArchivoBlack',150,W,'ls',1600)
        p.lines([(130,y+60,2350,y+60)],p.on((80,80,84)),4)
    p.hand(1780,2735,'Simon did not say!',size=170,col=R,rot=4,seed=4,w=520)
    p.text(1240,3090,'Nobody leaves the table to ring the police.','BarlowCondensed-Bold',116,W,'ms',2200)
    p.text(1240,3340,'DIE HARD WITH A VENGEANCE TONIGHT, WITH DINNER','Oswald',104,p.on(YEL),'ms',2220,wt=600)
    return p.out('door-black' if low else 'door')
def wipe(p,x0,y0,x1,y1,col):
    """a solid label that hides what is under it, on the black only version too"""
    if p.low:p.C[int(y0):int(y1),int(x0):int(x1)]=250
    p.block(x0,y0,x1,y1,col,0,1.)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else WATER,4703,low,folds=(880,1754,2630),amt=.6);p.CREDIT=CREDIT
    L=[(1010,0),(1290,0),(1350,260),(1330,520),(1400,900),(1440,1300),(1430,1750),(1500,2100),(1580,2420),(1500,2700),(1330,2900),(1190,3120),(1080,3200),(1000,3080),(930,2700),(880,2200),(850,1600),(880,900),(940,420)]
    from PIL import ImageDraw as ID
    m=Image.new('L',(2480,3508),0);ID.Draw(m).polygon(L,fill=255);M=blur(np.asarray(m,np.float32)/255,3);E=lambda P:poly(p,P,LAND,1.,8,p.on((120,150,170)))
    E([(0,0),(620,0),(600,700),(540,1500),(560,2300),(430,2900),(300,3508),(0,3508)]);E([(1700,0),(2480,0),(2480,900),(1880,820),(1640,420)]);E([(1700,1080),(2480,1120),(2480,3508),(1500,3508),(1640,3060),(1820,2500),(1720,1900),(1640,1400)]);E(L)
    g=Image.new('L',(2480,3508),0);d=ID.Draw(g)
    for i in range(-10,90):d.line((700,i*58+90,1700,i*58-110),fill=255,width=4)
    for i in range(0,13):d.line((780+i*68,-100,900+i*68,3400),fill=255,width=8 if i%3==0 else 5)
    p.paint(np.asarray(g,np.float32)/255*(M>.5),p.on((206,196,170),(190,190,190)),1.,0,0,False)
    poly(p,[(1050,880),(1240,843),(1290,1560),(1104,1600)],PARK,1.,5,p.on((110,150,96)))
    for t,x,y,a in(('NEW JERSEY',290,1950,90),('THE BRONX',2150,540,0),('QUEENS',2110,1340,0),('BROOKLYN',2030,2880,0)):p.text(x,y,t,'Oswald',100,p.on((150,140,112),(130,130,130)),'ms',wt=600,sp=12,rot=a)
    p.text(735,1700,'HUDSON RIVER','Oswald',60,p.on((80,130,170)),'ms',wt=400,sp=10,rot=90)
    R=(206,30,34);ST=[(1090,430),(960,1190),(1180,3010),(1440,2560),(1890,230)]
    path(p,[(1090,430),(1010,800),(960,1190)],R,15,64);path(p,[(960,1190),(985,1900),(1060,2560),(1180,3010)],R,15,64);path(p,[(1180,3010),(1330,2800),(1440,2560)],R,15,64);path(p,[(1440,2560),(1500,1900),(1600,1060),(1890,230)],R,15,64)
    for i,(x,y) in enumerate(ST):p.cut_dot(x,y,62,R,p.on(WHITE),9);p.text(x,y+6,str(i+1),'ArchivoBlack',78,p.on(WHITE),'mm')
    def tag(x,y,w,a,b):
        wipe(p,x,y,x+w,y+218,WHITE);p.box(x,y,x+w,y+218,R,6,6);p.text(x+24,y+74,a,'Oswald',58,INK,'ls',w-48,wt=600);p.hand(x+26,y+170,b,size=96,col=BIRO,w=w-60,seed=x)
    tag(90,330,760,'138th AND AMSTERDAM','met Zeus. he saved my life');tag(90,1090,740,'72nd AND BROADWAY','phone booth. riddle one')
    tag(90,2780,800,'WALL STREET STATION','took the subway. bad idea');tag(1580,2470,810,'TOMPKINS SQUARE PARK','two jugs. four gallons');tag(1700,640,700,'THE BALLPARK','nobody home')
    wipe(p,0,3200,2480,3508,NAVYB);p.text(110,3340,'THE DAY SO FAR','ArchivoBlack',130,p.on(WHITE),'ls',1200);p.text(110,3440,'ONE HANGOVER. FIVE STOPS. NO LUNCH','Oswald',66,p.on(YEL),'ls',1200,wt=600)
    p.photo(S('phone'),(0,0,1,1),820,560,1960,1790,3,1.05,border=28,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    def rid(q):
        q.para(46,40,['seven wives, seven sacks,','seven cats, all those kits.','how many going to St Ives?'],'ReenieBeanie',84,760,BIRO,1.0);q.text(430,430,'ONE. just him.','PermanentMarker',86,q.on(R),'ms',720)
    p.slip(1935,3260,860,480,-3,(250,226,110),rid,9)
    return p.out('show-black' if low else 'show')
NAVYB=(24,46,92)
def front(p,k,c):
    W=p.on(WHITE);p.lines([(0,34,CW,34)],W,7);C=LINE[k]
    p.cut_dot(262,292,214,C,p.on(C),6);p.cut(S(c['st']),face(c['f'],1.),370,370,262,292,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.14)
    p.text(510,142,'NEXT STOP','ArchivoBlack',60,W,'ls',580);p.block(510,170,1130,330,WHITE,6,1.);p.box(510,170,1130,330,INK,3,6)
    p.text(510,414,c['n'],'ArchivoBlack',62,W,'ls',610);p.text(510,472,'Exit at the kitchen','BarlowCondensed-Bold',50,W,'ls',560);p.text(CW-26,F-18,SHORT,'CourierPrime-Regular',14,W,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(248,246,240),0,1.,0);p.block(0,0,CW,26,LINE[k],0,1.,3);p.text(60,124,'The caller says','ArchivoBlack',58,INK,'ls',620);p.text(1120,124,c['n'],'BarlowCondensed-Bold',46,INK,'rs',400);p.lines([(60,152,1120,152)],INK,6);job(p,c,60,192,1060,60,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Do not tell anyone. Do not call the police.','BarlowCondensed-Medium',48,p.on(RED),'ls',1060)
def invite(k):
    p=Page(IW,IH,AU,4740+k,amt=.9,tex='Paper006');p.CREDIT=SHORT
    a=np.linspace(1.12,.88,IH)[:,None,None];p.C[:]=np.clip(p.C*a,0,250)
    for P,c in(([(0,0),(IW,0),(980,100),(100,100)],LAU),([(0,0),(100,100),(100,IH-100),(0,IH)],(236,198,92)),([(IW,0),(IW,IH),(980,IH-100),(980,100)],(178,134,40)),([(0,IH),(100,IH-100),(980,IH-100),(IW,IH)],(150,108,28))):poly(p,P,c,.75)
    E=lambda x,y,t,f,s,w=None,**q:(p.text(x+3,y+4,t,f,s,LAU,'ms',w,**q),p.text(x,y,t,f,s,DAU,'ms',w,**q))
    E(540,230,'ONE BAR ONLY','AlfaSlabOne',120,800);E(540,310,'BORROWED FROM THE VAULT','Oswald',56,780,wt=600)
    p.cut(S(CAST[k]['st']),face(CAST[k]['f'],1.15),640,556,540,630,lambda d,w,h:d.rounded_rectangle((0,0,w,h),36,fill=255),0,1.12,credit=True);p.box(218,350,862,910,DAU,8,24)
    p.lines([(160,1112,920,1112)],DAU,5);E(540,1230,'You are worth your weight in dinner','AlfaSlabOne',50,780)
    for y,s in((1390,'HOST'),(1510,'WHEN')):p.text(160,y,s,'AlfaSlabOne',52,DAU,'ls');p.lines([(380,y+22,920,y+22)],DAU,4)
    E(540,1660,'DIE HARD WITH A VENGEANCE','AlfaSlabOne',60,780);E(540,1730,'AFTER DINNER','AlfaSlabOne',50,780);p.text(540,1796,'Weight: 12.5 kilos. Bring a truck.','BarlowCondensed-Bold',46,DAU,'ms',780);return p
TABLE=(34,34,36);ORDER="beef patties|chicken and waffles|gyro|caramel slab|crumb cake|bacon egg and cheese|lemonade"
META={'host':'the caller with all the riddles','door':('Door sign: Simon says','John and Zeus at the payphone from the film over a big Simon says. Come in, wipe your feet, and watch for the one he did not say.'),'show':('The day so far','A street map of the city with five stops marked in red, notes in pen and the riddle on a sticky note'),'place':('Station sign place cards','Six black station signs with the photo in a coloured line bullet, and what the caller says on the back'),'game':('Answer the phone','A caller reads riddles and counts to ten while everyone races to answer, plus a water jug puzzle, then water jugs for the food'),'whole':'The Die Hard with a Vengeance kit laid out flat: a Simon says door sign, the marked up city map, station sign place cards, an answer the phone riddle card and a gold bar invite','inside':['A Simon says sign for the door','The city map with the whole day on it','A station sign and a secret job for each guest','A riddle card for the table',"A gold bar for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
