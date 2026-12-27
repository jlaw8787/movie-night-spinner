"""E.T. the Extra-Terrestrial (1982). A dinner kept quiet from Mum, and a guest who is a long way from home.
Showpiece: a missing notice drawn by a kid. Door: quarantine, with crayon. Place: trick or treat bags. Game: build the phone. Invite: a pizza order slip."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='E.T. the Extra-Terrestrial (1982)';KEY='e-t-the-extra-terrestrial-1982';PRE='et'
STILLS={
 'elliott':(43,),
 'gertie':(1,),
 'kids':(26,),
 'et':(25,),
 'keys':(32,),
 'bike':(21,),
 'closet':(42,),
 'finger':(44,),
 'dress':(20,),
 'look':(39,)
}
CREDIT='E.T. the Extra-Terrestrial (1982), Universal Pictures. Still via TMDB.';SHORT='E.T. (1982). Still via TMDB.'
INK=(30,28,34);RD=(204,40,36);OR=(232,120,30);BL=(40,80,170);GN=(40,140,70);YE=(250,214,60);KRAFT=(206,170,120);CARD=(196,160,112);WHITEP=(250,248,240)
S=lambda i:f'et-{i}'
CAST=[dict(n='Elliott',st='elliott',crop=(0.6,0.0,1,0.85),g=1.05,job='You found something in the shed and you are keeping it. Look at the person next to you and feel whatever they feel.'),
 dict(n='Gertie',st='kids',crop=(0.36,0.05,0.66,0.92),g=1.1,job='You are teaching somebody a new word tonight. Pick one guest and keep at it until they say it back.'),
 dict(n='Michael',st='kids',crop=(0.62,0.0,1,0.85),g=1.1,job='You are the oldest and very calm about all this. Say it is not a big deal. Then be the most excited by dessert.'),
 dict(n='E.T.',st='et',crop=(0.02,0.0,0.45,1),g=1.15,job='You are a long way from home. Point at the ceiling now and then. Make the dying flower on the table look better.'),
 dict(n='Keys',st='keys',crop=(0.12,0.0,0.88,1),g=1.0,job='You have been looking for this for a long time. Wear something with a lot of keys. Listen very closely to everyone.'),
 dict(n='The Bike',st='bike',crop=(0.42,0.15,0.88,1),g=1.05,job='You do not need the road. Take one guest the long way to the kitchen and back. Do not stop for anybody in a suit.')]
stock=lambda k:KRAFT
NAME=dict(x=86,y=448,w=520,s=118)
GSTOCK=[WHITEP,(246,240,226)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=330,y=600,w=670,s=116,f='felt',rot=.5,col=[30,28,34]),host=dict(x=330,y=742,w=670,s=96),day=dict(x=330,y=880,w=400,s=96),time=dict(x=790,y=880,w=220,s=96))
def crayon(p,P,col,wd=16,seed=1,closed=False):
    """a waxy crayon line: wobbly, a bit broken, laid down twice"""
    r=np.random.default_rng(seed);P=np.array(P,np.float32)
    if closed:P=np.vstack([P,P[:1]])
    for k in range(2):
        q=P+r.normal(0,wd*.25,P.shape);p.strike(q,col,int(wd*(.8 if k else 1)))
def blob(cx,cy,rx,ry,n=40,wob=.06,seed=1):
    r=np.random.default_rng(seed);a=np.linspace(0,2*np.pi,n,endpoint=False);w=1+wob*r.normal(0,1,n);return [(cx+rx*w[i]*np.cos(t),cy+ry*w[i]*np.sin(t)) for i,t in enumerate(a)]
def door(low):
    p=Page(2480,3508,(246,240,218),111,low);p.CREDIT=CREDIT
    p.block(0,0,2480,420,YE,low=0);p.draw(lambda d:hazard(d,0,0,2480,90,70),INK);p.draw(lambda d:hazard(d,0,330,2480,420,70),INK)
    p.text(1240,290,'QUARANTINE','ArchivoBlack',230,INK,'ms',2300)
    p.bleed(S('keys'),(.0,.05,1,.95),0,420,2480,1380,1.0)
    p.text(1240,2120,'AUTHORISED PERSONNEL ONLY','ArchivoBlack',140,INK,'ms',2300);p.lines([(120,2180,2360,2180)],INK,8)
    for i,t in enumerate(('Suits must be worn past this point.','Do not touch the plants. They may be recovering.','Children are not to leave the house.')):p.text(1240,2330+i*120,t,'Oswald',86,INK,'ms',2200,wt=500)
    p.text(1240,2760,'E.T. TONIGHT, WITH DINNER','ArchivoBlack',120,RD,'ms',2240)
    p.hand(300,3040,'except for dinner. you can come in',font='Schoolbell',size=130,col=p.on(OR),rot=-3,seed=5,w=1900);p.hand(420,3380,'no suits!!',font='Schoolbell',size=170,col=p.on(GN),rot=2,seed=6)
    crayon(p,[(1400,3360),(1700,3300),(2050,3380),(2300,3280)],p.on(BL),14,3);return p.out('door-black' if low else 'door')
def et_drawing(p,cx,cy,k=1.,seed=3):
    """E.T. in crayon, by somebody about six"""
    B=p.on((150,96,60))
    if not p.low:p.draw(lambda d:[d.polygon(blob(cx,cy+260*k,290*k,200*k,seed=seed),fill=255),d.polygon(blob(cx+20*k,cy-390*k,250*k,140*k,seed=seed+3),fill=255),d.polygon([(cx-60*k,cy+80*k),(cx-50*k,cy-280*k),(cx+50*k,cy-280*k),(cx+60*k,cy+80*k)],fill=255)],(196,150,100),.45,3)
    crayon(p,blob(cx,cy+260*k,300*k,210*k,seed=seed),B,20,seed,True)
    crayon(p,[(cx-60*k,cy+80*k),(cx-70*k,cy-120*k),(cx-50*k,cy-280*k)],B,18,seed+1);crayon(p,[(cx+60*k,cy+80*k),(cx+70*k,cy-120*k),(cx+50*k,cy-280*k)],B,18,seed+2)
    crayon(p,blob(cx+20*k,cy-390*k,260*k,150*k,seed=seed+3),B,20,seed+3,True)
    for dx in(-110,120):crayon(p,blob(cx+dx*k,cy-410*k,58*k,50*k,24,.03,seed+4),p.on(BL),14,seed+5,True)
    crayon(p,[(cx-280*k,cy+200*k),(cx-470*k,cy+40*k),(cx-520*k,cy-120*k)],B,18,seed+6);crayon(p,[(cx+290*k,cy+200*k),(cx+420*k,cy),(cx+430*k,cy-260*k)],B,18,seed+7)
    p.draw(lambda d:d.ellipse((cx+400*k,cy-320*k,cx+470*k,cy-250*k),fill=255),p.on(RD),.9,6);crayon(p,blob(cx+435*k,cy-285*k,70*k,70*k,20,.05,seed+8),p.on(RD),10,seed+8,True)
    p.draw(lambda d:d.ellipse((cx-60*k,cy+160*k,cx+60*k,cy+270*k),fill=255),p.on(RD),.7,10)
def show(low):
    p=Page(2480,3508,(252,250,244),113,low);p.CREDIT=CREDIT
    if not low:p.lines([(0,y,2480,y) for y in range(520,3508,104)],(176,204,226),3)
    p.hand(1240,330,'MISSING',font='PermanentMarker',size=360,col=RD,rot=-2,seed=1,a='m',w=2200)
    p.hand(1240,500,'have you seen him?',font='Schoolbell',size=150,col=BL,rot=1,seed=2,a='m',w=2000)
    et_drawing(p,980,1380,1.25,5);p.hand(1720,1040,'his finger',font='Schoolbell',size=90,col=RD,rot=-6,seed=3);crayon(p,[(1700,1070),(1620,1130),(1590,1190)],p.on(RD),8,9)
    p.hand(320,2050,'his heart goes red when he is happy',font='Schoolbell',size=90,col=RD,rot=-2,seed=4,w=1300)
    L=[('NAME:','a long way from home'),('SIZE:','short. neck goes up and down'),('LIKES:','sweets, telly, the fridge, beer (dont tell)'),('SAYS:','"E.T. phone home."'),('LAST SEEN:','in a bike basket. in the sky'),('REWARD:','all my Halloween lollies')]
    for i,(a,b) in enumerate(L):y=2300+i*168;p.hand(180,y,a,font='PermanentMarker',size=96,col=INK,rot=0,seed=10+i);p.hand(780,y,b,font='Schoolbell',size=104,col=p.on((BL,GN,OR,RD,BL,GN)[i]),rot=(-1,1,-.5,.8,-1,.5)[i],seed=20+i,w=1550)
    p.hand(1240,3390,'IF FOUND DO NOT GIVE HIM TO THE MEN IN WHITE SUITS. ring Elliott',font='Schoolbell',size=86,col=RD,rot=-1,seed=30,a='m',w=2200)
    p.photo(S('closet'),(.15,.0,1,1),640,480,1900,1560,5,1.15,border=30,tapes=((0,-1,90),));p.hand(1900,1940,'him hiding (the one in the middle)',font='Schoolbell',size=64,col=INK,rot=4,seed=40,a='m',w=780)
    for x,y,c in((2250,700,YE),(260,820,OR),(2250,2140,GN)):crayon(p,[(x+60*np.cos(a),y+60*np.sin(a)) for a in np.linspace(0,6.3,6)],p.on(c),12,int(x),True)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    zz=[(x,60+(18 if (x//40)%2 else 0)) for x in range(0,CW+40,40)]
    p.draw(lambda d:d.line(zz,fill=255,width=6),(140,104,64));p.lines([(0,130,CW,130)],(160,124,84),3)
    p.text(86,236,'TRICK OR TREAT','LuckiestGuy',72,OR,'ls',560);p.text(86,300,'THIS BAG BELONGS TO','Schoolbell',40,INK,'ls',560)
    p.lines([(86,468,610,468)],INK,4);p.text(86,520,'going as '+c['n'],'Schoolbell',44,RD,'ls',560)
    p.photo(S(c['st']),c['crop'],330,350,900,320,(4,-3.5,3,-4,3.5,-3)[k],c['g'],border=22,tapes=((0,-1,90),))
def back(p,k,c):
    p.text(70,110,"Tonight you're",'Schoolbell',52,INK,'ls');p.text(CW-70,116,c['n'],'LuckiestGuy',70,OR,'rs',640);p.lines([(70,140,CW-70,140)],(140,104,64),4)
    job(p,c,70,182,1040,52,'Schoolbell');p.text(70,505,'Do not tell Mum.','Schoolbell',40,BL,'ls')
PARTS=[('umbrella','Somebody hides in the shed'),('saw blade','A trail of sweets'),('fork','A fridge gets raided'),('coat hanger','Frogs set free'),('torch','A dead flower comes back'),('spelling toy','Somebody learns a new word')]
MIX=[[0,1,2,3,4,5],[3,5,0,4,1,2]]
def icon(p,i,x,y,s=150,col=INK):
    c=(x+s/2,y+s/2)
    if i==0:p.draw(lambda d:[d.pieslice((x,y+10,x+s,y+s*.9),180,360,outline=255,width=7),d.line((c[0],y+s*.5,c[0],y+s),fill=255,width=7),d.arc((c[0]-30,y+s-40,c[0],y+s),0,180,fill=255,width=7)],col)
    elif i==1:p.draw(lambda d:[d.ellipse((x+15,y+15,x+s-15,y+s-15),outline=255,width=7),d.ellipse((c[0]-14,c[1]-14,c[0]+14,c[1]+14),outline=255,width=6)]+[d.line((c[0]+(s/2-15)*np.cos(a),c[1]+(s/2-15)*np.sin(a),c[0]+(s/2)*np.cos(a+.2),c[1]+(s/2)*np.sin(a+.2)),fill=255,width=6) for a in np.linspace(0,6.28,14,endpoint=False)],col)
    elif i==2:p.draw(lambda d:[d.line((c[0],y+60,c[0],y+s),fill=255,width=9)]+[d.line((c[0]+dx,y,c[0]+dx,y+60),fill=255,width=6) for dx in(-24,-8,8,24)]+[d.line((c[0]-24,y+60,c[0]+24,y+60),fill=255,width=7)],col)
    elif i==3:p.draw(lambda d:[d.line((x+5,y+s*.85,x+s-5,y+s*.85,c[0],y+s*.4,x+5,y+s*.85),fill=255,width=7),d.arc((c[0]-20,y+5,c[0]+20,y+45),180,90,fill=255,width=7),d.line((c[0],y+45,c[0],y+s*.4),fill=255,width=7)],col)
    elif i==4:p.draw(lambda d:[d.rectangle((x+20,y+50,x+s-50,y+s-50),outline=255,width=7),d.polygon([(x+s-50,y+40),(x+s-5,y+20),(x+s-5,y+s-20),(x+s-50,y+s-40)],outline=255,width=7)],col)
    else:p.draw(lambda d:[d.rounded_rectangle((x+5,y+20,x+s-5,y+s-10),14,outline=255,width=7),d.rectangle((x+22,y+36,x+s-22,y+64),outline=255,width=5)]+[d.ellipse((x+22+q*26,y+80+r*26,x+38+q*26,y+96+r*26),outline=255,width=3) for q in range(4) for r in range(2)],col)
def finger(p,x,y,r=30):
    p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=6),INK);p.draw(lambda d:[d.line((x+(r+8)*np.cos(a),y+(r+8)*np.sin(a),x+(r+22)*np.cos(a),y+(r+22)*np.sin(a)),fill=255,width=4) for a in np.linspace(0,6.28,8,endpoint=False)],INK)
def card(p,n):
    c1=(RD,BL)[n];m=MIX[n%2]
    p.text(90,210,'Build the phone','LuckiestGuy',150,c1,'ls',1480);p.text(90,300,'He needs six things to call home. You get one for each moment you spot.','Schoolbell',48,INK,'ls',1480)
    p.para(90,350,'Colour the part in when its moment happens. First to colour in all six stands up, points at the ceiling and picks the next film.','Schoolbell',42,1480)
    for j in range(6):
        i=m[j];x=90+j%3*500;y=560+j//3*640;p.box(x,y,x+460,y+600,INK,5,22);icon(p,i,x+155,y+60,150)
        p.text(x+230,y+290,PARTS[i][0].upper(),'LuckiestGuy',52,c1,'ms',420);p.lines([(x+40,y+330,x+420,y+330)],INK,3)
        p.text(x+230,y+400,'you get it when:','Schoolbell',36,INK,'ms');L=wrap(PARTS[j][1],'Schoolbell',46,400)
        for q,l in enumerate(L):p.text(x+230,y+470+q*56,l,'Schoolbell',46,INK,'ms')
    p.text(90,1900,'Last one still building does the dishes. With help.','Schoolbell',48,c1,'ls',1480)
    p.lines([(90,2000,1570,2000)],INK,5)
    for i in(0,1):
        for q in range(5):finger(p,820+q*124,DISH['y'][i]-16,26)
    p.text(90,2320,'HOW MANY FINGERS DOES THE FOOD LIGHT UP?','LuckiestGuy',44,INK,'ls',1480)
IST=['kids','gertie','bike','closet','dress','finger'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.1,1,1),(.0,.0,1,1),(.0,.0,1,1),(.1,.05,.9,1)];IG=[1.1,1.05,1.05,1.15,1.05,1.15]
INT=['bring a torch','bring sweets for the trail','come by bike if you can','bring a flower that needs help','come in costume','come quietly, Mum is home']
def invite(k):
    p=Page(IW,IH,(250,246,236),170+k);p.CREDIT=SHORT
    p.block(0,0,IW,190,RD);p.text(540,128,'PIZZA ORDER','LuckiestGuy',110,p.on(WHITE),'ms',960)
    p.text(80,290,'No. 0'+str(41+k)+'      CASH ON THE DOORSTEP','CourierPrime-Bold',40,INK,'ls',920)
    for y,s in((600,'FOR'),(742,'FROM'),(880,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',50,INK,'ls');p.lines([(310,y+22,1000,y+22)],INK,3)
    p.text(80,450,'ONE LARGE, ONE DINNER, ONE FILM','CourierPrime-Bold',50,RD,'ls',920)
    p.photo(S(IST[k]),ICR[k],880,470,540,1250,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=22,tapes=((0,-1,90),))
    p.text(80,1580,'DELIVER IT TO','CourierPrime-Bold',42,INK,'ls');p.text(80,1680,CAST[k]['n'],'LuckiestGuy',94,OR,'ls',920)
    p.hand(80,1790,INT[k],'Schoolbell',60,BL,.5,k,900);p.text(1000,1880,'if nobody answers, try the shed','CourierPrime-Regular',30,INK,'rs');return p
TABLE=(52,40,60);ORDER='pizza|pie|nugget|chicken'
META={'host':'Elliott, quietly','door':('Door sign: quarantine','Quarantine. Authorised personnel only. Suits must be worn. Crayon underneath: except for dinner. E.T. tonight.'),'show':('A missing notice drawn by a kid','A crayon missing notice for E.T., with his finger, his heart and a photo of him hiding with the toys'),'place':('Trick or treat bag place cards with a secret job','Six trick or treat bags to cut and fold, a photo on the front and a secret job on the back'),'game':('Build the phone','Six parts to colour in, one for each moment spotted, then glowing fingers for the food'),'whole':'The E.T. kit laid out flat: the quarantine door sign, the crayon missing notice, trick or treat bags, the phone building game and a pizza order invite','inside':['A quarantine sign for the door, with crayon','A missing notice, drawn by a kid','A trick or treat bag and a secret job for each guest','A build the phone card each','A pizza order invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
