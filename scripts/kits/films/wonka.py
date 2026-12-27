"""Willy Wonka & the Chocolate Factory (1971). Five tickets, one factory, and a contract nobody read to the end.
Showpiece: the factory contract, with print that keeps shrinking. Door: the gates. Place: golden tickets. Game: word ladders, up and down like the lift. Invite: a chocolate bar wrapper."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Willy Wonka & the Chocolate Factory (1971)';KEY='willy-wonka-the-chocolate-factory-1971';PRE='wonka'
STILLS={
 'wonka':(9,),
 'charlie':(31,),
 'veruca':(29,),
 'oompa':(14,),
 'beds':(28,),
 'ticket':(46,),
 'room':(51,),
 'boat':(11,),
 'sign':(49,),
 'bubbles':(43,),
 'eggs':(34,),
 'glass':(45,),
 'pen':(44,)
}
CREDIT='Willy Wonka (1971), Paramount Pictures. Still via TMDB.';SHORT='Willy Wonka (1971). Still via TMDB.'
INK=(40,26,20);PUR=(92,40,120);GOLD=(196,150,50);BRN=(96,56,30);CREAM=(250,244,228)
S=lambda i:f'wonka-{i}'
CAST=[dict(n='Willy Wonka',st='wonka',crop=(0.12,0.0,0.62,1),g=1.0,job='You own the place and nobody knows what you will do next. Answer one question with a riddle. Walk with a limp, then do a forward roll.'),
 dict(n='Charlie Bucket',st='charlie',crop=(0.1,0.0,0.6,1),g=1.05,job='You are very lucky and very polite. Share your dessert with someone. Thank the host twice.'),
 dict(n='Veruca Salt',st='veruca',crop=(0.5,0.0,0.92,1),g=1.0,job='You want it, and you want it now. Ask for one thing loudly. Stamp your foot when you do not get it.'),
 dict(n='An Oompa Loompa',st='oompa',crop=(0.05,0.1,0.5,1),g=1.0,job='You work very hard. Every time someone at the table misbehaves, give them a short lesson about it.'),
 dict(n='The Grandparents',st='beds',crop=(0.05,0.1,0.75,1),g=1.0,job='You have not left the bed in twenty years. Sit down first and do not get up until the film ends.'),
 dict(n='The Golden Ticket',st='ticket',crop=(0.1,0.0,0.85,1),g=1.0,job='You are very rare. Everyone wants you. Hide one small thing on the table for someone to find.')]
stock=lambda k:CREAM
NAME=dict(x=80,y=430,w=560,s=118)
GSTOCK=[CREAM,(246,240,230)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1150,w=760,s=110,f='felt',rot=-1,col=[92,40,120],a='m'),host=dict(x=330,y=1580,w=670,s=90),day=dict(x=330,y=1700,w=400,s=90),time=dict(x=790,y=1700,w=220,s=90))
def door(low):
    p=Page(2480,3508,CREAM,261,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    p.bleed(S('room'),(.0,.0,1,1),0,0,2480,1450,1.1)
    p.text(1240,1720,'THE GATES OPEN AT SEVEN','AbrilFatface',150,PUR,'ms',2300)
    p.text(1240,1860,'GOLDEN TICKET HOLDERS ONLY. ONE GUEST EACH.','Oswald',72,INK,'ms',2240,500,4)
    for i,t in enumerate(('No chewing gum past this point.','Do not drink from the chocolate river.','Do not touch the fizzy drinks. Really.')):p.text(1240,2100+i*130,t,'IMFell',84,INK,'ms',2240)
    p.lines([(300,2540,2180,2540)],GOLD,6)
    p.text(1240,2700,'WILLY WONKA TONIGHT, WITH DINNER','AbrilFatface',110,BRN,'ms',2240)
    p.hand(1240,3020,'strike that, reverse it. dinner, then the film',size=130,col=p.on(PUR,BIRO),rot=-2,seed=4,a='m',w=2200);return p.out('door-black' if low else 'door')
CL=['This contract is made between the factory and the holder of a golden ticket, who has signed below.',
 'The holder agrees to stay with the group at all times and to touch nothing.',
 'The holder will not chew any gum that has not been fully tested, however good it smells.',
 'The holder will not lean over the chocolate river, drink from it, or fall into it.',
 'The holder will not ask for a golden goose, or any goose at all, or for one now.',
 'The holder will not drink the fizzy lifting drinks, which are still being worked on.',
 'The holder will not get into the television room. There is a reason it is so bright.',
 'The holder accepts that a lift may go sideways, slantways, longways and backways.',
 'Anyone who breaks any part of this contract forfeits the lifetime supply of chocolate.',
 'The factory may change the menu, the tour and the rules without telling anyone at all.',
 'The holder agrees that the factory is not to blame for anything that happens to anyone.',
 'The holder has read all of this, including this line, which nobody ever does.']
def show(low):
    p=Page(2480,3508,(252,248,236),263,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    p.box(150,150,2330,3358,GOLD,6);p.box(176,176,2304,3332,GOLD,2)
    p.text(1240,360,'Contract','PinyonScript',180,PUR,'ms',2000);p.text(1240,460,'FOR THE TOUR OF THE FACTORY. PLEASE READ CAREFULLY.','Oswald',52,INK,'ms',2000,500,4)
    y=620;sz=66
    for i,c in enumerate(CL):
        p.text(260,y,str(i+1)+'.','IMFell',sz,PUR,'ls');p.para(360,y-sz*.8,c,'IMFell',sz,1860,INK,1.18);y+=max(140,int(sz*1.18*len(wrap(c,'IMFell',sz,1860)))+40);sz=max(16,int(sz*.88))
    p.hand(1300,2450,'the print got smaller. did you notice?',size=88,col=BIRO,rot=-2,seed=6,w=950)
    p.photo(S('pen'),(.2,.0,1,1),760,440,720,2760,-3,1.1,border=22,tapes=((0,-1,80),))
    p.text(1250,3000,'SIGNED','Oswald',44,INK,'ls',wt=500);p.lines([(1430,3010,2200,3010)],INK,3)
    p.text(1250,3140,'WITNESS','Oswald',44,INK,'ls',wt=500);p.lines([(1470,3150,2200,3150)],INK,3);p.hand(1500,3130,'an Oompa Loompa',size=80,col=BIRO,rot=-1,seed=8)
    p.stamp('GOOD DAY, SIR!',1760,2700,-5,96,PUR);return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(30,30,CW-30,F-30,(232,196,90),24)
    p.box(30,30,CW-30,F-30,p.on(BRN,TONER),5,24);p.box(54,54,CW-54,F-54,p.on(BRN,TONER),2,18)
    p.photo(S(c['st']),c['crop'],270,300,960,272,(2,-2,1.5,-1.5,2.5,-2)[k],c['g'],border=14)
    p.text(80,140,'GOLDEN TICKET','AbrilFatface',66,BRN,'ls',680);p.text(80,195,'THE LUCKY FINDER OF THIS TICKET IS','IMFell',34,INK,'ls',680)
    p.lines([(80,450,760,450)],BRN,3);p.text(80,505,'ADMITTED TONIGHT AS '+c['n'].upper(),'IMFell',30,INK,'ls',700)
def back(p,k,c):
    p.text(56,110,"Tonight you're",'PinyonScript',66,INK,'ls');p.text(CW-56,118,c['n'],'AbrilFatface',56,PUR,'rs',660);p.lines([(56,150,CW-56,150)],GOLD,5)
    job(p,c,56,206,1070,50,'IMFell');p.text(56,505,'Strike that. Reverse it. Then eat.','IMFell',36,PUR,'ls')
LAD=[('GUM','HAT'),('GOLD','BOAT'),('MILK','MALT'),('NUTS','BEDS'),('CAKE','BALL')]
def card(p,n):
    c1=(PUR,BRN)[n]
    p.text(90,190,'Up and Down','AbrilFatface',130,c1,'ls',1480);p.text(90,260,'FOR TWO OR MORE. PLAY IT OVER DINNER, BEFORE THE FILM','Oswald',38,INK,'ls',1480,500,3)
    p.para(90,320,'Like the lift, these go anywhere. Change one letter at a time to get from the top word to the bottom word, making a real word on every rung. Use as few rungs as you can. Start together. First to finish all five picks the film.','IMFell',42,1480,INK)
    for i,(a,b) in enumerate(LAD):
        x=110+i*300;p.text(x+120,700,a,'AbrilFatface',54,c1,'ms');p.text(x+120,1640,b,'AbrilFatface',54,c1,'ms')
        for r in range(3):y=860+r*230;p.lines([(x+20,y,x+220,y)],INK,3)
        p.lines([(x,720,x,1600),(x+240,720,x+240,1600)],GOLD,4)
        for r in range(5):y=760+r*190;p.lines([(x,y,x+240,y)],(220,200,160),2)
    p.text(90,1780,'Stuck? Real words only, no names. The host decides, and the host is always right.','IMFell',38,INK,'ls',1480)
    p.text(90,1880,'Loser has to say snozzberries, with a straight face.','IMFell',40,c1,'ls',1480)
    p.lines([(90,2010,1570,2010)],GOLD,5)
    for i in(0,1):
        for q in range(5):
            x=830+q*120;y=DISH['y'][i]-16
            for j,(r,col) in enumerate(((34,PUR),(25,(220,80,120)),(16,GOLD),(8,(80,160,200)))):p.draw(lambda d,x=x,y=y,r=r:d.ellipse((x-r,y-r,x+r,y+r),fill=255),col if not p.low else ((0,0,0) if j%2==0 else (255,255,255)))
    p.text(90,2320,'HOW MANY GOBSTOPPERS IS THE FOOD WORTH?','AbrilFatface',46,INK,'ls',1480)
IST=['wonka','boat','room','charlie','bubbles','sign'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.05,1.05,1.05,1.15,1.05]
INT=['wear your best hat','do not fall in the river','dress for a sweet shop','bring your grandad','nothing fizzy, please','bring an appetite, any size']
def invite(k):
    p=Page(IW,IH,(60,30,24),320+k);p.CREDIT=SHORT
    p.block(80,120,IW-80,IH-120,PUR,16)
    p.draw(lambda d:d.polygon([(IW-80,120),(IW-80,300),(IW-260,120)],fill=255),(214,214,220))
    p.text(480,250,'Whipple-Scrumptious','PinyonScript',84,(246,220,140),'ms',700);p.text(500,330,'FUDGEMALLOW DELIGHT, INVITATION FLAVOUR','Oswald',32,(246,220,140),'ms',820,500,3)
    p.photo(S(IST[k]),ICR[k],760,430,540,630,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=16)
    p.block(160,940,920,1240,CREAM,10)
    p.text(540,1010,'ONE BAR. ONE DINNER. ONE FILM. FOR','Oswald',34,INK,'ms',720,500,3)
    p.lines([(220,1170,860,1170)],PUR,3)
    p.text(540,1330,'COMING AS','Oswald',34,(246,220,140),'ms',860,500,4);p.text(540,1430,CAST[k]['n'],'AbrilFatface',70,(246,220,140),'ms',860)
    p.block(160,1520,920,1760,CREAM,10)
    for y,s in((1580,'FROM'),(1700,'WHEN')):p.text(190,y,s,'Oswald',40,INK,'ls',wt=500);p.lines([(330,y+20,890,y+20)],PUR,3)
    p.text(540,1850,INT[k],'IMFell',44,(246,220,140),'ms',820);return p
TABLE=(70,40,30);ORDER='chocolate|fudge|candy|cake|cream|lolly'
META={'host':'the factory owner','door':('Door sign: the gates open at seven','The gates open at seven, golden ticket holders only. No chewing gum past this point. Willy Wonka tonight.'),'show':('The factory contract','A factory tour contract where every clause is printed smaller than the one before, stamped good day, sir'),'place':('Golden ticket place cards with a secret job','Six golden tickets with a photo on the front and a secret job on the back'),'game':('Up and down','Five word ladders, change one letter at a time from GUM to HAT and more, then gobstoppers for the food'),'whole':'The Willy Wonka kit laid out flat: the gates door sign, the shrinking contract, golden ticket place cards, a word ladder game and a chocolate bar wrapper invite','inside':['A gates open sign for the door','The factory contract with shrinking print','A golden ticket and a secret job for each guest','An up and down card for every two guests','A chocolate bar wrapper invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
