"""The Departed (2006). A young cop goes undercover in Boston's Irish mob while the mob's own man rises inside the police. Each side hunts for its rat.
Showpiece: the brown envelope with one word spelled wrong and fixed. Door: the special investigations office. Place: a flip phone. Game: who is the rat, one secret word and one bluffer. Invite: the card that came with the flowers."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Departed (2006)";KEY='the-departed-2006';PRE='dp'
STILLS={'billy':(42,),'colin':(59,),'frank':(8,),'madolyn':(53,),'dignam':(47,),'queenan':(33,),'desk':(72,),'sketch':(51,)
}
CREDIT="The Departed (2006), Warner Bros. Still via TMDB.";SHORT='The Departed (2006). Still via TMDB.'
INK=(22,24,28);NAVY=(28,40,64);GREEN=(34,110,70);MANILA=(226,200,140);DMAN=(170,140,80);CREAM=(246,242,230);RED=(170,30,36);STEEL=(120,130,140)
S=lambda i:f'dp-{i}'
KRAFT=(206,170,112);KD=(150,112,62);SIL=(196,200,206);PLUM=(74,44,120);GOLD=(178,140,60)
stock=lambda k:SIL
NAME=dict(x=640,y=250,w=430,s=100)
FIELDS=dict(guest=dict(x=540,y=1160,w=780,s=122,f='felt',rot=-1,col=[24,24,30],a='m'),host=dict(x=420,y=1430,w=520,s=86,col=[40,30,80]),day=dict(x=420,y=1550,w=300,s=86,col=[40,30,80]),time=dict(x=740,y=1550,w=210,s=86,col=[40,30,80]))
CAST=[dict(n='Billy Costigan',st='billy',f=(.47,.36,.72),job='You are undercover and nervous about it. Keep a straight face all night, and if anyone asks what you do for work, change the subject.'),
 dict(n='Colin Sullivan',st='colin',f=(.6,.4,.78),job='You are the golden boy. Be the most helpful guest at the table, and make sure the host notices every single time.'),
 dict(n='Frank Costello',st='frank',f=(.35,.4,.78),job='You run this neighbourhood. Take the best seat, ask for the biggest helping, and tell one story that starts when you were a boy.'),
 dict(n='Madolyn',st='madolyn',f=(.38,.4,.8),job='You listen for a living. Ask one person a gentle question about their week, and actually listen to the whole answer.'),
 dict(n='Dignam',st='dignam',f=(.54,.25,.5),job='You are rude and proud of it. Give the cook one cheeky compliment, then tell everyone else at the table to keep up.'),
 dict(n='Queenan',st='queenan',f=(.72,.3,.56),job='You are the kind boss. Make sure the quietest person at the table gets the next serving, and thank everyone for coming.')]
GSTOCK=[CREAM,(240,236,222)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def shamrock(p,x,y,s=1.):
    """a shamrock, for scores"""
    for dx,dy in((0,-14),(-13,4),(13,4)):
        if not p.low:p.draw(lambda d,dx=dx,dy=dy:d.ellipse((x+dx*s-12*s,y+dy*s-12*s,x+dx*s+12*s,y+dy*s+12*s),fill=255),GREEN,1.)
        p.draw(lambda d,dx=dx,dy=dy:d.ellipse((x+dx*s-12*s,y+dy*s-12*s,x+dx*s+12*s,y+dy*s+12*s),outline=255,width=3),INK)
    p.lines([(x,y+8*s,x+6*s,y+30*s)],INK,4)
WORDS=['A lobster','A cinema','A police station','A pub','A wedding','A rooftop','A bakery','A boat','A hospital','A football match','A barber shop','A train station']
def card(p,n):
    c1=(NAVY,GREEN)[n];c2=(GREEN,NAVY)[n]
    p.text(90,240,'Who is the rat?','Oswald',130,c1,'ls',1480,wt=600)
    p.text(90,360,'FOR FOUR OR MORE. SLIPS OF PAPER AND A PENCIL','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person deals. They pick a number below in secret, write it on a slip for everyone, but write RAT on one slip. Fold them and hand them out. Go round the table: everyone says one word about the secret thing. The rat has to bluff. Then vote. Catch the rat and the table wins. If the rat survives, or names the thing, the rat picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(WORDS):
        x=110+(i%2)*740;y=860+(i//2)*120
        p.draw(lambda d,x=x,y=y:d.ellipse((x,y-50,x+80,y+30),outline=255,width=4),c1);p.text(x+40,y+12,str(i+1),'Oswald',44,c1,'ms',wt=600)
        p.text(x+110,y+10,t,'BarlowCondensed-Medium',46,INK,'ls',600)
    p.text(90,1690,'SHAMROCKS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):shamrock(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'The rat, caught or not, clears the table.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(24,28,34),4101,low,amt=.2);p.CREDIT=CREDIT
    p.bleed(S('dignam'),(.36,0,.76,1),0,0,2480,3508,1.25)
    lw=p.low;p.low=False
    q=p.C[2020:3300,150:2330];q[:]=q*(.22 if not low else .15)+np.array((206,210,204),np.float32)*(.78 if not low else .85)
    p.box(150,2020,2330,3300,(150,156,156),10)
    D=(24,34,56)
    p.text(1240,2250,'SPECIAL INVESTIGATIONS','Oswald',210,D,'ms',2000,wt=700)
    p.lines([(260,2320,2220,2320)],D,8)
    p.para(1240,2360,['Phones in the bowl. Coats on the hook.','Wipe your feet, not your fingerprints.'],'BarlowCondensed-Bold',112,2000,D,1.2,'m')
    p.text(1240,2880,'ONE OF YOU IS A RAT','Oswald',210,(176,28,34),'ms',1900,wt=700)
    p.text(1240,3040,'The rest of you are hungry. Come in.','BarlowCondensed-Bold',116,D,'ms',2000)
    p.text(1240,3220,'THE DEPARTED TONIGHT, WITH DINNER','Oswald',104,D,'ms',2000,wt=600);p.low=lw
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else KRAFT,4103,low,amt=1.1,tex='Paper006');p.CREDIT=CREDIT
    e=p.on(KD);p.box(70,60,2410,3448,e,6)
    poly(p,[(70,60),(2410,60),(2180,560),(300,560)],(216,182,126),1.,6,e)
    p.cut_dot(1240,450,58,(170,40,40),INK,6);p.cut_dot(1240,740,58,(170,40,40),INK,6);path(p,[(1240,450),(1300,540),(1190,640),(1240,740),(1300,650),(1195,550),(1240,450)],(110,70,40),9)
    p.text(150,900,'INTERNAL. RETURN TO SPECIAL INVESTIGATIONS','CourierPrime-Bold',56,INK,'ls',1500)
    p.hand(1180,1190,'CITIZINS',font='PermanentMarker',size=330,col=FELT,rot=2,seed=4,w=1500,a='m',bold=0);p.strike([(420,1120),(900,1040),(1400,1110),(1930,1030)],FELT,26);p.strike([(440,1060),(1000,1120),(1500,1050),(1910,1100)],FELT,22)
    p.hand(1240,1570,'CITIZENS',font='PermanentMarker',size=380,col=FELT,rot=1,seed=9,w=1800,a='m')
    def crew(q):
        q.text(60,120,'CREW DETAILS','CourierPrime-Bold',84,INK,'ls');q.text(60,180,'FILL IT IN YOURSELF, IN YOUR OWN HAND','CourierPrime-Bold',38,q.on(RED),'ls',1200)
        for i,(a,b) in enumerate((('Billy','cranberry juice, no jokes'),('Colin','lobster. and a view'),('Frank','whatever the table is having'),('Mr French','his own chair, thanks'),('Madolyn','the truth, medium rare'),('Dignam','none of your business'))):
            y=300+i*128;q.lines([(60,y+26,q.W-60,y+26)],(150,150,160),3);q.text(60,y,a,'CourierPrime-Bold',58,INK,'ls',350);q.hand(430,y+2,b,size=94,col=(BIRO,FELT)[i%2],seed=i+2,w=q.W-490)
    p.slip(860,2240,1420,1080,-2.5,(250,248,240),crew,11)
    p.photo(S('desk'),(.18,.1,.98,1),900,560,1840,3075,4,1.35,border=26,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    def note(q):
        q.para(50,60,['who spells it','like that?'],'ReenieBeanie',150,560,BIRO,.95);q.text(50,420,'C.S.','ReenieBeanie',110,BIRO,'ls')
    p.slip(560,3090,600,480,-5,(250,226,110),note,13)
    p.stamp('EVIDENCE',2010,1960,8,150,RED)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(16,16,CW-16,F-16,p.on((130,134,142)),6,60)
    p.block(60,52,560,F-52,(18,20,26),30,1.);p.cut(S(c['st']),face(c['f'],1.24),436,350,310,248,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,1.2)
    p.text(310,462,c['n'],'BarlowCondensed-Bold',42,p.on(WHITE),'ms',440)
    p.draw(lambda d:[d.rectangle((86+i*14,60-i*3,94+i*14,68),fill=255) for i in range(4)],p.on((120,230,150)))
    p.text(640,118,'INCOMING CALL','BarlowCondensed-Bold',50,p.on(NAVY),'ls',430);p.block(610,140,1110,290,WHITE,24,1.);p.box(610,140,1110,290,p.on((130,134,142)),4,24)
    for i in range(3):
        for j in range(3):
            x=640+j*160;y=318+i*62;p.block(x,y,x+126,y+48,(226,230,234),20,1.,3);p.text(x+63,y+25,str(i*3+j+1),'BarlowCondensed-Bold',38,INK,'mm')
    p.text(CW-70,F-24,SHORT,'CourierPrime-Regular',13,INK,'rs')
def back(p,k,c):
    p.block(0,0,CW,F,(238,240,242),0,1.,0);p.block(50,40,1130,140,NAVY,24,1.);p.text(90,112,'New message','BarlowCondensed-Bold',62,p.on(WHITE),'ls',600);p.text(1090,112,c['n'],'BarlowCondensed-Medium',46,p.on(WHITE),'rs',420)
    job(p,c,70,180,1040,58,'BarlowCondensed-Medium',lead=1.24);p.text(70,500,'Delete this. Tell nobody at the table.','BarlowCondensed-Medium',46,p.on(RED),'ls',1040)
def invite(k):
    p=Page(IW,IH,(236,232,240),4140+k,amt=.3);p.CREDIT=SHORT
    p.block(40,40,1040,1880,PLUM,0,1.);p.block(110,110,970,1810,(250,248,242),0,1.)
    for x in(75,1005):
        for y in range(130,1850,66):p.draw(lambda d:star(d,x,y,24,4,.4),GOLD)
    for y in(75,1845):
        for x in range(141,1000,66):p.draw(lambda d:star(d,x,y,24,4,.4),GOLD)
    p.box(120,120,960,1800,GOLD,4)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],1.2),720,600,540,480,0,1.2,border=0)
    p.text(540,900,'Dinner holds a seat','Almendra-Bold',92,PLUM,'ms',780);p.text(540,1000,'for the faithful','Almendra-Bold',92,PLUM,'ms',780)
    p.lines([(150,1200,930,1200)],GOLD,4)
    for y,s in((1430,'Host'),(1550,'When')):p.text(150,y,s,'Almendra-Bold',72,PLUM,'ls');p.lines([(400,y+22,930,y+22)],GOLD,4)
    p.text(540,1310,'Sent with flowers. No name on the van.','Almendra-Regular',50,INK,'ms',780);p.text(540,1690,'The Departed, after dinner','Almendra-Bold',64,PLUM,'ms',780);p.text(540,1760,'Come alone. Bring dessert.','Almendra-Regular',50,INK,'ms',780);return p
TABLE=(28,40,64);ORDER="chowder|soda bread|fish and chips|steak tips|lobster|cream pie|cranberry"
META={'host':'the captain who keeps everyone honest','door':('Door sign: special investigations','Frosted glass lettering over the special investigations office from the film. Phones in the bowl, one of you is a rat.'),'show':('The envelope','The brown envelope with one word spelled wrong and fixed in marker, the crew details inside it, the desk where it was spotted and a sticky note asking who writes like that'),'place':('Flip phone place cards','Six silver flip phones with the photo on the screen as the incoming call, and a secret message on the back'),'game':('Who is the rat?','One secret word on folded slips, one rat who has to bluff, then the table votes, with shamrocks for the food'),'whole':'The Departed kit laid out flat: a special investigations door sign, the envelope, flip phone place cards, a who is the rat game card and a florist card invite','inside':['A special investigations sign for the door','The envelope that gave it all away','A flip phone and a secret message for each guest','A who is the rat card for the table',"The card from the flowers for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
