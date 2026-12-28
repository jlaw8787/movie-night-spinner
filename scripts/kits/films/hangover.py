"""The Hangover (2009). Three friends wake up in a wrecked Las Vegas villa with a tiger, a chicken and a baby, no memory of the night and no sign of the groom.
Showpiece: the morning after checklist on the hotel notepad, with the valet ticket. Door: the private villa sign. Place: a hotel wristband. Game: twenty-one against the house, with one dice. Invite: a wedding chapel card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Hangover (2009)";KEY='the-hangover-2009';PRE='ho'
STILLS={
 'roof':(15,),
 'lobby':(22,),
 'jade':(25,),
 'lift':(21,),
 'parking':(10,),
 'desert':(13,),
 'camera':(19,)
}
CREDIT="The Hangover (2009), Warner Bros. Still via TMDB.";SHORT='The Hangover (2009). Still via TMDB.'
INK=(28,24,22);GOLD=(206,166,72);DGOLD=(150,112,40);BLACK=(26,24,26);RED=(178,34,44);CREAM=(250,244,230);SAND=(232,214,182);PINK=(226,112,132);LILAC=(150,146,204);GREEN=(30,96,66)
BAND=[(236,196,92),(232,120,120),(110,190,186),(176,150,214),(240,160,90),(170,206,110)]
S=lambda i:f'ho-{i}'
CAST=[dict(n='Phil',st='lobby',crop=(0.37,0.0,0.57,0.356),g=1.25,job='You are in charge, whether anyone asked or not. Tell the table everything is under control. Make a phone call you do not want to make.'),
 dict(n='Stu',st='roof',crop=(0.27,0.1,0.43,0.384),g=1.1,job='You are a dentist and you are very calm, until you are not. Check that everyone at the table has all their teeth. Then check yours.'),
 dict(n='Alan',st='lobby',crop=(0.7,0.12,1.0,0.65),g=1.25,job='You are new to the group and thrilled to be here. Make a toast that goes on a little too long. Look after the baby.'),
 dict(n='Doug',st='roof',crop=(0.53,0.17,0.69,0.454),g=1.1,job='You are the groom and you have gone missing. Leave the table quietly at some point. When you come back, act as if you never left.'),
 dict(n='Jade',st='jade',crop=(0.06,0.0,0.53,0.84),g=1.0,job='You got married last night, and you are very happy about it. Show everyone your ring. Call one guest at the table your husband.'),
 dict(n='Baby Carlos',st='lift',crop=(0.1,0.58,0.3,0.98),g=1.5,job='You were found in a closet and you have no idea why. Say nothing all night. Wear sunglasses if you can find some.')]
stock=lambda k:CREAM
NAME=dict(x=470,y=318,w=480,s=96)
GSTOCK=[CREAM,(244,242,234)]
DISH=dict(x=150,y=(2205,2295),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1220,w=640,s=104,f='felt',rot=-1,col=[178,34,44],a='m'),host=dict(x=360,y=1440,w=520,s=76),day=dict(x=360,y=1550,w=330,s=76),time=dict(x=790,y=1550,w=190,s=76))
def tiger(p,x,y,r,col,w=4):
    """a tiger's face, outline only, for scores"""
    p.draw(lambda d:[d.ellipse((x-r,y-r*.9,x+r,y+r*.9),outline=255,width=w),d.ellipse((x-r*.95,y-r*1.05,x-r*.45,y-r*.55),outline=255,width=w),d.ellipse((x+r*.45,y-r*1.05,x+r*.95,y-r*.55),outline=255,width=w),
        d.line((x,y-r*.85,x,y-r*.45),fill=255,width=w),d.line((x-r*.3,y-r*.8,x-r*.22,y-r*.45),fill=255,width=w),d.line((x+r*.3,y-r*.8,x+r*.22,y-r*.45),fill=255,width=w),
        d.line((x-r,y,x-r*.6,y+r*.05),fill=255,width=w),d.line((x+r,y,x+r*.6,y+r*.05),fill=255,width=w),
        d.ellipse((x-r*.42,y-r*.22,x-r*.24,y-r*.04),fill=255),d.ellipse((x+r*.24,y-r*.22,x+r*.42,y-r*.04),fill=255),d.polygon([(x-r*.14,y+r*.22),(x+r*.14,y+r*.22),(x,y+r*.38)],fill=255)],col)
