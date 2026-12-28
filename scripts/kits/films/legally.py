"""Legally Blonde (2001). Elle Woods, president of Delta Nu, follows the boyfriend who dumped her all the way to Harvard Law School, and turns out to be better at the law than any of them.
Showpiece: Elle's law school application on pink paper, photo clipped on, video essay enclosed. Door: a brass office door plate, Elle Woods, attorney at law. Place: a pink business card. Game: objection, argue a silly case, the judge rules. Invite: a Delta Nu sorority invitation."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Legally Blonde (2001)";KEY='legally-blonde-2001';PRE='lb'
STILLS={
 'elle':(33,),
 'emmett':(16,),
 'couple':(6,),
 'bruiser':(25,),
 'prof':(13,),
 'sisters':(8,),
 'lawn':(23,),
 'bench':(10,),
 'class':(26,),
 'glasses':(32,),
 'robe':(28,),
 'court':(17,)
}
CREDIT="Legally Blonde (2001), Metro-Goldwyn-Mayer and Marc Platt Productions. Still via TMDB.";SHORT='Legally Blonde (2001). Still via TMDB.'
INK=(46,26,40);PINK=(234,96,156);HOT=(214,36,118);BLUSH=(252,228,238);PALE=(255,240,246);CRIM=(150,24,44);GOLD=(200,160,80);WOOD=(110,64,40);BRASS=(208,172,96)
S=lambda i:f'lb-{i}'
CAST=[dict(n='Elle Woods',st='court',ttl='LAW STUDENT, FIRST YEAR',crop=(0.5,0.36,0.94,1.0),g=1.05,job='You got into law school and you would like everyone to know it was not hard. Win one argument tonight with a fact about hair care.'),
 dict(n='Emmett Richmond',st='emmett',ttl='ASSOCIATE',crop=(0.3,0.0,0.86,0.98),g=1.0,job='You believe in the person nobody else believes in. Quietly tell one guest they are doing brilliantly. Wear the same jacket all night.'),
 dict(n='Vivian Kensington',st='couple',ttl='LAW STUDENT, VERY SERIOUS',crop=(0.17,0.28,0.52,0.9),g=1.05,job='You start the night unimpressed by everyone. Raise an eyebrow at one guest\'s outfit. By dessert, be that guest\'s best friend.'),
 dict(n='Warner Huntington III',st='couple',ttl='THE THIRD',crop=(0.52,0.16,0.9,0.86),g=1.05,job='Three generations of your family went to the best schools. Mention your plans for the future often. Say you need someone serious, then regret it.'),
 dict(n='Bruiser Woods',st='bruiser',ttl='CHIEF OF SECURITY',crop=(0.42,0.44,0.66,0.86),g=1.05,job='You are a very small dog in a very nice outfit. Compliment everyone\'s clothes. If voices are raised, hide behind the host.'),
 dict(n='Professor Stromwell',st='prof',ttl='PROFESSOR OF LAW',crop=(0.6,0.0,0.88,0.52),g=1.05,job='You do not suffer the unprepared. Ask one guest a hard question about the menu. If they cannot answer, ask them to leave, then let them stay.')]
stock=lambda k:(250,214,228)
NAME=dict(x=540,y=300,w=560,s=104)
GSTOCK=[PALE,(250,244,236)]
DISH=dict(x=130,y=(536,626),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1248,w=640,s=100,f='felt',rot=-1,col=[214,36,118],a='m'),host=dict(x=330,y=1530,w=560,s=72),day=dict(x=330,y=1640,w=300,s=72),time=dict(x=780,y=1640,w=180,s=72))
def dog(p,x,y,s=1.):
    """a chihuahua's head: big ears, round head, two eyes and a nose"""
    def f(d):
        d.polygon([(x-22*s,y-2*s),(x-36*s,y-30*s),(x-8*s,y-16*s)],fill=255);d.polygon([(x+22*s,y-2*s),(x+36*s,y-30*s),(x+8*s,y-16*s)],fill=255)
        d.ellipse((x-22*s,y-20*s,x+22*s,y+17*s),fill=255);d.ellipse((x-10*s,y+2*s,x+10*s,y+20*s),fill=255)
    if not p.low:p.draw(f,(214,170,110),1.)
    im=Image.new('L',(p.W,p.H),0);f(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5));e=np.clip(cv2.dilate(m,k)-cv2.erode(m,k),0,1);p.paint(blur(e,.7),p.on((90,60,40),TONER),.95)
    p.draw(lambda d:[d.ellipse((x-12*s,y-8*s,x-4*s,y),fill=255),d.ellipse((x+4*s,y-8*s,x+12*s,y),fill=255),d.ellipse((x-4*s,y+8*s,x+4*s,y+14*s),fill=255)],p.on((40,30,30),TONER))
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (250,214,228),1201,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(260,170,2220,1250,WOOD,24,1.)
    else:p.box(260,170,2220,1250,TONER,6,24)
    if not p.low:p.block(340,250,2140,1170,BRASS,10,1.)
    p.box(370,280,2110,1140,p.on((150,116,50),TONER),4,8)
    for x,y in((420,330),(2060,330),(420,1090),(2060,1090)):p.draw(lambda d,x=x,y=y:[d.ellipse((x-18,y-18,x+18,y+18),outline=255,width=5),d.line((x-12,y-12,x+12,y+12),fill=255,width=4)],p.on((130,96,40),TONER))
    D=p.on((60,40,30),TONER)
    p.text(1240,620,'ELLE WOODS','AbrilFatface',250,D,'ms',1600)
    p.text(1240,800,'ATTORNEY AT LAW','Cinzel',110,D,'ms',1600,wt=700,sp=20)
    p.text(1240,1000,'PLEASE KNOCK. CHIHUAHUAS WELCOME','Cinzel',56,D,'ms',1600,wt=700,sp=8)
    p.photo(S('elle'),(.0,.0,1,.94),1800,1012,1240,1980,-1.2,1.05,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Pink is always acceptable.','Objections must be raised before dessert.','The perm rules apply.')):p.text(1240,2740+i*134,t,'AbrilFatface',94,INK,'ms',2100)
    p.text(1240,3380,'LEGALLY BLONDE TONIGHT, WITH DINNER','Cinzel',80,p.on(HOT,TONER),'ms',2200,wt=700,sp=10)
    return p.out('door-black' if low else 'door')
FORM=[('APPLICANT','Elle Woods'),('UNDERGRADUATE','CULA, fashion merchandising'),('GRADE POINT AVERAGE','4.0'),('LSAT SCORE','179'),('ACTIVITIES','President, Delta Nu'),('DEPENDANTS','Bruiser, a chihuahua'),('WHY LAW SCHOOL?','"What, like it\'s hard?"')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (126,30,62),1203,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    def app(q):
        c=q.on(CRIM,TONER)
        q.text(100,170,'Application for Admission','AbrilFatface',104,c,'ls',1500)
        q.text(102,240,'SCHOOL OF LAW. PLEASE PRINT IN INK','Cinzel',40,INK,'ls',1300,wt=700,sp=4)
        q.lines([(100,280,1960,280)],c,5)
        y=400
        for i,(a,b) in enumerate(FORM):
            q.text(100,y,a,'Cinzel',38,INK,'ls',560,wt=700,sp=3);q.lines([(100,y+110,1500 if i<4 else 1960,y+110)],(200,150,170),2)
            q.hand(110,y+96,b,'covered-by-your-grace',90,HOT,seed=70+i,w=1340 if i<4 else 1780,bold=3)
            y+=180
        q.text(100,y+10,'PERSONAL STATEMENT','Cinzel',38,INK,'ls',wt=700,sp=3)
        for i,t in enumerate(('Written essay enclosed','Video essay enclosed')):
            yy=y+90+i*80;q.box(100,yy-46,146,yy,INK,4,4);q.text(180,yy,t,'Nunito',44,INK,'ls',wt=600)
        q.strike([(110,y+164),(124,y+184),(152,y+130)],HOT,9)
        q.hand(1020,y+180,'with a video. obviously.',size=84,col=HOT,seed=81,w=900)
    p.slip(1240,1440,2060,2400,-1.5,PALE,app,1211)
    p.photo(S('glasses'),(.1,.0,.9,1),420,470,1850,640,6,1.05,border=16)
    p.draw(lambda d:[d.rounded_rectangle((1760,330,1810,520),25,outline=255,width=9),d.rounded_rectangle((1773,360,1798,480),12,outline=255,width=7)],p.on((150,150,160),TONER))
    p.stamp('ADMITTED',1700,2380,-8,150,p.on(HOT,TONER),'Cinzel',700)
    p.photo(S('bench'),(.0,.0,1,1),900,540,700,3000,-3,1.05,border=16,tapes=((0,-1,90),))
    p.photo(S('lawn'),(.0,.0,1,1),900,540,1780,3020,3,1.05,border=16,tapes=((0,-1,86),))
    p.hand(700,3380,'the one who believed in her.',size=66,col=p.on((255,232,240),TONER),seed=7,a='m',w=1000)
    p.hand(1780,3400,'studying, her way.',size=66,col=p.on((255,232,240),TONER),seed=8,a='m',w=900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,p.on(GOLD,TONER),3,26);p.box(44,44,CW-44,F-44,p.on(GOLD,TONER),2,20)
    p.cut(S(c['st']),c['crop'],300,300,270,272,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((116,118,424,426),outline=255,width=7),p.on(HOT,TONER))
    p.text(270,488,'\u0394N','AbrilFatface',40,p.on(HOT,TONER),'ms',200)
    p.text(540,150,c['ttl'],'Cinzel',32,p.on(HOT,TONER),'ls',580,wt=700,sp=3)
    p.lines([(540,330,CW-80,330)],INK,3)
    p.text(540,394,c['n'].upper(),'Cinzel',34,INK,'ls',580,wt=700,sp=2)
    p.text(540,450,'Harvard Law School, Cambridge','AbrilFatface',32,INK,'ls',580)
def back(p,k,c):
    p.text(60,130,'Confidential, between us','AbrilFatface',62,p.on(HOT,TONER),'ls',760);p.text(CW-60,126,'\u0394N','AbrilFatface',46,p.on(CRIM,TONER),'rs')
    p.lines([(60,160,CW-60,160)],INK,3)
    job(p,c,60,236,1060,46,'DMSerifDisplay')
    p.text(60,505,'Your secret is protected. Even from the court.','AbrilFatface',34,p.on(HOT,TONER),'ls',1060)
CASES=[['Pink goes with everything','Dogs belong at the dinner table','Socks with sandals are fine','Cereal is a soup','Breakfast for dinner is the best dinner','The window seat is the best seat'],['A hot dog is a sandwich','Dessert should come first','Everyone needs a signature colour','Pineapple belongs on pizza','Cats are better than dogs','Christmas songs in November are fine']]
def gavel(p,x,y,col):
    p.draw(lambda d:[d.polygon([(x-60,y-30),(x+10,y-90),(x+40,y-60),(x-30,y)],fill=255),d.line((x-12,y-45,x+60,y+30),fill=255,width=14),d.rounded_rectangle((x-70,y+40,x+50,y+64),8,fill=255)],col)
def card(p,n):
    c1=(HOT,CRIM)[n];c2=(CRIM,HOT)[n]
    p.text(90,240,'Objection!','AbrilFatface',180,c1,'ls',1100);gavel(p,1420,170,p.on(c2,TONER))
    p.text(92,320,'ARGUE A CASE, OBJECT ONCE, THE JUDGE RULES. FOR THREE OR MORE','Cinzel',36,INK,'ls',1480,wt=700,sp=2)
    if not p.low:p.block(90,380,1570,680,BLUSH,18,1.)
    else:p.box(90,380,1570,680,TONER,4,18)
    p.text(130,450,'CHIHUAHUAS FOR THE FOOD, OUT OF FIVE','Cinzel',32,c2,'ls',900,wt=700,sp=3)
    for i in(0,1):
        for q in range(5):dog(p,1130+q*82,DISH['y'][i]-14,1.15)
    p.para(90,760,'Take turns being the judge. The judge reads a case. The two players on the judge\'s left argue, one for and one against, half a minute each. Each may shout objection once, with a reason. The judge says sustained or overruled, then rules. Tick ARGUED when you argue a case, and WON when the judge rules your way.','Nunito',44,1480,INK,1.32,wt=500)
    y=1180
    p.text(90,y,'THE CASE','Cinzel',34,c1,'ls',wt=700,sp=4);p.text(1270,y,'ARGUED','Cinzel',30,c1,'ms',wt=700,sp=3);p.text(1450,y,'WON','Cinzel',30,c1,'ms',wt=700,sp=3)
    p.lines([(90,y+22,1570,y+22)],INK,4)
    for r,t in enumerate(CASES[n]):
        yy=y+120+r*130;p.text(90,yy,f'No. {r+1}','Cinzel',36,c2,'ls',wt=700);p.text(250,yy,t,'Nunito',46,INK,'ls',900,wt=600)
        p.box(1230,yy-58,1310,yy+16,INK,3,8);p.box(1410,yy-58,1490,yy+16,INK,3,8)
        p.lines([(90,yy+44,1570,yy+44)],(220,190,200),2)
    yy=y+120+6*130+30
    p.text(1180,yy,'CASES WON','Cinzel',38,c1,'rs',wt=700,sp=3);p.box(1230,yy-62,1490,yy+20,INK,5,8)
    p.text(830,2290,'Most cases won picks the film. The rest owe the winner a manicure.','Nunito',40,c2,'ms',1480,wt=600)
IST=['sisters','lawn','bruiser','couple','class','robe'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.1,.0,1,1),(.0,.0,1,1),(.3,.0,1,1)];IG=[1.05,1.05,1.05,1.05,1.05,1.1]
INT=['pink is encouraged','bring a dog if you have one','no studying at the table','hair appointments before six','dress code: serious, or pink','manicures from five']
def invite(k):
    p=Page(IW,IH,(240,170,198),1240+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    def sc(d,x0,y0,x1,y1,r=26):
        d.rectangle((x0,y0,x1,y1),fill=255)
        for x in np.arange(x0,x1+1,2*r):d.ellipse((x-r,y0-r,x+r,y0+r),fill=255);d.ellipse((x-r,y1-r,x+r,y1+r),fill=255)
        for y in np.arange(y0,y1+1,2*r):d.ellipse((x0-r,y-r,x0+r,y+r),fill=255);d.ellipse((x1-r,y-r,x1+r,y+r),fill=255)
    p.draw(lambda d:sc(d,110,110,970,1810),PALE,1.)
    p.box(150,150,930,1770,p.on(HOT,TONER),3,10)
    p.text(540,300,'\u0394N','AbrilFatface',120,HOT,'ms',400)
    p.text(540,380,'THE SISTERS OF DELTA NU','Cinzel',36,INK,'ms',760,wt=700,sp=6)
    p.text(540,460,'request the pleasure of your company','PinyonScript',62,INK,'ms',740)
    p.photo(S(IST[k]),ICR[k],600,338,540,700,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,980,'for dinner and a film','PinyonScript',66,INK,'ms',740)
    p.text(540,1050,'Pink, or something like it, is expected.','Nunito',36,INK,'ms',740,wt=600)
    p.lines([(250,1270,830,1270)],p.on(HOT,TONER),2)
    p.text(540,1340,'PLEDGING AS '+CAST[k]['n'].upper(),'Cinzel',32,HOT,'ms',740,wt=700,sp=3)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(200,y,s,'Cinzel',30,INK,'ls',140,wt=700);p.lines([(320,y+16,880,y+16)],INK,2)
    p.hand(540,1740,INT[k],'WaitingfortheSunrise',46,PENCIL,.5,k,680,'m')
    return p
TABLE=(150,60,96);ORDER='break up penne|pink lemonade cupcakes|strawberries|popcorn|pink lemonade|chowder'
META={'host':'the president of Delta Nu','door':('Door sign: Elle Woods, attorney at law','A brass office door plate on wood: Elle Woods, attorney at law, please knock, chihuahuas welcome. Pink is always acceptable, objections before dessert, the perm rules apply. Legally Blonde tonight.'),'show':('Elle\'s law school application','The application for admission on pink paper, filled in with a pink pen: CULA, fashion merchandising, a 4.0, an LSAT of 179, president of Delta Nu, a video essay enclosed, a photo clipped on and a pink admitted stamp'),'place':('Pink business card place cards with a secret job','Six pink business cards with a gold edge and a round photo, a title for every guest, and the secret job on the back'),'game':('Objection!','Take turns as the judge, argue silly cases for and against, object once each, sustained or overruled, with chihuahuas for the food at the top'),'whole':'The Legally Blonde kit laid out flat: the attorney at law door plate, Elle\'s pink application, pink business cards, an objection card and a Delta Nu invitation','inside':['An attorney at law door plate','Elle\'s pink law school application','A pink business card and a secret job for each guest','An objection card for every two guests','A Delta Nu invitation for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
