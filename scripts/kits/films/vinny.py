"""My Cousin Vinny (1992). A Brooklyn mechanic turned lawyer defends his cousin in a small Alabama town, with Mona Lisa's car know-how saving the day.
Showpiece: the tyre mark exhibit, two cars compared in Lisa's pen. Door: court is in session. Place: the can of tuna that started it. Game: guilty or not guilty, a true or made up story and a jury vote. Invite: the diner board with three choices."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="My Cousin Vinny (1992)";KEY='my-cousin-vinny-1992';PRE='mv'
STILLS={'vinny':(9,),'lisa':(8,),'bill':(6,),'table':(2,),'bench':(10,),'stand':(5,),'diner':(3,)
}
CREDIT="My Cousin Vinny (1992), 20th Century Fox. Still via TMDB.";SHORT='My Cousin Vinny (1992). Still via TMDB.'
INK=(26,22,20);WOOD=(110,62,34);RED=(170,32,40);CREAM=(246,240,224);NAVY=(30,44,80);PINK=(214,96,150);GOLD=(196,150,60)
S=lambda i:f'mv-{i}'
MINT=(150,206,178);SEA=(34,116,140);BRASS=(222,182,96);BURG=(92,26,30);SLATE=(38,50,46)
stock=lambda k:(196,226,232)
NAME=dict(x=590,y=330,w=500,s=112)
FIELDS=dict(guest=dict(x=540,y=1100,w=800,s=128,f='felt',rot=-1.4,col=[250,232,150],a='m'),host=dict(x=380,y=1440,w=600,s=90,col=[240,240,232]),day=dict(x=380,y=1565,w=330,s=90,col=[240,240,232]),time=dict(x=750,y=1565,w=230,s=90,col=[240,240,232]))
CAST=[dict(n='Vinny',st='vinny',f=(.41,.36,.68),job='You learn fast on your feet. Every time someone asks a question at the table tonight, answer it like you are in court.'),
 dict(n='Mona Lisa',st='lisa',f=(.46,.44,.86),job='You are the expert witness. Once during dinner, settle an argument at the table with one confident fact.'),
 dict(n='Bill',st='bill',f=(.44,.42,.82),job='You are sure you did nothing wrong. Whenever someone blames you for anything tonight, say you are innocent and smile.'),
 dict(n='Stan',st='table',f=(.13,.34,.5),job='You worry about everything. Check on everyone once tonight: is the food good, is the drink cold, is the chair comfy?'),
 dict(n='Judge Haller',st='bench',f=(.84,.2,.38),job='You run a tidy courtroom. Pick the table rules for tonight and keep order, gently, with a tap of your spoon.'),
 dict(n='The Courtroom',st='bench',f=(.35,.45,.9),job='You have seen it all. At dessert, call the verdict on the best dish of the night and announce it to the table.')]
GSTOCK=[CREAM,(244,236,218)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def gavel(p,x,y,s=1.):
    """a small gavel, for scores"""
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-26*s,y-22*s,x+10*s,y-4*s),4,fill=255),CREAM,1.)
    p.draw(lambda d:d.rounded_rectangle((x-26*s,y-22*s,x+10*s,y-4*s),4,outline=255,width=3),INK)
    p.lines([(x-8*s,y-4*s,x+14*s,y+20*s)],INK,4)
    p.lines([(x-30*s,y+26*s,x+26*s,y+26*s)],INK,3)
IDEA=['A trip you took','A food you once ate','Someone famous you met','A job you once had','Something you broke','A prize you won','A bad haircut','A pet you had','A sport you played','A night you got lost']
def card(p,n):
    c1=(RED,NAVY)[n];c2=(NAVY,RED)[n]
    p.text(90,240,'Guilty or not?','PlayfairSC-Black',120,c1,'ls',1480)
    p.text(90,360,'TAKE TURNS ON THE STAND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'The person on the stand tells a short story about themselves, true or made up. The jury can ask two questions each, then everyone votes: guilty of lying, or not guilty. Fool the jury and score a point for every vote you fooled. Each juror who got it right scores one too.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'NEED A STORY? TRY ONE OF THESE','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(IDEA):
        x=110+(i%2)*740;y=920+(i//2)*95
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'SCORES','Oswald',38,c1,'ls',600,wt=600)
    for r in range(2):
        for i in range(6):p.box(90+i*240,1490+r*95,300+i*240,1565+r*95,INK,3,6)
    p.text(90,1790,'GAVELS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):gavel(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Lowest score does the dishes. Court is adjourned.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,BURG,4201,low,amt=.5,tex='Paper006');p.CREDIT=CREDIT
    p.bleed(S('bench'),(0,0,1,1),0,0,2480,1395,1.1)
    p.block(0,1395,2480,1440,BRASS,0,1.);G=p.on(BRASS)
    p.box(120,1560,2360,3388,G,12);p.box(156,1596,2324,3352,G,4)
    p.text(1240,1860,'COURT IS IN SESSION','PlayfairSC-Black',230,G,'ms',1960)
    p.text(1240,2010,'THE HOUSE v. TWO HUNGRY YUTES','Oswald',104,p.on(WHITE),'ms',1900,wt=600,sp=4)
    p.lines([(300,2090,2180,2090)],G,6)
    for i,t in enumerate(('Stand up when you speak.','Leather jackets are contempt.','Grits take twenty minutes. No exceptions.','Everything that guy just said is delicious.')):
        y=2270+i*190;p.text(330,y,str(i+1),'PlayfairSC-Black',130,G,'ls');p.text(500,y,t,'DMSerifDisplay',118,p.on(CREAM),'ls',1690)
    p.lines([(300,3000,2180,3000)],G,6)
    p.text(1240,3230,'MY COUSIN VINNY TONIGHT, WITH DINNER','PlayfairSC-Black',110,G,'ms',1960)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (246,242,228),4203,low,amt=.5);p.CREDIT=CREDIT
    p.block(0,0,2480,300,NAVY,0,1.);p.text(120,212,'DEFENCE EXHIBIT','Oswald',170,p.on(CREAM),'ls',1500,wt=600);p.text(2360,212,'TYRE MARKS','Oswald',110,p.on(BRASS),'rs',640,wt=600)
    p.block(0,300,2480,1330,(168,166,160),0,1.,0)
    p.block(0,950,2480,1000,(214,210,198),0,1.);p.block(0,1000,2480,1330,(120,146,84),0,1.)
    T=(34,32,32)
    def track(y0):
        L=[(x,y0+ (0 if x<820 else 150*(1-np.cos(min((x-820)/900,1)*np.pi))/2*1.6)) for x in range(-20,2520,20)]
        P=np.array(L);p.draw(lambda d:d.line([tuple(q) for q in P],fill=255,width=74),T,.86,3)
        w=p.on((168,166,160),(250,250,250))
        for o in(-20,0,20):path(p,P+(0,o),(150,148,142) if not low else (250,250,250),5) if not low else None
        p.lines([(x,int(y-34),x+16,int(y+34)) for x,y in L[::2]],(110,108,104),3)
    track(480);track(760)
    p.hand(120,900,'both wheels spinning. same speed. see?',size=112,col=BIRO if low else (250,246,226),seed=2,w=820)
    p.hand(1330,1262,'up over the kerb, still dead even',size=112,col=BIRO if low else (250,246,226),seed=5,w=1080)
    p.block(1490,365,2340,470,CREAM,0,1.);p.text(1915,440,'OUTSIDE THE SAC-O-SUDS','Oswald',62,INK,'ms',800,wt=600)
    X=(1180,1800);p.text(1370,1460,"1964 SKYLARK",'Oswald',64,p.on(RED),'ms',480,wt=600);p.text(2030,1460,"1963 TEMPEST",'Oswald',64,p.on(NAVY),'ms',480,wt=600)
    R=[('Two door convertible',1,1),('Metallic mint green',1,1),('Same size, same weight',1,1),('Both rear wheels pull',0,1),('Rear wheels move on their own',0,1)]
    for i,(t,a,b) in enumerate(R):
        y=1590+i*128;p.lines([(120,y+36,2360,y+36)],(190,182,160),3);p.text(140,y,t,'BarlowCondensed-Bold',78,INK,'ls',900)
        for x,v in((1370,a),(2030,b)):
            if v:p.strike([(x-46,y-34),(x-10,y),(x+60,y-84)],BIRO,15)
            else:p.strike([(x-44,y-76),(x+44,y+4)],RED,15);p.strike([(x+44,y-76),(x-44,y+4)],RED,15)
    p.box(120,1370,2360,2140,INK,6);p.lines([(1060,1370,1060,2140),(1700,1370,1700,2140)],INK,4)
    p.photo(S('stand'),(.0,.0,1,1),1240,700,790,2620,-2,1.12,border=30,tapes=((-.9,-.97,-38),(.9,-.97,38)))
    p.hand(800,3110,'the expert. worked in a garage',size=112,col=BIRO,a='m',seed=4,w=1150)
    p.block(1530,2230,2360,2920,MINT,12,1.);p.text(1945,2350,'FINDING','Oswald',84,INK,'ms',wt=600)
    p.para(1945,2390,['It was not the boys.','It was not their car.','They did take a can','of tuna. By accident.'],'DMSerifDisplay',84,780,INK,1.3,'m')
    p.stamp('NOT GUILTY',1930,3080,-6,160,RED)
    p.text(1240,3360,'The biological clock may stop ticking. Dinner is served.','CourierPrime-Bold',62,INK,'ms',2200)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(0,0,CW,74,SEA,0,1.);p.block(0,F-74,CW,F,SEA,0,1.)
    p.text(40,54,'CHUNK TUNA IN SPRING WATER','ArchivoBlack',42,p.on(WHITE),'ls',800);p.text(CW-40,54,'6 OZ','ArchivoBlack',42,p.on(WHITE),'rs')
    p.text(40,F-22,'NOT PAID FOR. IT WAS AN ACCIDENT','ArchivoBlack',36,p.on(WHITE),'ls',760);p.text(CW-30,F-24,SHORT,'CourierPrime-Regular',14,p.on(WHITE),'rs')
    p.cut_dot(300,F//2,184,WHITE,p.on(SEA),8);p.cut(S(c['st']),face(c['f'],1.),340,340,300,F//2,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,1.14)
    p.draw(lambda d:(d.ellipse((1006,118,1090,168),fill=255),d.polygon([(1012,143),(974,116),(974,170)],fill=255)),p.on(SEA))
    p.text(570,166,'PACKED FOR','ArchivoBlack',44,p.on(SEA),'ls',380);p.lines([(570,352,1110,352)],INK,5);p.text(570,418,c['n'],'BarlowCondensed-Bold',56,INK,'ls',540)
def back(p,k,c):
    p.block(0,0,CW,F,(250,246,232),0,1.,0);p.text(60,116,'Sworn testimony','PlayfairSC-Black',68,p.on(BURG),'ls',660);p.text(1120,116,c['n'],'BarlowCondensed-Bold',46,INK,'rs',380);p.lines([(60,146,1120,146)],p.on(BURG),6);job(p,c,60,188,1060,58,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Sealed by the court. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(SEA),'ls',1060)
def invite(k):
    p=Page(IW,IH,SLATE,4240+k,amt=.7,tex='Paper006');p.CREDIT=SHORT
    W=(238,238,228);p.block(0,0,IW,36,(130,86,48),0,1.);p.block(0,IH-36,IW,IH,(130,86,48),0,1.);p.block(0,0,36,IH,(130,86,48),0,1.);p.block(IW-36,0,IW,IH,(130,86,48),0,1.)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],1.22),500,410,730,330,3,1.14,border=18)
    p.text(90,190,"TODAY'S",'CaveatBrush',110,BRASS,'ls');p.text(90,300,'CHOICES','CaveatBrush',110,BRASS,'ls',330)
    for i,(t,q) in enumerate((('Breakfast',0),('Lunch',0),('Dinner',1))):
        y=660+i*120;p.text(180,y,t,'CaveatBrush',112,W,'ls');p.box(90,y-64,154,y,W,5)
        if q:p.strike([(98,y-40),(122,y-8),(176,y-96)],(250,214,90),14)
    p.hand(610,905,'have the dinner',size=100,col=(250,214,90),w=380,rot=3,seed=3)
    p.lines([(120,1170,960,1170)],W,4);p.text(540,1290,'you are wanted at the table','CaveatBrush',66,W,'ms',860)
    for y,s in((1440,'Host'),(1565,'When')):p.text(90,y,s,'CaveatBrush',84,BRASS,'ls');p.lines([(360,y+24,990,y+24)],W,3)
    p.text(540,1720,'My Cousin Vinny, after dinner','CaveatBrush',78,BRASS,'ms',900);p.text(540,1810,'the grits take twenty minutes','CaveatBrush',60,W,'ms',860);return p
TABLE=(70,40,26);ORDER="grits|fried green tomatoes|biscuits|chicken fried steak|chilli|cobbler|sweet tea"
META={'host':'the judge who keeps order at the table','door':('Door sign: court is in session','Vinny, Lisa and the judge from the film over a burgundy courtroom door with gold house rules. Leather jackets are contempt.'),'show':('The tyre mark exhibit',"Two even tyre marks over the kerb, the two mint green cars compared in Lisa's pen, the expert on the stand and a not guilty stamp"),'place':('Can of tuna place cards','Six tuna labels with the photo in the lid, not paid for, it was an accident, and sworn testimony on the back'),'game':('Guilty or not?','Each player takes the stand with a true or made up story and the jury votes, then gavels for the food'),'whole':'The My Cousin Vinny kit laid out flat: a courtroom door sign, the tyre mark exhibit, can of tuna place cards, a guilty or not game card and a diner board invite','inside':['A court in session sign for the door','The tyre mark exhibit that won the case','A can of tuna and a secret job for each guest','A guilty or not card for the table',"The diner board with three choices for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