def heart(d,x,y,s):
    d.ellipse((x-s,y-s*.7,x,y+s*.3),fill=255);d.ellipse((x,y-s*.7,x+s,y+s*.3),fill=255);d.polygon([(x-s*.97,y-s*.05),(x+s*.97,y-s*.05),(x,y+s*1.05)],fill=255)
def door(low):
    p=Page(2480,3508,BLACK,1501,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    G=p.on(GOLD,TONER)
    p.box(110,110,2370,3398,G,10,8);p.box(150,150,2330,3358,G,3,6)
    for cx,cy in((150,150),(2330,150),(150,3358),(2330,3358)):p.draw(lambda d,cx=cx,cy=cy:d.polygon([(cx,cy-40),(cx+40,cy),(cx,cy+40),(cx-40,cy)],fill=255),G)
    p.text(1240,560,'PRIVATE VILLA','Limelight',250,G,'ms',2000)
    p.text(1240,700,'PENTHOUSE LEVEL. GUESTS OF THE GROOM ONLY','BarlowCondensed-Bold',80,p.on(CREAM,TONER),'ms',2000,sp=3)
    p.photo(S('parking'),(.0,.0,1,1),1840,1035,1240,1400,-1.2,1.0,border=24,tapes=((-.9,-1,-28),(.9,-1,28)))
    R=['Count the guests. Then count them again.','Any tigers go back to their owner.','Check the closet before you leave.','Keep your teeth. All of them.']
    for i,t in enumerate(R):p.text(1240,2210+i*150,t,'DMSerifDisplay',96,p.on(CREAM,TONER),'ms',2000)
    p.lines([(700,2880,1780,2880)],G,4)
    p.text(1240,3060,'THE HANGOVER TONIGHT, WITH DINNER','Limelight',100,G,'ms',2000)
    p.text(1240,3200,'Housekeeping will not be coming in.','DMSerifDisplay',64,p.on(GOLD,TONER),'ms',2000)
    return p.out('door-black' if low else 'door')
CHECK=[('Find Doug.',False,RED),('Tiger in the bathroom. Not ours.',True,BIRO),('Chicken. Also not ours.',True,BIRO),('Baby in the closet. Name: Carlos.',True,BIRO),('Stu\'s tooth. Gone.',False,BIRO),('Our car? The valet brought a police car.',True,BIRO),('Grandma\'s ring is gone. Married??',True,BIRO),('Mattresses on the statue outside. Not us?',False,BIRO),('The camera. Check the car.',False,BIRO)]
def show(low):
    p=Page(2480,3508,(180,150,110),1503,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def pad(q):
        if not q.low:q.block(0,0,1900,230,BLACK,0)
        q.box(0,0,1900,230,q.on(GOLD,TONER),0)
        q.text(950,130,'THE VILLA','Limelight',96,q.on(GOLD,TONER),'ms',1700);q.text(950,195,'IN-ROOM NOTES. PLEASE ASK THE FRONT DESK FOR ANYTHING','BarlowCondensed-Medium',40,q.on(CREAM,TONER),'ms',1700,sp=2)
        q.lines([(80,y,1820,y) for y in range(430,2380,150)],q.on((210,200,180),(220,220,220)),2)
        q.hand(110,360,'the morning after. CHECKLIST','PermanentMarker',92,INK,-1,1,1700)
        for i,(t,done,c) in enumerate(CHECK):
            y=550+i*150;q.box(110,y-66,176,y,INK,4,4)
            if done:q.strike([(118,y-36),(140,y-8),(174,y-78)],BIRO,9)
            q.hand(220,y-6,t,'ReenieBeanie',92,c,(-.6,.4,-.3,.5,-.4,.3,-.5,.4,-.2)[i],10+i,1600)
        q.draw(lambda d:d.ellipse((190,550-120,640,550+30),outline=255,width=7),q.on(RED,TONER))
        q.hand(680,520,'!!!','PermanentMarker',90,RED,-4,30,200)
        y=550+9*150+40
        q.hand(110,y,'Wedding is very soon. Do NOT tell Tracy yet.','ReenieBeanie',88,RED,-1,40,1700)
        q.hand(1100,y+160,'P.S. check the roof','NothingYouCouldDo',70,PENCIL,-3,41,700)
    p.slip(1150,1420,1900,2560,-1.5,(252,250,242),pad,51)
    def valet(q):
        if not q.low:q.block(0,0,700,120,RED,0)
        q.text(350,85,'VALET','Limelight',70,q.on(CREAM,TONER),'ms',640)
        q.text(40,200,'TICKET No. 0417','CourierPrime-Bold',40,INK,'ls',620)
        q.text(40,280,'VEHICLE:','CourierPrime-Regular',36,INK,'ls',300);q.hand(240,284,'police cruiser','ReenieBeanie',70,BIRO,-1,3,440)
        q.text(40,360,'COLOUR:','CourierPrime-Regular',36,INK,'ls',300);q.hand(240,364,'black and white','ReenieBeanie',70,BIRO,-1,4,440)
        q.text(40,440,'DAMAGE:','CourierPrime-Regular',36,INK,'ls',300);q.hand(240,444,'please do not ask','ReenieBeanie',70,BIRO,-1,5,440)
        q.lines([(0,500,700,500)],INK,3);q.lines([(x,530,x,600) for x in range(40,660,14)],INK,4)
    p.slip(2000,2860,700,640,6,(246,240,222),valet,53)
    p.photo(S('desert'),(.0,.0,1,1),760,428,560,2950,-4,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('camera'),(.0,.0,1,1),760,428,1220,3220,3,1.6,border=14,tapes=((-.8,-1,70),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    b=BAND[k]
    p.box(40,40,CW-40,F-40,p.on(DGOLD,TONER),3,8)
    if not p.low:p.block(330,200,1140,360,b,14)
    else:p.box(330,200,1140,360,TONER,4,14)
    if not p.low:p.block(60,100,430,470,b,26)
    else:p.box(60,100,430,470,TONER,4,26)
    p.photo(S(c['st']),c['crop'],270,270,245,285,0,c['g'],border=8,credit=False)
    p.block(450,228,1010,334,(252,250,244),6)
    for x in(1050,1095):
        p.draw(lambda d,x=x:d.ellipse((x-20,260,x+20,300),fill=255),p.on((200,200,206),TONER))
        p.draw(lambda d,x=x:d.ellipse((x-20,260,x+20,300),outline=255,width=3),p.on((110,110,116),TONER))
    p.text(470,425,c['n'].upper()+'. VILLA GUEST','Limelight',40,RED,'ls',620)
    p.text(470,478,'Valid one night only. Do not remove.','BarlowCondensed-Medium',32,INK,'ls',620)
def back(p,k,c):
    p.text(60,118,'What you did last night','Limelight',50,RED,'ls',720);p.text(CW-60,115,c['n'],'BarlowCondensed-Bold',40,DGOLD,'rs',300)
    p.lines([(60,150,CW-60,150)],INK,4)
    job(p,c,60,228,1060,48,'DMSerifDisplay');p.text(60,505,'Keep it to yourself. What happens here stays here.','DMSerifDisplay',32,DGOLD,'ls',1060)
def card(p,n):
    c1=(RED,GREEN)[n]
    p.text(80,440,'21','Limelight',440,c1,'ls',600);p.text(560,265,'AGAINST','Limelight',120,INK,'ls',1000);p.text(560,400,'THE HOUSE','Limelight',120,INK,'ls',1000)
    p.para(90,540,'For two, with one dice. One of you is the house. Roll and add it up, as many times as you like, and stop when you dare. Over 21 is bust. Then the house rolls, and must keep going until it reaches 17. Closest to 21 wins the hand. Swap the house every hand. No counting cards. Alan already tried that.','DMSerifDisplay',44,1480,INK,1.3)
    y=950;X=[90,260,1010,1190,1380]
    for i,t in enumerate(('HAND','YOUR ROLLS','TOTAL','HOUSE','WON?')):p.text(X[i],y,t,'BarlowCondensed-Bold',38,c1,'ls',300)
    p.lines([(90,y+18,1570,y+18)],INK,4)
    for r in range(10):
        yy=y+100+r*86;p.text(X[0]+30,yy,str(r+1),'Limelight',48,INK,'ls')
        for j in range(6):p.box(X[1]+j*118,yy-56,X[1]+j*118+92,yy+8,(150,150,150),3,6)
        p.box(X[2],yy-56,X[2]+130,yy+8,INK,4,6);p.box(X[3],yy-56,X[3]+130,yy+8,INK,4,6);p.box(X[4]+40,yy-56,X[4]+104,yy+8,INK,4,6)
    yy=y+100+10*86+20
    p.text(90,yy,'HANDS WON','BarlowCondensed-Bold',44,INK,'ls');p.text(560,yy,'YOU','BarlowCondensed-Bold',40,c1,'ls');p.lines([(650,yy+6,840,yy+6)],INK,3);p.text(940,yy,'THE HOUSE','BarlowCondensed-Bold',40,c1,'ls');p.lines([(1150,yy+6,1340,yy+6)],INK,3)
    p.text(90,yy+70,'Most hands won picks the film. The house always says it won.','DMSerifDisplay',40,INK,'ls',1480)
    t0,t1=2050,2350
    T=[(90,t0),(1570,t0),(1570,t1),(90,t1)]
    p.draw(lambda d:d.line(T+T[:1],fill=255,width=5),c1)
    for x in(90,1570):
        if not p.low:p.draw(lambda d,x=x:d.ellipse((x-34,(t0+t1)/2-34,x+34,(t0+t1)/2+34),fill=255),GSTOCK[n],1.)
    p.lines([(x,t0+20,x,t1-20) for x in [740]],c1,2)
    p.text(150,t0+64,'TIGERS FOR THE FOOD. ONE TO FIVE','BarlowCondensed-Bold',36,c1,'ls',560)
    for i in(0,1):
        for q in range(5):tiger(p,860+q*150,DISH['y'][i]-14,36,INK,4)
IST=['roof','parking','desert','camera','lift','lobby'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.1,1.0,1.0,1.6,1.45,1.25]
INT=['toast on the roof first','meet by the parking wall','bring water. lots of water','bring a camera','babies welcome, apparently','coffee will be provided']
def invite(k):
    p=Page(IW,IH,(250,232,232),1530+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    for x,y,s,c in((95,150,56,PINK),(990,170,46,LILAC),(85,1740,56,LILAC),(995,1680,64,PINK),(75,960,40,PINK),(1005,980,44,LILAC)):p.draw(lambda d,x=x,y=y,s=s:heart(d,x,y,s),c,.85)
    p.box(150,110,930,1820,RED,4,40)
    p.text(540,300,'Wedding Chapel','Lobster',112,RED,'ms',660)
    p.text(540,400,'OPEN 24 HRS','Graduate',80,(78,86,120),'ms',720)
    p.photo(S(IST[k]),ICR[k],620,350,540,650,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,910,'Dinner and a film. Tie optional. Tiger not included.','DMSerifDisplay',38,INK,'ms',740)
    p.hand(540,1000,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,700,'m')
    p.lines([(230,1240,850,1240)],INK,3)
    p.text(540,1310,'ATTENDING AS '+CAST[k]['n'].upper(),'BarlowCondensed-Bold',40,(78,86,120),'ms',720,sp=2)
    for y,s in((1440,'HOST'),(1550,'WHEN')):p.text(210,y,s,'BarlowCondensed-Bold',36,INK,'ls',140);p.lines([(350,y+16,860,y+16)],INK,3)
    p.text(540,1690,'Late arrivals will be towed','Graduate',36,(78,86,120),'ms',720)
    p.text(540,1745,'at owner\'s expense.','Graduate',36,(78,86,120),'ms',720)
    return p
TABLE=(40,34,32);ORDER='rib eye|rooftop|shrimp|cake|burrito|hash|nugget'
META={'host':'the one who lost the groom','door':('Door sign: private villa','A private villa sign in black and gold: count the guests, then count them again, any tigers go back to their owner. The Hangover tonight.'),'show':('The morning after checklist','The morning after checklist on the villa notepad: find Doug, a tiger in the bathroom, a baby in the closet, and the valet ticket for a police cruiser'),'place':('Hotel wristband place cards with a secret job','Six coloured hotel wristbands with a photo on the tab and a secret job on the back'),'game':('Twenty-one against the house','Twenty-one with one dice, ten hands against the house, then tigers for the food'),'whole':'The Hangover kit laid out flat: the private villa sign, the morning after checklist, hotel wristband place cards, a twenty-one card and a wedding chapel invite','inside':['A private villa sign for the door','The morning after checklist','A hotel wristband and a secret job for each guest','A twenty-one card for every two guests','A wedding chapel invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
