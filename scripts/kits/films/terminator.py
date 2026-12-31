"""The Terminator (1984). A machine is sent back to 1984 Los Angeles to find a waitress, and a soldier follows to protect her.
Showpiece: the page torn out of the phone book. Door: Tech Noir. Place: an instant photo. Game: before or after 1984. Invite: a guest check from the diner."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Terminator (1984)";KEY='the-terminator-1984';PRE='tm'
STILLS={'term':(57,),'sarah':(13,),'kyle':(24,),'endo':(11,),'dog':(45,),'city':(53,),'bike':(52,),'car':(39,)
}
CREDIT="The Terminator (1984), Orion Pictures. Still via TMDB.";SHORT='The Terminator (1984). Still via TMDB.'
INK=(18,20,24);NEON=(236,60,120);CYAN=(60,200,220);CREAM=(242,240,236);STEEL=(120,130,140);DARK=(16,18,26)
S=lambda i:f'tm-{i}'
CAST=[dict(n='The Terminator',st='term',f=(.63,.33,.66),job='You never give up. Keep offering seconds to everyone at the table until they finally say yes.'),
 dict(n='Sarah Connor',st='sarah',f=(.53,.4,.76),job='You start the night as a waitress. Take everyone\'s drink order and bring it, with a smile.'),
 dict(n='Kyle Reese',st='kyle',f=(.56,.42,.84),job='You came a long way to be here. Tell the table about the furthest you have ever travelled for a meal.'),
 dict(n='The Endoskeleton',st='endo',f=(.39,.28,.56),job='You are all steel underneath. Talk in a calm robot voice whenever you ask for the salt.'),
 dict(n='The Dog',st='dog',f=(.31,.36,.7),job='You can sense trouble. Bark once, politely, whenever someone tries to skip the washing up.'),
 dict(n='Los Angeles at Night',st='city',f=(.5,.5,1),job='You never sleep. Keep the music playing and the lights low all night.')]
stock=lambda k:(34,40,52)
NAME=dict(x=640,y=300,w=440,s=112)
GSTOCK=[CREAM,(236,236,232)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=300,y=400,w=680,s=112,f='felt',rot=-1,col=[18,20,24]),host=dict(x=300,y=520,w=560,s=80),day=dict(x=300,y=640,w=340,s=80),time=dict(x=780,y=640,w=200,s=80))
def chip(p,x,y,s=1.):
    """a microchip, for scores"""
    p.draw(lambda d:d.rectangle((x-16*s,y-16*s,x+16*s,y+16*s),outline=255,width=3),INK,1.)
    for i in(-8,0,8):
        p.lines([(x+i*s,y-16*s,x+i*s,y-24*s),(x+i*s,y+16*s,x+i*s,y+24*s),(x-16*s,y+i*s,x-24*s,y+i*s),(x+16*s,y+i*s,x+24*s,y+i*s)],INK,2)
def neonline(p,y,col):
    if not p.low:p.block(0,y,2480,y+14,col,0)
GADG=[('The Walkman',0),('The Game Boy',1),('The Rubik\'s Cube',0),('The DVD',1),('The compact disc',0),('The first text message',1),('Pac-Man',0),('The Tamagotchi',1),('Post-it notes',0),('The iPod',1)]
def card(p,n):
    c1=(NEON,CYAN)[n];c2=(CYAN,NEON)[n];c1=p.on(c1,INK) if False else (c1 if not p.low else INK)
    p.text(90,240,'Before or after?','Bevan',120,(200,40,100) if n==0 else (20,130,150),'ls',1480)
    p.text(90,360,'THE MACHINE CAME BACK TO 1984. WHAT HAD ARRIVED YET?','Oswald',40,INK,'ls',1480,wt=600)
    p.para(90,440,'Read each one out. Everyone writes B for before 1984 or A for after, in the boxes. Then check the answers printed upside down at the bottom. One point for each right answer.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(110,700,'NAMES','Oswald',30,INK,'ls',300,wt=600)
    for j in range(4):p.lines([(890+j*140,700,990+j*140,700)],INK,2)
    for i,(t,a) in enumerate(GADG):
        y=760+i*66;p.text(110,y,t,'BarlowCondensed-Medium',44,INK,'ls',800)
        for j in range(4):p.box(900+j*140,y-44,980+j*140,y+6,INK,2,4)
    p.text(90,1450,'TOTALS','Oswald',38,(200,40,100),'ls',600,wt=600)
    for j in range(4):p.box(900+j*140,1400,980+j*140,1460,INK,3,4)
    p.text(90,1790,'MICROCHIPS FOR THE FOOD, OUT OF FIVE','Oswald',36,(20,130,150),'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):chip(p,960+q*120,DISH['y'][i]-6,1.)
    ans='   '.join(t+': '+('after' if a else 'before') for t,a in GADG)
    p.text(800,2160,ans[:len(ans)//2],'BarlowCondensed-Medium',28,(120,120,120),'ms',1500,rot=180)
    p.text(800,2110,ans[len(ans)//2:],'BarlowCondensed-Medium',28,(120,120,120),'ms',1500,rot=180)
def neon(p,x,y,t,font,size,col,w=None):
    if not p.low:
        s=shrink(t,font,size,w) if w else size;W=int(width(t,font,s)+400);H=int(s*2.4);im=Image.new('L',(W,H),0);ImageDraw.Draw(im).text((W/2,H*.68),t,font=ft(font,s),fill=255,anchor='ms');m=np.asarray(im,np.float32)/255
        p.paint(np.clip(blur(m,40)*1.6,0,.7),col,1.,x-W/2,y-H*.68,False)
    p.text(x,y,t,font,size,p.on(tuple(int(v+(255-v)*.4) for v in col)),'ms',w)
def door(low):
    p=Page(2480,3508,(12,14,20),3501,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    neon(p,1240,680,'TECH','VT323',900,NEON,2000);neon(p,1240,1290,'NOIR','VT323',900,NEON,2000)
    p.bleed(S('city'),(0,0,1,1),0,1400,2480,1395,1.12)
    for i,t in enumerate(('Los Angeles, 1984. Cover charge: help with the dishes.','Leather jackets go in the cloakroom. So do sunglasses.')):p.text(1240,2960+i*130,t,'BarlowCondensed-Medium',96,p.on(CREAM),'ms',2200)
    p.text(1240,3330,'THE TERMINATOR TONIGHT, WITH DINNER','Oswald',104,p.on(CYAN),'ms',2200,wt=600,sp=3)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(238,232,206),3503,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    p.text(120,170,'CONNOLLY','Oswald',120,INK,'ls',wt=700);p.text(2360,170,'CONWAY','Oswald',120,INK,'rs',wt=700);p.text(1240,165,'984','Oswald',80,INK,'ms',wt=500);p.lines([(120,215,2360,215)],INK,8)
    A=['Connolly Bros Roofing','Connolly Dennis','Connolly Fay','Connolly Mrs H','Connolly Marcus','Connolly Pat & Jo','Connolly Wm T','Connor A','Connor Betty','Connor Bill & Dot','Connor Curtis','Connor D L','Connor Earl','Connor Frances','Connor Glenn','Connor Hank','Connor Ida','Connor J P','Connor Lou','Connor Marie','Connor Ned','Connor Olive','Connor Peg','Connor Ray','Connor Roy & Sue']
    B=['Connor T','Connor Tammy','Connor Ted','Connor Vi','Connor W W','Connors Al','Connors Beth','Connors Dry Cleaning','Connors Gus','Connors Jean']
    r=np.random.default_rng(84);num=lambda:f'555-{r.integers(1000,9999)}'
    def row(x,y,n,b=False,s=50):
        t=num();p.text(x,y,n,'CourierPrime-Bold' if b else 'CourierPrime-Regular',s,INK,'ls',700);p.text(x+1050,y,t,'CourierPrime-Bold' if b else 'CourierPrime-Regular',s,INK,'rs');e=x+width(n,'CourierPrime-Bold',s)+20;p.lines([(q,y-4,q+5,y-4) for q in np.arange(e,x+1050-width(t,'CourierPrime-Bold',s)-20,20)],INK,4)
    for i,n in enumerate(A):row(120,310+i*70,n)
    for i,n in enumerate(('Connor Sarah Ann','Connor Sarah Louise','Connor Sarah J')):
        y=330+i*150;row(1310,y,n,True,62)
    p.strike([(1300,316),(1700,300),(2370,320)],BIRO,12);p.strike([(1300,466),(1800,452),(2370,472)],BIRO,12)
    p.draw(lambda d:[d.ellipse((1270+j*8,530+j*5,2400-j*6,690-j*7),outline=255,width=9) for j in(0,1)],RED);p.hand(1860,800,'not listed under dinner',size=104,col=RED,seed=4,a='m',w=1000)
    for i,n in enumerate(B):row(1310,900+i*70,n)
    p.box(1290,1606,2380,2060,INK,8);p.text(1835,1740,"BIG JEFF'S",'Bevan',110,INK,'ms',980);p.text(1835,1830,'FAMILY RESTAURANT','Oswald',76,INK,'ms',980,wt=600,sp=3);p.text(1835,1920,'Ask for Sarah. She has had a day.','BarlowCondensed-Medium',64,INK,'ms',980);p.text(1835,2010,'555-1984','CourierPrime-Bold',76,INK,'ms')
    p.photo(S('sarah'),(0,0,1,1),1240,698,790,2560,-2.4,1.1,border=30,tapes=((-.9,-1,-30),(.9,-1,30)))
    p.box(1500,2180,2380,2560,INK,8);p.text(1940,2290,'PAWN SHOP','Bevan',84,INK,'ms',800);p.text(1940,2380,'CLOSED EARLY','Oswald',70,INK,'ms',800,wt=600);p.text(1940,2480,'Rude customer. No refunds.','BarlowCondensed-Medium',60,INK,'ms',800)
    p.photo(S('bike'),(.1,0,.9,.9),760,427,1930,2880,2.2,1.15,border=24,tapes=((0,-1,4),))
    p.hand(1930,3200,'this one. he said he would be back',size=100,seed=8,a='m',w=900)
    p.hand(760,3110,'she makes a good soup',size=124,seed=6,a='m',w=1200);p.text(120,3370,'PAGE TORN OUT AT THE PHONE BOX. PLEASE RETURN IT AFTER DESSERT','CourierPrime-Bold',56,INK,'ls',2240)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    # an instant photo, a bit singed
    p.block(60,20,540,F-20,(246,244,236),10,1.)
    p.cut(S(c['st']),face(c['f']),424,424,300,262,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.1,credit=True);p.lines([(88,50,512,50),(88,50,88,474)],(170,168,160),3)
    p.hand(300,514,'1984',size=50,col=BIRO,seed=k+2,a='m')
    p.block(610,168,1130,352,(246,244,236),8,1.);p.text(610,122,'IF YOU ARE READING THIS','ShareTechMono',46,p.on(CYAN),'ls',520)
    p.text(610,426,c['n'].upper(),'Oswald',60,p.on(WHITE),'ls',520,wt=600);p.text(610,486,'YOU MADE IT TO DINNER','ShareTechMono',42,p.on((255,120,90)),'ls',520)
def back(p,k,c):
    p.block(0,0,CW,F,(246,244,236),0,1.,0);p.text(60,96,'YOUR MISSION','VT323',92,(178,30,40),'ls');p.text(1120,92,c['n'].upper(),'VT323',64,INK,'rs',640);p.lines([(60,122,1120,122)],INK,4)
    job(p,c,60,160,1060,66,'VT323');p.text(60,506,'IT WILL NOT STOP UNTIL YOU ARE FED','VT323',52,(178,30,40),'ls',1060)
def invite(k):
    p=Page(IW,IH,(210,232,206),3540+k,tex='Paper001',amt=.5);p.CREDIT=SHORT;G=(30,100,70)
    p.text(60,150,'GUEST CHECK','Oswald',120,G,'ls',700,wt=700);p.text(1020,150,f'No. 01984{k+1}','CourierPrime-Bold',46,(178,30,40),'rs');p.text(60,240,"BIG JEFF'S FAMILY RESTAURANT",'Oswald',48,G,'ls',900,wt=600,sp=2)
    p.lines([(60,270,1020,270)],G,8)
    for y,s in((400,'FOR'),(520,'HOST'),(640,'DATE')):p.text(60,y,s,'Oswald',46,G,'ls',wt=600);p.lines([(60,y+26,1020,y+26)],G,3)
    p.lines([(60,y,1020,y) for y in range(780,1130,90)],G,3);p.lines([(180,690,180,1080),(860,690,860,1080)],G,4)
    for i,(a,b,c) in enumerate((('1','dinner, the lot','free'),('1','The Terminator','108 min'),('0','robots, please',''))):y=768+i*90;p.hand(100,y,a,size=88,seed=i);p.hand(210,y,b,size=88,seed=i+4,w=620);p.hand(875,y,c,size=72,seed=i+8,w=150)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'][:2]+(min(1,CAST[k]['f'][2]*1.25),),760/500),760,500,540,1400,(1.6,-1.4,1.2,-1.6,1.4,-1.2)[k],1.12,border=20,tapes=((0,-1,4),))
    p.text(540,1750,'SHARING A BOOTH WITH '+c_the(CAST[k]['n']).upper(),'Oswald',46,G,'ms',940,wt=600);p.hand(540,1850,'thank you! Sarah',size=120,col=(178,30,40),seed=3,a='m');return p
c_the=lambda n:n.replace('The ','the ')
TABLE=(20,22,30);ORDER="fries|nachos|cracker stacks|cheeseburger|fried chicken|cherry pie|rum and cola"
META={'host': 'the doorman at Tech Noir', 'door': ('Door sign: Tech Noir', 'The Tech Noir sign in pink neon over a still of Los Angeles at night. The Terminator tonight.'), 'show': ('The phone book page', 'The page torn out of the 1984 phone book, two names crossed out and one circled, with adverts for the diner and a photo of Sarah taped on'), 'place': ('Instant photo place cards', 'Six instant photos, and a mission on the back'), 'game': ('Before or after?', 'Ten gadgets and games: did each arrive before or after 1984? Then microchips for the food'), 'whole': 'The Terminator kit laid out flat: a Tech Noir neon door sign, the phone book page, instant photo place cards, a before or after game card and a guest check from the diner', 'inside': ['A Tech Noir neon sign for the door', 'The page torn from the phone book', 'An instant photo and a secret mission for each guest', 'A before or after card for the table', "A guest check from the diner for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
