"""Dumb and Dumber (1994). Two men, one briefcase, wrong direction.
Showpiece: the briefcase full of IOUs. Door: the road sign they misread. Place: dog groomer tags. Game: a betting slip. Invite: a black tie invitation, in orange and blue."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Dumb and Dumber (1994)';KEY='dumb-and-dumber-1994';PRE='dumb'
CREDIT='Dumb and Dumber (1994), New Line Cinema. Still via TMDB.';SHORT='Dumb and Dumber (1994). Still via TMDB.'
OR=(242,122,32);BL=(134,190,222);NAVY=(28,52,104);GREEN=(0,104,72);RD=(208,44,40);CREAM=(253,246,226)
S=lambda i:f'dumb-{i}'
CAST=[dict(n='Lloyd',st=17,crop=(.15,.0,.78,1),g=1.1,job='Ask three people for something they will never agree to. Celebrate the smallest maybe.'),
 dict(n='Harry',st=18,crop=(.42,.0,1,.95),g=1.3,job='Your tongue is stuck to something cold. Talk like it for one full minute. Tell them it is fine.'),
 dict(n='Mary',st=10,crop=(.55,.05,1,.85),g=1.25,job='You left something behind on purpose. Hide one thing of yours and see who brings it back.'),
 dict(n='The Kidnapper',st=16,crop=(.25,.0,.95,.95),g=1.2,job='Where is the briefcase? Ask two people. Do not explain which briefcase.'),
 dict(n='The Doorman',st=5,crop=(.03,.0,.55,.90),g=1.35,job='Open every door. Stand very still until somebody tips you. Chips count.'),
 dict(n='The Stylist',st=9,crop=(.56,.0,.88,.58),g=1.3,job='Compliment three haircuts. One of the compliments has to be a lie. Never say which.')]
stock=lambda k:(255,226,190) if (k+k//2)%2==0 else (206,228,240)
C=lambda k:OR if (k+k//2)%2==0 else (74,142,190)
NAME=dict(x=90,y=300,w=490,s=136)
GSTOCK=[(255,232,200),(214,232,242)]
DISH=dict(x=110,y=(2112,2206),w=870,s=46)
INK=[26,25,30]
FIELDS=dict(guest=dict(x=540,y=1206,w=760,s=160,f='felt',rot=1,col=INK,a='m'),day=dict(x=300,y=1524,w=340,s=104,a='m'),time=dict(x=780,y=1524,w=300,s=104,a='m'),host=dict(x=540,y=1652,w=560,s=108,a='m'))
def door(low):
    p=Page(2480,3508,(250,248,240),13,low);p.CREDIT=CREDIT
    p.bleed(S(21),(.0,.0,1,1),0,2020,2480,1488,1.12)
    if not low:p.C[:2020]=p.C[:2020]*.0+np.array(GREEN[::-1],np.float32)*(1+p.g[:2020]*.5)[...,None]
    W_=p.on(WHITE);p.box(70,70,2410,1950,WHITE,20,90)
    p.text(200,470,'ASPEN','Oswald',400,W_,'ls',wt=600);p.text(200,800,'Dinner','Oswald',300,W_,'ls',wt=600);p.text(200,1110,'Dumb and Dumber','Oswald',300,W_,'ls',1560,600)
    ar=lambda d,x,y,z,a:d.polygon([tuple(np.array([x,y])+z*np.array([u*np.cos(a)-v*np.sin(a),u*np.sin(a)+v*np.cos(a)])) for u,v in((0,-1),(.8,-.1),(.8,.18),(.2,-.36),(.2,1),(-.2,1),(-.2,-.36),(-.8,.18),(-.8,-.1))],fill=255)
    p.draw(lambda d:(ar(d,2110,330,170,-np.pi/2),ar(d,2110,690,130,0),ar(d,2110,1000,130,0)),WHITE)
    p.lines([(70,1210,2410,1210)],WHITE,16)
    p.text(1240,1400,'TONIGHT. THIS WAY, PROBABLY','Oswald',170,W_,'ms',2080,600)
    p.para(1240,1480,['Lost? Good. Nobody here had a map either.'],'Oswald',104,2000,W_,a='m',wt=500)
    p.slip(1790,1790,980,260,-2,(255,240,150),lambda q:(q.hand(50,110,'we already came from there',size=94,seed=3,w=880),q.hand(50,210,'keep going. Lloyd',size=94,seed=5,w=880)),9)
    p.slip(560,1790,760,190,1.6,(252,250,244),lambda q:q.hand(50,120,'are we there yet','WaitingfortheSunrise',84,PENCIL,0,5,660),11)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(196,152,108),25,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    p.text(1240,250,'THE BRIEFCASE','LuckiestGuy',250,(70,38,22),'ms',2180,sp=4);p.text(1240,372,'EVERY CENT IS ACCOUNTED FOR','Oswald',90,(70,38,22),'ms',wt=600,sp=8)
    p.photo(S(6),(.0,.0,1,1),1010,620,650,800,-2.5,1.15,tapes=((-.95,-.95,42),(.95,-.95,-42)))
    p.photo(S(9),(.0,.0,1,1),860,540,1880,3010,2.2,1.3,tapes=((0,-1,88),))
    p.photo(S(5),(.0,.0,1,1),760,470,560,2320,-2,1.35,tapes=((.0,-1,92),))
    H1=('GochiHand',NAVY);H2=('Schoolbell',(150,40,36))
    N=[(1790,650,1080,420,2,(255,253,246),['I.O.U. two suits.','One orange, one blue.','Hats and canes extra.'],H1),
     (1800,1110,1060,400,-1.6,(255,240,150),['I.O.U. one fast red car.','$275,000','Hang on to this one.'],H1),
     (640,1500,1080,420,1.4,(214,232,242),['I.O.U. the big room.','All the nights. Also','everything in the little fridge.'],H2),
     (1830,1590,1040,400,2.2,(255,253,246),['I.O.U. skis, poles,','goggles and one more','pair of goggles.'],H2),
     (1770,2060,1120,420,-2,(255,226,190),['I.O.U. tips. Doorman,','the other doorman, a man','standing near a door.'],H1),
     (640,2850,1100,420,-1.4,(255,240,150),['I.O.U. haircuts, nails','and whatever they did','to our feet.'],H2),
     (1790,2480,960,300,1,(255,253,246),['I.O.U. one owl.','We are so sorry.'],H1),
     (640,3240,1160,330,1.8,(255,253,246),['I.O.U. petrol. Not much.','It is a very small bike.'],H1)]
    for i,(x,y,w,h,r,c,t,(f,col)) in enumerate(N):
        def wr(q,t=t,f=f,col=col,w=w,h=h,i=i):
            z=min(shrink(l,f,104,w-150) for l in t);s0=(h-len(t)*z*1.06)/2+z*.84
            for j,l in enumerate(t):q.hand(64,s0+j*z*1.06,l,f,z,col,0,i*9+j)
        p.slip(x,y,w,h,r,c,wr,30+i,torn=i%2==1)
    return p.out('show-black' if low else 'show')
def bone(d,x0,y0,x1,y1,r,**k):
    d.rounded_rectangle((x0+r*.7,y0+r*.45,x1-r*.7,y1-r*.45),r*.3,**k)
    for x in(x0+r,x1-r):
        for y in(y0+r,y1-r):d.ellipse((x-r,y-r,x+r,y+r),**k)
def front(p,k,c):
    col=C(k);p.bleed(S(c['st']),c['crop'],660,0,520,F,c['g']);p.lines([(656,0,656,F)],col,14)
    if p.low:
        im=Image.new('L',(CW,F),0);bone(ImageDraw.Draw(im),36,150,624,380,78,fill=255);m=np.asarray(im);e=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((7,7),np.uint8));p.paint(e.astype(np.float32)/255,TONER)
    else:p.draw(lambda d:bone(d,36,150,624,380,78,fill=255),(255,252,240))
    p.text(330,76,'MUTT CUTTS','LuckiestGuy',84,col,'mm',560,sp=2);p.text(330,130,"GOOD BOY'S NAME",'Oswald',30,TONER,'mm',wt=600,sp=3)
    p.text(330,424,'ANSWERS TO','Oswald',30,TONER,'mm',wt=600,sp=3);p.text(330,512,c['n'].upper(),'LuckiestGuy',84,col,'ms',560)
def back(p,k,c):
    p.block(0,0,CW,130,C(k),low=0);p.text(56,68,"TONIGHT YOU'RE",'Oswald',44,p.on(WHITE),'lm',wt=600,sp=2);p.text(CW-56,74,c['n'].upper(),'LuckiestGuy',84,p.on(WHITE),'rm',640)
    if p.low:p.lines([(56,130,CW-56,130)],TONER,6)
    job(p,c,60,178,1060);p.text(60,506,'If found, please return to Aspen.','Oswald',34,TONER,'ls',wt=500)
BET=[('Someone buys a very fast car',1),('Someone sells a dead bird',1),('The dog van makes it to Aspen',0),('A tongue gets stuck',1),('The snowball fight stays friendly',0),('Lloyd drives the right way all night',0),('A cork takes out an owl',1),('Lloyd gets the girl',0),('They take the job on the bikini bus',0),('A policeman drinks the wrong thing',1)]
def card(p,n):
    p.block(0,0,GW,360,(OR,(74,142,190))[n],low=0);p.text(96,190,'ONE IN A MILLION','LuckiestGuy',168,p.on(WHITE),'ls',1470,sp=2);p.text(100,296,'DUMB AND DUMBER. LOCK YOUR BETS IN BEFORE IT STARTS','Oswald',62,p.on(WHITE),'ls',1470,600,1)
    p.text(96,470,'PUNTER','Oswald',46,TONER,'ls',wt=600);p.lines([(270,474,1564,474)])
    y=530;p.text(120,y+34,'WILL IT HAPPEN?','Oswald',42,TONER,'lm',wt=600);[p.text(x,y+34,t,'Oswald',42,TONER,'mm',wt=600) for x,t in((1140,'YES'),(1300,'NO'),(1480,'RIGHT?'))]
    y=606;h=112
    for i,(t,_) in enumerate(BET):
        yy=y+i*h
        if i%2==0:p.block(96,yy,1564,yy+h,WHITE,low=0,op=.75)
        p.text(120,yy+h/2,t,'Oswald',58,TONER,'lm',930,500);p.box(1108,yy+24,1172,yy+88);p.box(1268,yy+24,1332,yy+88);p.lines([(1420,yy+92,1540,yy+92)],TONER,3)
    p.lines([(96,606,1564,606),(96,y+10*h,1564,y+10*h)],TONER,6)
    p.text(96,1812,'MOST RIGHT','LuckiestGuy',58,(OR,(54,112,160))[n],'ls');p.text(480,1810,'picks the next film.','Oswald',50,TONER,'ls',wt=500);p.text(96,1888,'MOST WRONG','LuckiestGuy',58,(OR,(54,112,160))[n],'ls');p.text(480,1886,'owes the winner one big favour. Sign here:','Oswald',50,TONER,'ls',wt=500);p.text(96,1980,'I.O.U.','LuckiestGuy',60,TONER,'ls');p.lines([(290,1984,1564,1984)])
    p.lines([(96,2134,1564,2134),(96,2228,1564,2228)],TONER,3);rate(p,sys.modules[__name__],1530,128)
    p.text(GW/2,2300,'It happened: '+', '.join(str(i+1) for i,b in enumerate(BET) if b[1])+'. The rest, no chance.','CourierPrime-Regular',34,TONER,'mm',rot=180);p.text(GW/2,2350,'No peeking until the credits.','CourierPrime-Regular',34,TONER,'mm')
IST=[7,12,10,16,5,9];ICR=[(.0,.0,.56,1),(.0,.0,1,1),(.0,.0,1,1),(.1,.0,1,1),(.0,.0,.62,1),(.0,.0,1,1)];IG=[1.1,1.4,1.3,1.2,1.35,1.3]
IST[1]=25;ICR[1]=(.05,.0,.62,1);IG[1]=1.6
INT=['there is a chance of dessert','no licking the freezer','bring your own briefcase','bring the briefcase','tipping is encouraged','come as you are, we will fix it']
def invite(k):
    p=Page(IW,IH,(236,232,224),70+k);p.CREDIT=SHORT;p.C[:,:540]=np.array(OR[::-1],np.float32)*(1+p.g[:,:540]*.5)[...,None];p.C[:,540:]=np.array(BL[::-1],np.float32)*(1+p.g[:,540:]*.5)[...,None]
    q=Page(940,1080,(253,250,240),40+k);q.box(24,24,916,1056,OR,6);q.box(38,38,902,1042,(74,142,190),4)
    q.text(470,150,'You are most cordially','PinyonScript',104,NAVY,'ms',820);q.text(470,250,'invited, probably','PinyonScript',104,NAVY,'ms',820)
    for y,t in((486,None),(790,None),(918,None)):q.lines([(90,y,850,y)],(176,170,160),3)
    q.text(470,556,'to dinner and a movie, dressed as','PinyonScript',72,NAVY,'ms',820);q.text(470,668,CAST[k]['n'].upper(),'LuckiestGuy',108,C(k) if C(k)==OR else (54,112,160),'ms',800)
    q.text(230,816,'THE DATE','Oswald',28,NAVY,'mm',wt=600,sp=4);q.text(710,816,'THE TIME','Oswald',28,NAVY,'mm',wt=600,sp=4);q.text(470,944,'WITH LOVE FROM','Oswald',28,NAVY,'mm',wt=600,sp=4)
    q.text(470,1022,INT[k],'PinyonScript',54,NAVY,'ms',800)
    p.photo(S(IST[k]),ICR[k],860,620,540,390,(-1.6,1.4,-1,1.6,-1.4,1)[k],IG[k],border=30,tapes=(((-.9,.9)[k%2],-1,(40,-40)[k%2]),))
    p.place(np.clip(q.C,0,255),np.ones((1080,940),np.float32),540,1290,0,.4,9);return p
TABLE=(196, 212, 222);ORDER='burger|surf|onion rings|taquitos'
META={'host': 'your two best friends', 'door': ('Door sign: the road to Aspen', 'A green road sign. Aspen that way, dinner this way. Dumb and Dumber tonight.'), 'show': ('The briefcase full of IOUs', 'The briefcase laid open: eight handwritten IOUs and three photos'), 'place': ('Dog tag place cards with a secret job', 'Six Mutt Cutts dog tags to cut and fold, a photo on the front and a secret job on the back'), 'game': ('One in a million betting slips', 'A betting slip. Will it happen, yes or no, ten times, then score the food'), 'whole': 'The Dumb and Dumber kit laid out flat: a road sign, a sheet of IOUs, dog tags, a betting slip and a black tie invite', 'inside': ['A road sign for the door, pointing the wrong way', 'The briefcase, every IOU accounted for', 'A Mutt Cutts tag and a secret job for each guest', 'A betting slip each: will it happen?', 'A very formal phone invite for each guest']}
if __name__=='__main__':run(sys.modules[__name__])
