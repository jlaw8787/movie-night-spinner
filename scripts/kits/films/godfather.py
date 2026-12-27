"""The Godfather (1972). A wedding, a lot of envelopes, and nobody refuses anybody anything.
Showpiece: Connie's wedding seating plan. Door: leave the gun. Place: wedding envelopes. Game: an offer they can't refuse, sealed bids. Invite: a wedding invitation."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='The Godfather (1972)';KEY='the-godfather-1972';PRE='godfather'
STILLS={
 'vito':(92,),
 'michael':(43,),
 'sonny':(105,),
 'tom':(85,),
 'kay':(45,),
 'apollonia':(99,),
 'wedding':(61,),
 'dance':(96,),
 'study':(3,),
 'car':(26,),
 'paper':(39,),
 'uniform':(12,),
 'garden':(50,)
}
CREDIT='The Godfather (1972), Paramount Pictures. Still via TMDB.';SHORT='The Godfather (1972). Still via TMDB.'
INK=(26,22,20);RD=(140,22,26);GOLD=(166,128,62);CREAM=(246,240,226);DARK=(30,26,24)
S=lambda i:f'godfather-{i}'
CAST=[dict(n='Vito Corleone',st='vito',crop=(0.22,0.0,0.82,1),g=1.05,job='Speak softly. Make everyone come to you. Stroke a cat if there is one. Grant one favour tonight, and say you may ask for one back.'),
 dict(n='Michael Corleone',st='michael',crop=(0.45,0.0,0.95,1),g=1.1,job='Tell everyone you are not like the rest of your family. By dessert, be exactly like the rest of your family.'),
 dict(n='Sonny Corleone',st='sonny',crop=(0.28,0.0,0.8,1),g=1.1,job='Lose your temper at the remote at least once. Answer every question before anyone else can.'),
 dict(n='Tom Hagen',st='tom',crop=(0.4,0.0,0.92,1),g=1.15,job='You are the family lawyer. Read out the rules of any game before it starts. Make one offer on the host\'s behalf.'),
 dict(n='Kay Adams',st='kay',crop=(0.0,0.0,0.55,1),g=1.05,job='You are new to this family. Ask one innocent question about what everyone does for a living.'),
 dict(n='Apollonia',st='apollonia',crop=(0.22,0.0,0.78,1),g=1.05,job='Insist on learning to drive. Practise on whoever is pouring the drinks.')]
stock=lambda k:CREAM
NAME=dict(x=80,y=420,w=560,s=118)
GSTOCK=[CREAM,(242,236,222)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1210,w=820,s=110,f='felt',rot=0,col=[60,40,30],a='m'),host=dict(x=330,y=1580,w=670,s=90),day=dict(x=330,y=1700,w=400,s=90),time=dict(x=790,y=1700,w=220,s=90))
def door(low):
    p=Page(2480,3508,(24,20,18),201,low,tex='Paper006',amt=.3);p.CREDIT=CREDIT;W=p.on((240,232,214),TONER)
    if low:p=Page(2480,3508,(255,255,255),201,low);p.CREDIT=CREDIT;W=TONER
    p.bleed(S('study'),(.0,.0,1,1),0,0,2480,1450,1.15)
    p.text(1240,1820,'"Leave the gun.','PlayfairSC-Black',190,W,'ms',2300)
    p.text(1240,2040,'Take the cannoli."','PlayfairSC-Black',190,p.on(GOLD,TONER),'ms',2300)
    p.text(1240,2200,'CLEMENZA, WHO KNEW WHAT MATTERED','IMFell',64,W,'ms',2200)
    for i,t in enumerate(('The Don is seeing visitors in the study.','Bring a request. Today, nobody is turned away.','Wait to be offered a seat. Do not sit at the head.')):p.text(1240,2440+i*120,t,'IMFell',76,W,'ms',2240)
    p.lines([(500,2860,1980,2860)],p.on(GOLD,TONER),4)
    p.text(1240,3000,'THE GODFATHER TONIGHT, WITH DINNER','PlayfairSC-Black',96,W,'ms',2240)
    p.hand(1240,3270,'kiss the cook, not the ring',size=150,col=p.on((200,60,60),BIRO),rot=-2,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def tab(p,cx,cy,r,no,names,hd=None):
    p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=5),GOLD)
    p.text(cx,cy-14,'TABLE','IMFell',44,INK,'ms');p.text(cx,cy+80,str(no),'PlayfairSC-Black',110,RD,'ms')
    import math
    for i,n in enumerate(names):
        a=-math.pi/2+i*2*math.pi/len(names);x=cx+(r+40)*math.cos(a);y=cy+(r+40)*math.sin(a)+12
        p.text(x,y,n,'IMFell',50,INK,'ls' if math.cos(a)>.3 else 'rs' if math.cos(a)<-.3 else 'ms',520)
    if hd:p.hand(cx,cy+r+130,hd,size=72,col=BIRO,rot=-2,seed=no,w=980,a='m')
def show(low):
    p=Page(2480,3508,CREAM,203,low,folds=(1754,));p.CREDIT=CREDIT
    p.box(110,110,2370,3398,GOLD,5);p.box(140,140,2340,3368,GOLD,2)
    p.text(1240,340,'The Wedding of','PinyonScript',120,INK,'ms',2000)
    p.text(1240,500,'CONSTANZIA CORLEONE & CARLO RIZZI','PlayfairSC-Black',92,RD,'ms',2000)
    p.text(1240,590,'SEATING PLAN. LONG BEACH, SUMMER 1945. THE GARDEN.','IMFell',52,INK,'ms',2000)
    tab(p,640,1060,210,1,['The Don','Mama','Connie','Carlo','Sonny','Fredo','Tom'],'Carlo by the bride. Not by the purse.')
    tab(p,1840,1060,190,2,['Michael','Kay','Johnny','The band'],'Nobody tells Kay any stories.')
    tab(p,640,1900,180,3,['Clemenza','Tessio','Their wives','Paulie'],'Clemenza dances. Paulie fetches the wine.')
    tab(p,1840,1900,150,4,['Luca Brasi'],'Luca sits alone. Practising his speech.')
    p.text(1240,2440,'NOT SEATED','PlayfairSC-Black',64,INK,'ms',2000)
    p.para(320,2520,'The men by the gate writing down number plates. Sonny will have a word.','IMFell',52,1840,INK)
    p.para(320,2650,'The Senator, who sent a gift instead. Tom says thank you, and nothing else.','IMFell',52,1840,INK)
    p.photo(S('wedding'),(.0,.0,1,1),820,460,820,3060,-3,1.05,border=26,tapes=((0,-1,80),))
    p.photo(S('dance'),(.1,.0,.9,1),740,460,1690,3050,2.5,1.1,border=26,tapes=((0,-1,80),))
    p.stamp('NO REQUEST REFUSED',1240,1530,-4,76,RD)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(236,226,204))
    p.lines([(0,0,CW//2,250),(CW//2,250,CW,0)],GOLD,4)
    p.photo(S(c['st']),c['crop'],260,300,980,330,(2,-2,1.5,-1.5,2.5,-2.5)[k],c['g'],border=14)
    p.text(80,330,'FOR THE BRIDE, WITH RESPECT, FROM','IMFell',34,INK,'ls',700)
    p.lines([(80,440,760,440)],INK,3);p.text(80,500,'IN THE GARDEN AS '+c['n'].upper(),'IMFell',30,RD,'ls',700)
    p.draw(lambda d:d.ellipse((CW//2-36,214,CW//2+36,286),fill=255),RD)
def back(p,k,c):
    p.text(56,110,'Tonight you are','PinyonScript',70,INK,'ls');p.text(CW-56,118,c['n'],'PlayfairSC-Black',56,RD,'rs',640);p.lines([(56,150,CW-56,150)],GOLD,4)
    job(p,c,56,206,1070,50,'IMFell');p.text(56,505,'What is said at this table stays at this table.','IMFell',34,GOLD,'ls')
FAV=['Picks the film','Skips the dishes','Gets the last cannoli','Chooses the music','Sits in the good chair','Decides on dessert']
def card(p,n):
    c1=(RD,INK)[n]
    p.text(90,180,'An offer they','PlayfairSC-Black',120,c1,'ls',1480);p.text(90,300,"can't refuse",'PinyonScript',130,c1,'ls',1480)
    p.para(90,370,'Everyone starts with 20 favours. Each round the host reads out a prize. Write a secret offer, then all show at once. Highest offer wins and crosses those favours off. A tie goes to whoever is oldest. Spend nothing and you are thanked politely.','IMFell',40,1480)
    p.text(90,690,'PRIZE','PlayfairSC-Black',38,INK,'ls');p.text(1000,690,'MY OFFER','PlayfairSC-Black',38,INK,'ls');p.text(1300,690,'WON?','PlayfairSC-Black',38,INK,'ls')
    for i,f in enumerate(FAV):
        y=790+i*120;p.text(90,y,f,'IMFell',50,INK,'ls',880);p.box(1000,y-60,1200,y+20,GOLD,3);p.box(1310,y-56,1370,y+4,INK,3)
    p.text(90,1560,'MY 20 FAVOURS. CROSS OFF WHAT YOU SPEND.','PlayfairSC-Black',36,INK,'ls',1480)
    for i in range(20):
        x=90+(i%10)*140;y=1640+(i//10)*120;p.draw(lambda d,x=x,y=y:d.ellipse((x,y,x+90,y+90),outline=255,width=4),GOLD);p.text(x+45,y+62,str(i+1),'IMFell',40,INK,'ms')
    p.text(90,1930,'Most prizes won picks the next film, and the cook is owed a favour.','IMFell',40,c1,'ls',1480)
    p.lines([(90,2010,1570,2010)],GOLD,5)
    for i in(0,1):
        for q in range(5):
            x=830+q*120;y=DISH['y'][i]-18
            p.draw(lambda d,x=x,y=y:[d.ellipse((x-30,y-30,x+30,y+30),fill=255)],(214,120,30) if not p.low else TONER)
            p.draw(lambda d,x=x,y=y:[d.line((x,y-30,x+14,y-46),fill=255,width=6)],(60,110,50) if not p.low else TONER)
    p.text(90,2320,'HOW MANY ORANGES IS THE FOOD WORTH?','PlayfairSC-Black',44,INK,'ls',1480)
IST=['wedding','garden','dance','uniform','car','paper'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.05,.0,.95,1)];IG=[1.05,1.05,1.1,1.05,1.05,1.0]
INT=['dress for a garden wedding','bring an envelope for the cook','dancing is expected','uniforms are welcome','leave the gun at home','bring the cannoli']
def invite(k):
    p=Page(IW,IH,CREAM,260+k);p.CREDIT=SHORT
    p.box(56,56,IW-56,IH-56,GOLD,4);p.box(76,76,IW-76,IH-76,GOLD,2)
    p.text(540,220,'Don Vito Corleone','PinyonScript',92,INK,'ms',900);p.text(540,300,'REQUESTS THE PLEASURE OF YOUR COMPANY','IMFell',36,INK,'ms',900)
    p.photo(S(IST[k]),ICR[k],800,450,540,610,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=20)
    p.text(540,940,'at dinner, and at the film after. On a day like','IMFell',42,INK,'ms',880);p.text(540,994,'this, no request is refused. Within reason.','IMFell',42,INK,'ms',880)
    p.text(540,1100,'THE HONOUR OF','IMFell',38,RD,'ms',860)
    p.lines([(150,1250,930,1250)],GOLD,3)
    p.text(540,1340,'SEATED AS','IMFell',36,INK,'ms',860);p.text(540,1440,CAST[k]['n'],'PlayfairSC-Black',72,RD,'ms',860)
    for y,s in((1580,'FROM'),(1700,'WHEN')):p.text(150,y,s,'IMFell',44,INK,'ls');p.lines([(320,y+20,930,y+20)],GOLD,3)
    p.hand(540,1820,INT[k],'WaitingfortheSunrise',58,PENCIL,.5,k,820,'m');return p
TABLE=(60,40,30);ORDER='cannoli|meatball|sauce|orange|veal|pasta'
META={'host':'the Don','door':('Door sign: leave the gun','Leave the gun, take the cannoli. The Don is seeing visitors in the study. The Godfather tonight.'),'show':("Connie's wedding seating plan","The seating plan for Connie and Carlo's wedding, with notes on who sits where and who is not seated"),'place':('Wedding envelope place cards with a secret job','Six wedding envelopes for the bride, with a photo on the front and a secret job on the back'),'game':("An offer they can't refuse",'Sealed offers for six prizes like the last cannoli, twenty favours each, then oranges for the food'),'whole':'The Godfather kit laid out flat: the leave the gun door sign, the wedding seating plan, envelope place cards, a sealed offers game and a wedding invitation','inside':['A leave the gun sign for the door',"Connie's wedding seating plan",'A wedding envelope and a secret job for each guest',"An offer they can't refuse card for every two guests",'A wedding invitation for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
