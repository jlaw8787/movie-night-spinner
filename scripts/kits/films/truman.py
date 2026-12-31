"""The Truman Show (1998). An insurance man in a perfect seaside town slowly works out that his whole life is a television show and the town is a giant set.
Showpiece: the control room, eight hidden cameras and tonight's cues. Door: the door in the sky. Place: Sylvia's badge. Game: product placement. Invite: a hidden camera's view of the guest."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Truman Show (1998)";KEY='the-truman-show-1998';PRE='tu'
STILLS={'truman':(14,),'sylvia':(35,),'christof':(11,),'marlon':(46,),'control':(45,),'sky':(5,),'exit':(29,),'wave':(6,),'light':(16,),'street':(17,),'porch':(53,),'rain':(13,),'desk':(19,),'mirror':(18,),'beach':(25,),'pin':(20,)
}
CREDIT="The Truman Show (1998), Paramount Pictures. Still via TMDB.";SHORT='The Truman Show (1998). Still via TMDB.'
INK=(28,32,44);SKY=(70,140,200);PINK=(226,112,128);NAVY=(30,44,80);CREAM=(248,244,234);DARK=(20,28,48)
S=lambda i:f'tu-{i}'
SKY=(120,178,226);PINK=(226,112,128);NAVY=(30,44,80);CREAM=(248,244,234);DARK=(20,24,32);KNIT=(176,40,38);LIVE=(110,240,120);TVRED=(214,38,40)
CAST=[dict(n='Truman',st='truman',f=(.51,.4,.72),job='You are starting to notice odd things. Point out anything at the table that seems too perfect.'),
 dict(n='Sylvia',st='sylvia',f=(.42,.46,.78),job='You want to tell the truth. Whisper one honest opinion about the food to the person next to you.'),
 dict(n='Christof',st='christof',f=(.74,.42,.84),job='You direct everything. Tell people where to sit and when to laugh.'),
 dict(n='Marlon',st='marlon',g=1.7,f=(.3,.4,.74),job='You are everyone\'s best mate. Bring the drinks round and say something reassuring.'),
 dict(n='The Control Room',st='control',g=1.5,f=(.42,.42,.84),job='You watch every move. Report anything interesting that happens at the other end of the table.'),
 dict(n='The Sky',st='sky',f=(.68,.5,.86),job='You are not quite what you seem. Change the topic every time someone gets close to a secret.')]
stock=lambda k:KNIT
NAME=dict(x=640,y=300,w=440,s=112)
FIELDS=dict(guest=dict(x=540,y=1330,w=800,s=120,f='felt',rot=-1,col=[255,255,255],a='m'),host=dict(x=330,y=1500,w=600,s=78,col=[190,250,196]),day=dict(x=330,y=1620,w=340,s=78,col=[190,250,196]),time=dict(x=800,y=1620,w=200,s=78,col=[190,250,196]))
GSTOCK=[CREAM,(236,242,248)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def cam(p,x,y,s=1.):
    """a little camera, for scores"""
    p.draw(lambda d:d.rectangle((x-22*s,y-14*s,x+16*s,y+16*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.ellipse((x-12*s,y-6*s,x+6*s,y+12*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.polygon([(x+16*s,y-4*s),(x+26*s,y-12*s),(x+26*s,y+12*s),(x+16*s,y+6*s)],outline=255,width=2),INK,1.)
def card(p,n):
    c1=(SKY,PINK)[n];c2=(PINK,SKY)[n]
    p.text(90,240,'Product placement','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'SLIP IT IN WITHOUT GETTING CAUGHT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone secretly writes down one everyday product, like toothpaste or a lawnmower, and keeps it hidden. During dinner, slip it into conversation naturally, like it is just chat. If someone calls you out by naming your product, they score. If you get to dessert without being caught, you score two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SECRET PRODUCTS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Cast member '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',360);p.lines([(480,y+10,1000,y+10)],(150,156,166),2)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'CAMERAS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,156,166),2)
        for q in range(5):cam(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points washes up, live on air.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,SKY,5801,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    p.C[:]=p.still(S('exit'),(.42,0,.86,1),2480,3508,1.3,5,.95,True)*(1+p.g*.25)[...,None]
    lw=p.low;p.low=False
    p.block(150,150,1010,470,WHITE,12,1.);p.box(174,174,986,446,TVRED,10,8);p.text(580,410,'EXIT','ArchivoBlack',250,TVRED,'ms',740)
    p.slip(1240,3010,2160,720,-1,(250,248,240),lambda q:(q.para(1080,64,['"Good morning, and in case','I don\'t see ya, good afternoon,','good evening and good night!"'],'DMSerifDisplay',138,1980,NAVY,1.22,'m'),q.text(1080,650,'THE TRUMAN SHOW TONIGHT, WITH DINNER','Oswald',84,TVRED,'ms',1950,wt=600)),7);p.low=lw
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,DARK,5803,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT;G=p.on(LIVE);W=p.on(WHITE)
    p.block(120,120,560,270,TVRED,12,1.);p.text(340,240,'ON AIR','ArchivoBlack',98,p.on(WHITE),'ms',400);p.text(2360,240,'DAY 10,909','ShareTechMono',150,G,'rs');p.text(620,235,'CONTROL ROOM','Oswald',84,W,'ls',700,wt=600,sp=6)
    M=[('porch',(.1,0,.9,.8),'CAM 12','front porch'),('mirror',(.06,.04,.94,.96),'CAM 1','bathroom mirror'),('desk',(.1,0,1,.9),'CAM 87','desk toy'),('street',(.1,0,1,.9),'CAM 204','lapel badge'),('light',(.1,0,.95,.9),'CAM 31','a light fell out of the sky'),('rain',(.1,.05,.9,.95),'CAM 9','rain, one cloud, one man')]
    for i,(s,cr,a,b) in enumerate(M):
        x=120+i%2*1140;y=340+i//2*720;p.bleed(S(s),cr,x,y,1100,619,1.18,credit=True);p.box(x-6,y-6,x+1106,y+625,p.on((70,78,92)),14,20)
        p.text(x+34,y+66,a,'ShareTechMono',56,(130,250,140),'ls');p.draw(lambda d:d.ellipse((x+1040,y+34,x+1070,y+64),fill=255),(255,60,50),1.);p.text(x+4,y+682,b.upper(),'ShareTechMono',44,G,'ls',1080)
    def cues(q):
        q.text(60,130,'CUES FOR TONIGHT','ArchivoBlack',100,NAVY,'ls',1300);q.text(2180,125,'READ TWICE. DO NOT IMPROVISE','CourierPrime-Bold',44,TVRED,'rs',800);q.lines([(60,166,2180,166)],NAVY,6)
        for i,(a,b) in enumerate((('18:00','Cue the sun, going down. Slower than yesterday.'),('18:30','Neighbours wave. Dog waves. Twins push him against the poster.'),('19:00','Guests arrive. Nobody look at the camera in the salt shaker.'),('19:30','Dinner. Hold the packet up, label out, and smile.'),('21:00','The film. If he heads for the boat, start the storm.'))):
            y=258+i*92;q.text(60,y,a,'CourierPrime-Bold',58,TVRED,'ls');q.text(300,y,b,'BarlowCondensed-Medium',68,INK,'ls',1880)
    p.slip(1240,2880,2240,700,-.8,CREAM,cues,9)
    p.hand(1240,3400,'if he asks, the weather is normal',size=140,col=p.on((250,230,120)),seed=4,a='m',w=1900)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:
        for x in range(0,CW,34):p.lines([(x,0,x,F)],(140,26,26),9);p.lines([(x+12,0,x+12,F)],(206,72,64),4)
    R=236;cx,cy=290,F//2
    if not p.low:q=np.zeros((F,CW),np.float32);yy,xx=np.mgrid[0:F,0:CW];p.paint(blur((np.hypot(xx-cx-8,yy-cy-14)<R).astype(np.float32),10),(60,8,8),.6,0,0,False)
    p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255),(250,248,240),1.) if not p.low else None;p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=7),p.on((190,186,176)))
    p.cut(S(c['st']),face(c['f']),396,396,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.08))
    p.block(580,64,1130,F-64,(250,248,240),14,1.);p.text(855,136,"HOW'S IT GOING TO END?",'ArchivoBlack',50,p.on(TVRED),'ms',500);p.lines([(620,332,1090,332)],INK,4)
    p.text(855,398,c['n'].upper(),'Oswald',56,INK,'ms',500,wt=600);p.text(855,452,'Pin this somewhere they can see','BarlowCondensed-Medium',42,INK,'ms',500)
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.text(60,108,'YOUR SCRIPT','ArchivoBlack',76,p.on(NAVY),'ls',700);p.text(1120,108,c['n'],'Oswald',46,INK,'rs',380,wt=600);p.lines([(60,138,1120,138)],p.on(NAVY),6);job(p,c,60,180,1060,62,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Act natural. They are rolling.','Oswald',46,p.on(TVRED),'ls',1060,wt=500)
WHERE=['bathroom mirror','library, back row','the moon','the jetty','behind you','the horizon']
def invite(k):
    p=Page(IW,IH,(8,10,12),5840+k,tex='Paper001',amt=.15);p.CREDIT=SHORT;G=LIVE
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'][:2]+(min(1,CAST[k]['f'][2]*1.25),),1080/1100),0,60,1080,1100,CAST[k].get('g',1.12),credit=False)
    yy,xx=np.mgrid[0:1100,0:1080].astype(np.float32);v=np.clip((np.hypot((xx-540)/540,(yy-550)/550)-.82)/.2,0,1)**1.3;q=p.C[60:1160];q[:]=q*(1-v)[...,None]+np.array([12,10,8],np.float32)*v[...,None]
    p.draw(lambda d:d.ellipse((70,96,110,136),fill=255),(255,50,44),1.);p.text(130,134,'LIVE','ShareTechMono',60,G,'ls');p.text(1010,134,f'CAM {31+k*47}','ShareTechMono',56,G,'rs')
    for x,y,a,b in((60,200,1,1),(1020,200,-1,1),(60,1070,1,-1),(1020,1070,-1,-1)):p.lines([(x,y,x+70*a,y),(x,y,x,y+70*b)],G,5)
    p.text(1050,1148,SHORT,'CourierPrime-Regular',18,(190,190,190),'rs')
    p.text(540,1210,'ALSO IN SHOT: '+CAST[k]['n'].upper(),'ShareTechMono',46,G,'ms',960);p.lines([(120,1366,960,1366)],G,3)
    for y,s in((1500,'HOST'),(1620,'ON AIR')):p.text(90,y,s,'ShareTechMono',50,G,'ls');p.lines([(330,y+18,1000,y+18)],G,3)
    p.text(540,1752,'You are in tonight\'s episode. Dinner, then the film','BarlowCondensed-Medium',54,(255,255,255),'ms',960);p.text(540,1846,'THE TRUMAN SHOW','ArchivoBlack',70,(255,90,80),'ms',900);return p
TABLE=(24,32,52);ORDER="pizza squares|kokoda cups|macaroni bake|fish pie|cocoa pots|lager"
META={'host':'the director up in the moon','door':('Door sign: the door in the sky',"A still of Truman at the door in the painted sky, with an exit sign and his good morning line"),'show':('The control room','Six hidden camera screens from the film on day 10,909, with the cues for tonight on a sheet underneath'),'place':("Sylvia's badge place cards","Six round badges on red wool that ask how it is going to end, with a photo, and a secret script on the back"),'game':('Product placement','Slip a secret everyday product into dinner chat without being caught, then cameras for the food'),'whole':"The Truman Show kit laid out flat: the door in the sky, the control room screens, Sylvia's badge place cards, a product placement game card and a hidden camera invite",'inside':['The door in the sky','The control room and its cues','A badge and a secret script for each guest','A product placement card for the table',"A hidden camera shot for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
