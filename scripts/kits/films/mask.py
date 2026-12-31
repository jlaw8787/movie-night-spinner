"""The Mask (1994). A shy bank clerk puts on an old wooden mask and turns into a wild, green faced trickster who loves a big entrance.
Showpiece: the Coco Bongo club menu. Door: the club's big night sign. Place: bank staff badges with a wild side on the back. Game: big face, pull the most over the top face and the table guesses the feeling. Invite: a club guest list ticket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Mask (1994)";KEY='the-mask-1994';PRE='mk'
STILLS={
 'mask':(6,),
 'stanley':(24,),
 'tina':(14,),
 'charlie':(24,),
 'relic':(27,),
 'dance':(31,)
}
CREDIT="The Mask (1994), New Line Cinema. Still via TMDB.";SHORT='The Mask (1994). Still via TMDB.'
INK=(24,20,20);GREEN=(90,170,40);YELLOW=(244,186,30);PINK=(214,50,120);CREAM=(246,240,226);DARK=(28,18,40)
S=lambda i:f'mk-{i}'
CAST=[dict(n='The Mask',st='mask',crop=(0.3,0.0,0.75,0.85),g=1.05,job='You are loud, fast and full of tricks. Do a big entrance every time you come back to the table.'),
 dict(n='Stanley',st='stanley',crop=(0.55,0.0,1.0,1.0),g=1.05,job='You are kind but a bit shy. Say yes to everything tonight, then look worried about it.'),
 dict(n='Tina',st='tina',crop=(0.15,0.0,0.75,0.75),g=1.05,job='You are the star of the show. Sing one line of any song when dessert arrives.'),
 dict(n='Charlie',st='charlie',crop=(0.0,0.0,0.48,1.0),g=1.05,job='You are the best mate who always has a plan for the weekend. Talk someone into a night out.'),
 dict(n='The Old Mask',st='relic',crop=(0.25,0.05,0.75,0.95),g=1.05,job='You bring out the wild side. Dare one person to do a silly dance move.'),
 dict(n='The Big Number',st='dance',crop=(0.05,0.0,0.75,1.0),g=1.05,job='You love a show. Get the whole table clapping along to something.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[CREAM,(236,240,222)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=640,w=820,s=96,f='felt',rot=-1,col=[24,20,20]),host=dict(x=420,y=1530,w=560,s=70),day=dict(x=420,y=1640,w=300,s=70),time=dict(x=820,y=1640,w=180,s=70))
def hat(p,x,y,s=1.):
    """a little brimmed hat, for scores"""
    p.draw(lambda d:d.ellipse((x-28*s,y+4*s,x+28*s,y+16*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.rounded_rectangle((x-15*s,y-20*s,x+15*s,y+10*s),6*s,outline=255,width=3),INK,1.)
    p.lines([(x-15*s,y+2*s,x+15*s,y+2*s)],INK,4)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (230,222,236),4301,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(120,160,2360,1040,DARK if not p.low else (255,255,255),10);p.box(120,160,2360,1040,p.on(YELLOW,TONER),10,10)
    p.text(1240,460,'COCO BONGO','Oswald',260,p.on(GREEN,TONER),'ms',2000,wt=600)
    p.text(1240,700,'LIVE BAND. DANCING. DINNER','Oswald',96,p.on(YELLOW,TONER),'ms',2000,wt=600)
    p.text(1240,900,'DRESS CODE: AS LOUD AS YOU LIKE','Oswald',80,p.on(PINK,TONER),'ms',2000,wt=600)
    p.photo(S('mask'),(.0,.0,1,1),1700,956,1240,1740,-1.0,1.05,border=24,tapes=((-.9,-1,-24),(.9,-1,24)))
    p.block(240,2420,2240,3260,CREAM,6);p.box(240,2420,2240,3260,p.on(GREEN,TONER),6,6)
    p.text(1240,2600,'BIG NIGHT IN EDGE CITY','Oswald',120,p.on(GREEN,TONER),'ms',1900,wt=600)
    for i,t in enumerate(('Green faces get in free.','Leave your shy side in the car.','The Mask tonight, with dinner.')):p.text(1240,2800+i*140,t,'BarlowCondensed-Medium',92,INK,'ms',1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (240,236,226),4303,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,440,DARK,0)
    p.text(1240,300,'THE CLUB MENU','Oswald',190,p.on(YELLOW,TONER),'ms',2200,wt=600)
    p.text(1240,560,'SERVED BETWEEN SONGS. TABLES BY THE STAGE','Oswald',72,p.on(PINK,TONER),'ms',2200,wt=600)
    p.photo(S('dance'),(.0,0,1,1),1060,600,1240,1060,-2,1.05,border=22,tapes=((0,-1,-4),))
    L=[('OPENING ACT','Coconut shrimp, plantain chips'),('OPENING ACT','Balloon animal cheese crackers'),('OPENING ACT','Green cheese puffs'),('HEADLINER','Griddled cheeseburger'),('HEADLINER',"The dog's favourite steak"),('ENCORE','Bananas Foster'),('LAST CALL','Club cocktail')]
    for i,(a,b) in enumerate(L):
        y=1500+i*140;p.text(260,y,a,'CourierPrime-Bold',50,p.on(GREEN,TONER),'ls',440);p.text(760,y,b,'BarlowCondensed-Medium',84,INK,'ls',1440)
        p.lines([(260,y+30,2220,y+30)],(214,208,200),2)
    p.text(1240,2560,'ALL GUESTS MUST DANCE AT LEAST ONCE','Oswald',74,p.on(PINK,TONER),'ms',2000,wt=600)
    p.hand(1240,2800,'Tip the band. They play anything.',font='GochiHand',size=84,col=BIRO,seed=5,a='m',w=2000)
    for i in range(6):hat(p,560+i*270,3140,2.4)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(220,236,200),0)
    p.block(460,140,CW-60,350,CREAM,6);p.box(460,140,CW-60,350,INK,3,6)
    p.cut(S(c['st']),c['crop'],300,330,230,F//2,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(80,F//2-165,380,F//2+165,INK,5,0)
    p.text(470,110,'EDGE CITY BANK. STAFF','Oswald',34,p.on(GREEN,TONER),'ls',700,wt=600);p.text(CW-70,110,'TELLER '+str(1+k),'CourierPrime-Bold',30,INK,'rs',300)
    p.text(470,410,'SHIFT ENDS: AT DINNER','CourierPrime-Bold',26,INK,'ls',660)
    p.text(470,460,c['n'],'BarlowCondensed-Bold',38,INK,'ls',CW-520)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,DARK,0)
    p.text(60,86,'Your wild side','BarlowCondensed-Bold',50,p.on(GREEN,TONER),'ls',700);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',38,p.on(CREAM,TONER),'rs',400)
    job(p,c,60,215,1060,48,'BarlowCondensed-Medium');p.text(60,505,'Behind the mask. Tell nobody.','BarlowCondensed-Medium',34,p.on(PINK,TONER),'ls',1060)
FEELINGS=['Shocked','In love','Furious','Smug','Terrified','Disgusted','Very sleepy','Over the moon','Confused','Starving']
def card(p,n):
    c1=(GREEN,PINK)[n];c2=(PINK,GREEN)[n]
    p.text(90,240,'Big face','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'THE BIGGER THE FACE, THE BETTER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns. Pick a feeling below in secret. Show it with the biggest, wildest face you can pull, plus your arms if you like, but no words or sounds. The first person to guess the feeling scores a point, and so do you. Nobody gets it in thirty seconds, nobody scores.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'FEELINGS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(FEELINGS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'HATS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(156,150,150),2)
        for q in range(5):hat(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes, with a straight face.','BarlowCondensed-Medium',42,INK,'ls',1480)
IST=['mask','stanley','tina','charlie','relic','dance'];ICR=[(.25,0,.8,.9),(.55,0,1,1),(.1,0,.8,.8),(0,0,.5,1),(.2,0,.8,1),(0,0,.8,1)];IG=[1.05]*6
def invite(k):
    p=Page(IW,IH,(240,236,226),4340+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.block(0,0,IW,200,DARK,0)
    p.text(540,130,'GUEST LIST','Oswald',84,GREEN,'ms',960,wt=600)
    p.text(80,320,'TABLE '+str(1+k),'CourierPrime-Bold',44,INK,'ls',600);p.text(1000,320,'COCO BONGO','CourierPrime-Bold',40,PINK,'rs',400)
    p.text(80,450,'GUEST','CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,575,1000,575)],INK,3)
    p.text(80,720,'SHOW','CourierPrime-Bold',38,INK,'ls',300);p.text(400,720,'Dinner, then a film','BarlowCondensed-Medium',46,INK,'ls',600)
    p.photo(S(IST[k]),ICR[k],700,400,540,1080,(1.,-1.2,.8,-1,1.2,-.8)[k],IG[k],border=12)
    p.text(540,1380,'Also on the list: '+CAST[k]['n'],'BarlowCondensed-Medium',42,GREEN,'ms',940)
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(80,y,s,'CourierPrime-Bold',38,INK,'ls',300);p.lines([(400,y+14,1000,y+14)],INK,3)
    p.text(540,1800,'The Mask, with dinner. Dancing shoes on.','BarlowCondensed-Medium',40,PINK,'ms',940)
    return p
TABLE=(34,24,48);ORDER="coconut shrimp|cheese crackers|cheese puffs|cheeseburger|steak|bananas Foster|club cocktail"
META={'host':'the owner of the Coco Bongo club','door':('Door sign: the Coco Bongo club','A dark nightclub sign for the Coco Bongo with a still of the green faced Mask from the film. Live band, dancing, dinner.'),'show':('The club menu','A nightclub menu served between songs, with the night\'s dishes as acts'),'place':('Bank staff place cards','Six Edge City bank staff badges with a photo, and a wild side on the back'),'game':('Big face','Show a secret feeling with the biggest face you can pull while the table guesses, then hats for the food'),'whole':'The Mask kit laid out flat: a Coco Bongo club door sign, the club menu, bank staff place cards, a big face game card and a guest list invite','inside':['A club sign for the door','The club menu','A bank staff badge and a wild side for each guest','A big face card for the table',"A guest list ticket for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
