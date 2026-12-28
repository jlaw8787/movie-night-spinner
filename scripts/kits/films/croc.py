"""Crocodile Dundee (1986). A New York reporter goes to Walkabout Creek in the Northern Territory to meet a bushman who survived a crocodile, then takes him home to New York.
Showpiece: the slate at the Walkabout Creek pub, chalked up with everyone's tab. Door: the pub's painted sign. Place: a hat band with crocodile teeth. Game: bush fact or bluff. Invite: a newspaper clipping."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Crocodile Dundee (1986)";KEY='crocodile-dundee-1986';PRE='cd'
STILLS={
 'mick':(21,),
 'wally':(14,),
 'pub':(5,),
 'escarp':(19,),
 'city':(10,),
 'bush':(15,),
 'grin':(23,),
 'tip':(4,)
}
CREDIT="Crocodile Dundee (1986), Rimfire Films. Still via TMDB.";SHORT='Crocodile Dundee (1986). Still via TMDB.'
INK=(42,30,22);OCHRE=(200,122,54);RUST=(166,70,38);SAND=(240,226,196);KHAKI=(132,124,84);LEATHER=(92,60,36);TOOTH=(240,232,206);SLATE=(36,44,40);CHALK=(236,236,226);YEL=(240,196,40);NEWS=(234,230,216);GUM=(86,110,72)
S=lambda i:f'cd-{i}'
CAST=[dict(n='Mick Dundee',st='mick',crop=(0.26,0.0,0.78,0.92),g=1.0,job='You are a legend in the bush and a little lost in the city. Greet everyone with a firm handshake. Be amazed by one ordinary thing on the table.'),
 dict(n='Sue Charlton',st='bush',crop=(0.08,0.3,0.4,0.92),g=1.0,job='You are a New York reporter on assignment. Take notes on everyone. Ask the guest opposite whether their best story is actually true.'),
 dict(n='Wally Reilly',st='wally',crop=(0.56,0.0,0.98,0.82),g=1.0,job='You are Mick\'s business partner and his biggest promoter. Tell Mick\'s story to anyone who will listen. Make it a little bigger each time.'),
 dict(n='The Pub Croc',st='tip',crop=(0.7,0.0,1.0,0.76),g=1.05,job='You are the crocodile at the Walkabout Creek pub. Say nothing all night. Stare at anyone who reaches for a second helping, then smile.'),
 dict(n='The Top End',st='escarp',crop=(0.0,0.0,0.34,0.62),g=1.0,job='You are the bush: big, quiet and very old. If anyone says they could survive out here on their own, raise one eyebrow and wait.'),
 dict(n='New York',st='city',crop=(0.56,0.1,1.0,0.86),g=1.0,job='You are the big city, loud and busy. Talk over the quiet ones. Every time someone says hello to you, look surprised.')]
stock=lambda k:SAND
NAME=dict(x=420,y=360,w=700,s=116)
GSTOCK=[SAND,(244,238,224)]
DISH=dict(x=130,y=(2196,2286),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1300,w=640,s=96,f='felt',rot=-1.5,col=[42,30,22],a='m'),host=dict(x=360,y=1480,w=520,s=68),day=dict(x=360,y=1580,w=300,s=68),time=dict(x=760,y=1580,w=170,s=68))
def solid(p,fn,fill,edge,w=5):
    """a flat shape: filled in colour, and an ink edge that also prints on the black only version"""
    if not p.low:p.draw(fn,fill,1.)
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def croc(p,cx,cy,s,fill=(86,120,70),edge=INK):
    """a side-on crocodile walking right: long snout, ridged back, tail"""
    P=[(cx-60*s,cy+2*s),(cx-44*s,cy-3*s),(cx-24*s,cy-8*s),(cx-4*s,cy-10*s),(cx+16*s,cy-11*s),(cx+30*s,cy-9*s),(cx+38*s,cy-6*s),(cx+60*s,cy-3*s),(cx+60*s,cy+1*s),(cx+38*s,cy+3*s),(cx+28*s,cy+5*s),(cx+22*s,cy+12*s),(cx+16*s,cy+12*s),(cx+14*s,cy+6*s),(cx-4*s,cy+6*s),(cx-8*s,cy+12*s),(cx-14*s,cy+12*s),(cx-16*s,cy+5*s),(cx-30*s,cy+4*s)]
    solid(p,lambda d:d.polygon(P,fill=255),fill,edge,max(3,int(s*.9)))
    p.draw(lambda d:d.ellipse((cx+30*s,cy-10*s,cx+34*s,cy-6*s),fill=255),edge)
    p.draw(lambda d:[d.polygon([(x,cy-10*s+(x-cx+40*s)*0.0),(x+3*s,cy-15*s),(x+6*s,cy-10*s)],fill=255) for x in np.arange(cx-30*s,cx+18*s,7*s)],edge)
def tooth(d,x,y,h,w,lean=1):
    """a crocodile tooth standing up out of a hat band: root at x,y, tip h above, curving over a little"""
    t=np.linspace(0,1,30);c=lean*.5*w*t**2;r=w/2*(1-t)**.7
    L=[(x+cc-rr,y-h*u) for u,cc,rr in zip(t,c,r)];R=[(x+cc+rr,y-h*u) for u,cc,rr in zip(t,c,r)][::-1]
    base=[(x+w/2*np.cos(a),y+w*.2*np.sin(a)) for a in np.linspace(0,np.pi,12)]
    d.polygon(L+R+base,fill=255)
def door(low):
    p=Page(2480,3508,(226,176,120) if not low else (250,250,250),611,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    p.block(140,130,2340,1060,(236,222,186),14);p.box(170,160,2310,1030,p.on(LEATHER,TONER),10,10)
    p.text(1240,420,'WALKABOUT CREEK','Bevan',200,p.on(RUST,TONER),'ms',2000)
    p.text(1240,600,'HOTEL','Bevan',150,p.on(INK,TONER),'ms',2000,sp=30)
    p.lines([(420,680,2060,680)],p.on(LEATHER,TONER),6)
    p.text(1240,800,'COLD POTS. COUNTER MEALS. NORTHERN TERRITORY','Oswald',76,p.on(INK,TONER),'ms',1960,wt=600,sp=4)
    p.text(1240,940,'Mind the croc on your way in.','DMSerifDisplay',70,p.on(LEATHER,TONER),'ms',1900)
    p.photo(S('pub'),(.0,.14,1,1),1900,1068,1240,1760,1.2,1.0,border=28,tapes=((-.92,-1,-30),(.92,-1,30)))
    R=('Hats on. Boots on. Tab under Wally\'s name.','Crocodiles wait outside, mostly.','The beer is cold and so is the welcome, at first.')
    for i,t in enumerate(R):p.text(1240,2560+i*150,t,'DMSerifDisplay',92,INK,'ms',2100)
    for k,x in enumerate((640,1040,1440,1840)):croc(p,x,3020,3.0)
    p.text(1240,3300,'CROCODILE DUNDEE TONIGHT, WITH DINNER','Bevan',84,p.on(RUST,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(214,168,112) if not low else (250,250,250),613,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    if not p.low:p.block(120,120,2360,2340,(120,78,44),10)
    p.box(120,120,2360,2340,p.on((80,50,28),TONER),8,10)
    if not p.low:p.block(180,180,2300,2280,SLATE,4)
    C=p.on(CHALK,TONER);Y=p.on((240,214,120),TONER)
    p.hand(1240,380,'ON THE SLATE',font='CaveatBrush',size=170,col=C,seed=1,a='m',w=1600)
    p.hand(1240,480,'walkabout creek hotel, northern territory',font='CaveatBrush',size=70,col=Y,seed=2,a='m',w=1600)
    R=[('wally','4 pots. told the croc story twice.','$5.20'),('mick','1 pot. let wally do the talking.','$1.30'),('the lady from new york','2 pots. took notes. her paper pays.','$2.60'),('the bloke in the corner','asleep since lunch. tab on hold.','$3.90'),('the big croc','nil. does not drink.','$0.00')]
    for i,(a,b,c) in enumerate(R):
        y=700+i*240;p.hand(260,y,a,font='CaveatBrush',size=84,col=Y,seed=10+i,w=760);p.hand(260,y+86,b,font='CaveatBrush',size=70,col=C,seed=20+i,w=1500)
        p.hand(2200,y+40,c,font='CaveatBrush',size=96,col=C,seed=30+i,a='r',w=360)
        p.draw(lambda d,y=y:d.line((260,y+120,2220,y+120),fill=255,width=3),p.on((150,160,150),TONER),.6)
    p.hand(260,1950,'total owing: ask wally.',font='CaveatBrush',size=96,col=C,seed=50,w=1200)
    p.hand(260,2150,'mick\'s leg: still on, scar and all.',font='CaveatBrush',size=72,col=Y,seed=51,w=1900)
    p.photo(S('wally'),(.0,.0,1,1),860,484,640,2740,-3,1.0,border=16,tapes=((0,-1,88),))
    p.photo(S('grin'),(.14,.1,1,1),860,484,1840,2760,3,1.0,border=16,tapes=((0,-1,92),))
    cx,cy,r=1240,3190,230
    if not p.low:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),(196,60,44),1.)
    p.draw(lambda d:[d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=6),d.ellipse((cx-r+30,cy-r+30,cx+r-30,cy+r-30),outline=255,width=3)],p.on(SAND,TONER) if not p.low else TONER)
    p.text(cx,cy-30,'WALKABOUT','Bevan',58,p.on(SAND,TONER),'ms',r*2-100);p.text(cx,cy+45,'CREEK','Bevan',58,p.on(SAND,TONER),'ms',r*2-100)
    p.text(cx,cy+115,'COLD POTS','Oswald',34,p.on(SAND,TONER),'ms',r*2-140,wt=600,sp=4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,LEATHER,4,10)
    p.photo(S(c['st']),c['crop'],300,400,210,272,-2,c['g'],border=12,credit=False)
    for i in range(7):
        x=470+i*94;L=(96,74,104,82,110,76,92)[i]
        solid(p,lambda d,x=x,L=L,i=i:tooth(d,x,150,L,50,(1,-1)[i%2]),(226,206,160),INK,5)
    solid(p,lambda d:d.rounded_rectangle((400,130,CW-60,206),8,fill=255),LEATHER,INK,4)
    p.lines([(412,142,CW-72,142),(412,194,CW-72,194)],p.on((150,110,70),TONER),3)
    for i in range(7):
        x=470+i*94;p.lines([(x-14,136,x+14,200),(x+14,136,x-14,200)],p.on((50,32,20),TONER),5)
    p.lines([(420,390,CW-80,390)],INK,3)
    p.text(420,450,c['n'].upper(),'Bevan',40,p.on(RUST,TONER),'ls',680)
    p.text(420,498,'Walkabout Creek, Northern Territory','DMSerifDisplay',32,INK,'ls',680)
def back(p,k,c):
    p.box(30,30,CW-30,F-30,LEATHER,4,10)
    p.text(70,125,'Your job in the bush','Bevan',50,p.on(RUST,TONER),'ls',640);p.text(CW-70,122,c['n'],'Oswald',40,INK,'rs',400,wt=600)
    p.lines([(70,152,CW-70,152)],INK,4)
    job(p,c,70,228,1040,48,'DMSerifDisplay');p.text(70,500,'Keep it to yourself, like a good yarn.','DMSerifDisplay',32,p.on(GUM,TONER),'ls',1040)
Q=[[('In the film, Walkabout Creek is in the Northern Territory.',1),('Saltwater crocodiles only live in salt water.',0),('Wombat poo comes out shaped like cubes.',1),('Darwin is the capital of the Northern Territory.',1),('Emus can fly short distances when frightened.',0),('In the film, a crocodile bit Mick on the leg.',1),('Uluru is in Queensland.',0),('A billabong is a waterhole left behind by a river.',1)],
 [('A group of kangaroos is called a mob.',1),('Koalas are a kind of bear.',0),('Kakadu National Park is in the Northern Territory.',1),('The platypus lays eggs.',1),('Mick goes to New York by ship.',0),('A swag is a bushman\'s bedroll.',1),('The whole film was shot in New York.',0),('The Top End is the north of the Northern Territory.',1)]]
def card(p,n):
    c1=(RUST,GUM)[n]
    solid(p,lambda d:d.rounded_rectangle((90,70,GW-90,360),26,fill=255),YEL,INK,10)
    p.box(116,96,GW-116,334,INK,4,18)
    p.text(GW//2,230,'BUSH FACT OR BLUFF','Bevan',112,p.on(INK,TONER),'ms',1320)
    p.text(GW//2,300,'FOR TWO. NEXT 8 STORIES, TRUE OR TALL','Oswald',42,p.on(INK,TONER),'ms',1320,wt=600,sp=4)
    p.para(110,450,'Take turns. Read one of your eight out loud to your partner, straight faced. They call fact or bluff and you tick what they said. A right call scores them one. A wrong call scores you one. Answers are upside down at the bottom.','DMSerifDisplay',44,1440,INK,1.28)
    y=760;p.text(110,y,'THE STORY','Oswald',36,c1,'ls',600,wt=600,sp=3);p.text(1330,y,'FACT','Oswald',36,c1,'ms',wt=600,sp=2);p.text(1480,y,'BLUFF','Oswald',36,c1,'ms',wt=600,sp=2)
    p.lines([(100,y+22,1560,y+22)],INK,4)
    for r,(t,a) in enumerate(Q[n]):
        yy=y+90+r*128;p.text(110,yy+10,str(r+1),'Bevan',50,c1,'ls')
        L=wrap(t,'DMSerifDisplay',44,1060)
        for j,l in enumerate(L):p.text(180,yy+(j*52)-(len(L)-1)*26+10,l,'DMSerifDisplay',44,INK,'ls')
        for x in(1330,1480):p.draw(lambda d,x=x,yy=yy:d.ellipse((x-28,yy-24,x+28,yy+32),outline=255,width=4),INK)
        p.lines([(100,yy+64,1560,yy+64)],(170,160,140),2)
    yy=y+90+8*128+10
    p.text(110,yy,'THEIR SCORE','Oswald',40,c1,'ls',400,wt=600,sp=3);p.box(440,yy-60,600,yy+20,INK,4);p.text(800,yy,'YOUR SCORE','Oswald',40,c1,'ls',400,wt=600,sp=3);p.box(1110,yy-60,1270,yy+20,INK,4)
    p.text(110,yy+80,'Highest score picks the film. Lowest buys the next round.','DMSerifDisplay',42,INK,'ls',1440)
    p.lines([(100,2090,1560,2090)],INK,4)
    p.text(110,2142,'CROCS FOR THE FOOD, OUT OF FIVE','Oswald',36,c1,'ls',900,wt=600,sp=3)
    for i in(0,1):
        for q in range(5):croc(p,830+q*160,DISH['y'][i]-14,1.25)
    p.text(GW-110,2350,'Answers: '+', '.join(f'{i+1} '+('fact' if a else 'bluff') for i,(t,a) in enumerate(Q[n]))+'.','DMSerifDisplay',32,(120,110,100),'la',rot=180)
IST=['bush','tip','escarp','city','mick','wally'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
CAP=['Mick and Sue in the bush.','Mick tips his hat, Walkabout Creek.','Mick at home in the Top End.','A busy street in New York.','The man himself, out bush.','Mick and his business partner, Wally.']
INT=['bring a hat','wear sensible boots','the bush is coming to dinner','dress for the big smoke','first round is on Wally','tell your best yarn']
def invite(k):
    p=Page(IW,IH,(196,126,60),620+k,tex='Paper006',amt=.45);p.CREDIT=SHORT
    def clip(q):
        q.text(40,80,'FEATURES','Oswald',34,INK,'ls',400,wt=600,sp=6);q.text(q.W-40,80,'PAGE 9','Oswald',34,INK,'rs',300,wt=600,sp=6)
        q.lines([(40,100,q.W-40,100),(40,108,q.W-40,108)],INK,3)
        q.text(q.W//2,220,'CROCODILE MAN','PlayfairSC-Black',96,INK,'ms',q.W-80);q.text(q.W//2,320,'COMES TO DINNER','PlayfairSC-Black',80,INK,'ms',q.W-80)
        q.text(q.W//2,380,'A bushman from the Top End, a table set for guests, and a film','DMSerifDisplay',32,INK,'ms',q.W-80)
    p.slip(540,980,940,1640,0,NEWS,clip,70+k,torn=True)
    p.photo(S(IST[k]),ICR[k],800,450,540,860,0,IG[k],border=0)
    p.text(140,1130,CAP[k],'DMSerifDisplay',32,INK,'ls',800)
    p.lines([(140,1148,940,1148)],(150,140,120),2)
    p.text(540,1210,'The paper is pleased to report that','DMSerifDisplay',40,INK,'ms',800)
    p.lines([(220,1325,860,1325)],INK,3)
    p.text(540,1380,'is invited to dinner and a film, as '+CAST[k]['n'],'DMSerifDisplay',36,INK,'ms',800)
    for y,s in((1480,'HOST'),(1580,'WHEN')):p.text(140,y,s,'Oswald',32,INK,'ls',200,wt=600,sp=2);p.lines([(300,y+16,920,y+16)],INK,3)
    p.text(690,1580,'AT','Oswald',30,INK,'ls',wt=600)
    p.hand(540,1700,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,720,'m')
    return p
TABLE=(120,74,40);ORDER='cold pot|barra|steak|prawn|crackling|calamari|crumble'
META={'host':'the bushman from the Top End','door':('Door sign: the Walkabout Creek Hotel','The Walkabout Creek Hotel sign: cold pots, counter meals, mind the croc on your way in. Crocodile Dundee tonight.'),'show':('The pub slate','The slate at the Walkabout Creek pub, chalked up with everyone\'s tab: Wally\'s four pots, Mick letting Wally talk, the bloke asleep in the corner, and the big croc'),'place':('Croc tooth hat band place cards with a secret job','Six place cards with a leather hat band and crocodile teeth, a photo, and a secret job on the back'),'game':('Bush fact or bluff','Eight bush stories each, read them straight faced, your partner calls fact or bluff, then crocs for the food'),'whole':'The Crocodile Dundee kit laid out flat: the Walkabout Creek Hotel door sign, the pub slate, croc tooth hat band place cards, a fact or bluff card and a newspaper clipping invite','inside':['A Walkabout Creek Hotel sign for the door','The pub slate','A croc tooth hat band and a secret job for each guest','A fact or bluff card for every two guests','A newspaper clipping invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
