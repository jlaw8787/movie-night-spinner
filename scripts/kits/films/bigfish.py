"""Big Fish (2003). A son tries to sort fact from fiction in his dying father's tall tales of giants, circuses, witches and a fish nobody could catch.
Showpiece: the circus supper menu. Door: the daffodil field welcome. Place: circus tickets with a storytelling job on the back. Game: fish story, true story or tall tale, the table votes. Invite: a circus admission ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Big Fish (2003)";KEY='big-fish-2003';PRE='bf'
STILLS={
 'edward':(10,),
 'sandra':(3,),
 'older':(18,),
 'amos':(25,),
 'will':(16,),
 'circus':(19,),
 'field':(13,),
 'flowers':(0,)
}
CREDIT="Big Fish (2003), Columbia Pictures. Still via TMDB.";SHORT='Big Fish (2003). Still via TMDB.'
INK=(32,30,24);GOLD=(226,176,28);RED=(184,40,40);GREEN=(52,84,52);CREAM=(248,242,224);DARK=(40,34,26)
S=lambda i:f'bf-{i}'
CAST=[dict(n='Edward',st='edward',crop=(0.2,0.0,0.75,1.0),g=1.05,job='You tell the best stories in town. Tell one about how you got here tonight, and make it bigger than it was.'),
 dict(n='Sandra',st='sandra',crop=(0.25,0.0,0.75,1.0),g=1.05,job='You love flowers and big gestures. Pick the prettiest thing on the table and give it to someone.'),
 dict(n='Edward, Older',st='older',crop=(0.52,0.0,0.98,1.0),g=1.05,job='You have told these stories a hundred times. Correct anyone who tells them wrong.'),
 dict(n='Amos',st='amos',crop=(0.2,0.0,0.8,1.0),g=1.05,job='You run the circus. Announce each course like it is the main act.'),
 dict(n='Will',st='will',crop=(0.0,0.0,0.45,1.0),g=1.05,job='You only want the facts. Ask whoever tells a story if that really happened.'),
 dict(n='The Circus',st='circus',crop=(0.1,0.0,0.9,1.0),g=1.05,job='You are a whole crowd of performers. Start a round of applause for the cook.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(244,236,210)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[32,30,24]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def fish(p,x,y,s=1.):
    """a little fish, for scores"""
    p.draw(lambda d:d.ellipse((x-22*s,y-12*s,x+10*s,y+12*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.polygon([(x+10*s,y),(x+24*s,y-12*s),(x+24*s,y+12*s)],outline=255,width=3),INK,1.)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (244,232,196),6401,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,(252,248,232),10);p.box(120,160,2360,1040,p.on(GOLD,TONER),10,10)
    p.text(1240,440,'WELCOME, STRANGER','Oswald',210,p.on(GREEN,TONER),'ms',2000,wt=600)
    p.text(1240,680,'A TOWN WHERE EVERY STORY IS TRUE. MOSTLY','Oswald',86,p.on(RED,TONER),'ms',2000,wt=600)
    p.text(1240,880,'PLEASE MIND THE DAFFODILS','Oswald',80,INK,'ms',2000,wt=600)
    p.photo(S('field'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(RED,TONER),6,6)
    p.text(1240,2600,'TALL TALES SUPPER','Oswald',120,p.on(RED,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Some fish stories are true.','This dinner is.','Big Fish tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (248,242,224),6403,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,(150,30,30),0)
    p.text(1240,300,'THE CIRCUS SUPPER','Oswald',200,p.on(GOLD,TONER),'ms',2200,wt=600)
    p.text(1240,560,'EVERY DISH BIGGER THAN THE LAST','Oswald',80,p.on(GREEN,TONER),'ms',2200,wt=600)
    p.photo(S('flowers'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('OPENING ACT','Picnic egg sandwiches'),('OPENING ACT','Caramel popcorn'),('OPENING ACT','Boiled peanuts'),('MAIN RING','The big fish, whole and baked'),('MAIN RING','Garlic roast leg of lamb'),('FINALE','Lemon cake'),('FINALE','Cherry cream soda')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',56,p.on(RED,TONER),'ls',460);p.text(780,y,b,'BarlowCondensed-Medium',84,INK,'ls',1420)
        p.lines([(260,y+30,2220,y+30)],(224,214,190),2)
    p.text(1240,2560,'THE FISH WAS THIS BIG. BIGGER, EVEN','Oswald',74,p.on(GREEN,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Ask the cook how the fish was caught. Every answer is different.',font='GochiHand',size=76,col=BIRO,seed=5,a='m',w=2100)
    for i in range(6):fish(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(244,228,180),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'CIRCUS TICKET','Oswald',34,p.on(RED,TONER),'ls',700,wt=600);p.text(CW-70,110,'ROW '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'ADMIT ONE STORYTELLER','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,(150,30,30),0)
    p.text(60,86,'Your part tonight','BarlowCondensed-Bold',50,p.on(GOLD,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'A secret, for now. Tell nobody.','BarlowCondensed-Medium',34,p.on(GREEN,TONER),'ls',1060)
def card(p,n):
    c1=(RED,GREEN)[n];c2=(GREEN,RED)[n]
    p.text(90,240,'Fish story','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'TRUE STORY OR TALL TALE?','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns telling a short story from your life. It can be completely true, or a tall tale you make up on the spot. When you finish, everyone votes true or tall tale at the same time. You score a point for every person you fool. Make the true ones sound unbelievable.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'PEOPLE FOOLED','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Storyteller '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(160,150,130),2)
    p.text(90,1450,'BEST STORY OF THE NIGHT','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'FISH FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(160,150,130),2)
        for q in range(5):fish(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest fooled washes up. The fish says hello.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['edward','sandra','older','amos','will','circus'];ICR=[(.15,0,.8,1),(.2,0,.8,1),(.5,0,1,1),(.15,0,.85,1),(0,0,.5,1),(.05,0,.95,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(248,242,224),6440+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,(150,30,30),0)
    p.text(540,130,'ADMIT ONE','Oswald',96,GOLD,'ms',960,wt=600)
    p.text(80,320,'ROW '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'CIRCUS NIGHT','CourierPrime-Bold',40,RED,'rs',500)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'SHOW','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also in the big top: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREEN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'Big Fish, with dinner. Bring your best story.','BarlowCondensed-Medium',40,RED,'ms',940)
    return p
TABLE=(48,40,28);ORDER="egg sandwiches|caramel popcorn|boiled peanuts|baked fish|leg of lamb|lemon cake|cherry soda"
META={'host':'the ringmaster of a travelling circus','door':('Door sign: welcome, stranger','A storybook town welcome sign with a still of the endless daffodil field from the film. Please mind the daffodils.'),'show':('The circus supper menu','A circus supper menu with the night\'s dishes as opening acts and a big baked fish'),'place':('Circus ticket place cards','Six circus tickets with a photo, and a storytelling part on the back'),'game':('Fish story','Tell a short story from your life, true or made up, and score a point for everyone you fool, then fish for the food'),'whole':'The Big Fish kit laid out flat: a daffodil field door sign, the circus supper menu, circus ticket place cards, a fish story game card and an admit one invite','inside':['A daffodil field welcome sign for the door','The circus supper menu','A circus ticket and a storytelling part for each guest','A fish story card for the table',"An admit one ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
