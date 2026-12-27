"""The Blues Brothers (1980). Jake gets out of Joliet, and he and Elwood put the band back together to pay the tax bill on the orphanage where they grew up.
Showpiece: the band's bar tab at Bob's Country Bunker. Door: tonight at the Palace Hotel Ballroom. Place: a licence plate. Game: the order, repeat the whole order and add one dish. Invite: a church bulletin."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Blues Brothers (1980)";KEY='the-blues-brothers-1980';PRE='bb'
STILLS={
 'desk':(6,),
 'car':(23,),
 'aretha':(24,),
 'penguin':(13,),
 'mystery':(31,),
 'cafe':(33,),
 'bunker':(2,),
 'gate':(14,),
 'palace':(18,)
}
CREDIT="The Blues Brothers (1980), Universal Pictures. Still via TMDB.";SHORT='The Blues Brothers (1980). Still via TMDB.'
INK=(22,22,26);NAVY=(26,36,80);RED=(186,34,38);CREAM=(250,246,234);TAN=(222,184,120);CRUST=(150,96,40);WOOD=(92,58,34);GRN=(214,226,206);DGRN=(40,90,60)
S=lambda i:f'bb-{i}'
CAST=[dict(n='Jake Blues',st='desk',crop=(0.58,0.06,0.80,0.45),g=1.0,job='You just got out of Joliet. Do not take your sunglasses off for any reason. When food comes round, ask for four fried chickens and a Coke.'),
 dict(n='Elwood Blues',st='car',crop=(0.63,0.27,0.84,0.64),g=1.0,job='You drive and you never take your hat off. Order the dry white toast. If anyone asks why you are here, say calmly that you are on a mission from God.'),
 dict(n='Mrs Murphy',st='aretha',crop=(0.46,0.0,0.74,0.5),g=1.0,job='You run the Soul Food Cafe and your husband is not going back on the road. If anyone tries to leave the table early, ask them if they have thought this through.'),
 dict(n='Sister Mary Stigmata',st='penguin',crop=(0.66,0.04,0.84,0.36),g=1.0,job='You run the orphanage and you expect manners. Anyone who swears gets a light tap on the knuckles with a teaspoon. Sit up straight, all night.'),
 dict(n='The Mystery Woman',st='mystery',crop=(0.44,0.14,0.64,0.5),g=1.0,job='You have a score to settle with Jake. Glare at him every time he speaks. Make one dramatic exit to the kitchen during dinner, then come back as if nothing happened.'),
 dict(n='Matt Murphy',st='cafe',crop=(0.47,0.04,0.63,0.32),g=1.0,job='You cook at the Soul Food Cafe and you miss playing in the band. Look up hopefully whenever someone mentions music. Offer to help in the kitchen.')]
stock=lambda k:(240,238,228)
NAME=dict(x=560,y=380,w=700,s=140,a='m')
GSTOCK=[CREAM,(242,244,236)]
DISH=dict(x=140,y=(2210,2300),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1218,w=640,s=100,f='felt',rot=-1,col=[22,22,26],a='m'),host=dict(x=330,y=1498,w=560,s=76),day=dict(x=330,y=1606,w=330,s=76),time=dict(x=790,y=1606,w=190,s=76))
def toast(p,x,y,w,col=TAN):
    """a slice of plain white toast, crust and all"""
    h=w*1.05;r=w*.3
    def sh(d,f=None,o=None,wd=0):
        d.ellipse((x-w/2,y-h/2,x-w/2+2*r,y-h/2+2*r),fill=f,outline=o,width=wd);d.ellipse((x+w/2-2*r,y-h/2,x+w/2,y-h/2+2*r),fill=f,outline=o,width=wd);d.rounded_rectangle((x-w/2,y-h/2+r*.7,x+w/2,y+h/2),w*.12,fill=f,outline=o,width=wd);d.rectangle((x-w/2+r,y-h/2,x+w/2-r,y-h/2+r),fill=f)
    if not p.low:p.draw(lambda d:sh(d,255),CRUST,1.);p.draw(lambda d:[d.ellipse((x-w/2+6,y-h/2+6,x-w/2+2*r-6,y-h/2+2*r-6),fill=255),d.ellipse((x+w/2-2*r+6,y-h/2+6,x+w/2-6,y-h/2+2*r-6),fill=255),d.rounded_rectangle((x-w/2+6,y-h/2+r*.7+6,x+w/2-6,y+h/2-6),w*.1,fill=255),d.rectangle((x-w/2+r,y-h/2+6,x+w/2-r,y-h/2+r))],(246,232,196),1.)
    else:p.draw(lambda d:[d.arc((x-w/2,y-h/2,x-w/2+2*r,y-h/2+2*r),180,300,fill=255,width=4),d.arc((x+w/2-2*r,y-h/2,x+w/2,y-h/2+2*r),240,360,fill=255,width=4),d.line((x-w/2+r*.6,y-h/2+3,x+w/2-r*.6,y-h/2+3),fill=255,width=4),d.line((x-w/2+2,y-h/2+r,x-w/2+2,y+h/2),fill=255,width=4),d.line((x+w/2-2,y-h/2+r,x+w/2-2,y+h/2),fill=255,width=4),d.line((x-w/2,y+h/2-2,x+w/2,y+h/2-2),fill=255,width=4)],TONER)
def door(low):
    p=Page(2480,3508,(24,24,30) if not low else (250,250,250),711,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    W=p.on(CREAM,TONER)
    p.lines([(120,140,2360,140),(120,160,2360,160)],W,6)
    p.text(1240,420,'TONIGHT AT THE','BarlowCondensed-Bold',140,W,'ms',2100,sp=14)
    p.text(1240,640,'PALACE HOTEL','AlfaSlabOne',230,p.on(RED,TONER),'ms',2200)
    p.text(1240,820,'BALLROOM','AlfaSlabOne',170,W,'ms',2200,sp=20)
    p.photo(S('palace'),(.0,.0,1,1),1900,1068,1240,1570,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    p.text(1240,2330,'DINNER, A FILM, AND THE BAND','BarlowCondensed-Bold',120,p.on((120,170,230),TONER),'ms',2100)
    for i,t in enumerate(('Black suits, hats and sunglasses welcome.','Please park the Bluesmobile out back.','The band is paid in full, minus the beer.')):p.text(1240,2540+i*150,t,'BarlowCondensed-Medium',100,W,'ms',2100)
    p.lines([(120,3080,2360,3080),(120,3100,2360,3100)],W,6)
    p.text(1240,3300,'THE BLUES BROTHERS TONIGHT, WITH DINNER','AlfaSlabOne',96,p.on(RED,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,WOOD if not low else (250,250,250),713,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    def tab(q):
        q.text(1000,170,'Bob\'s','Rye',150,RED,'ms',1800)
        q.text(1000,320,'COUNTRY BUNKER','Rye',110,INK,'ms',1850)
        q.text(1000,400,'BOTH KINDS OF MUSIC: COUNTRY AND WESTERN','BarlowCondensed-Bold',46,INK,'ms',1800)
        q.lines([(80,440,1920,440),(80,452,1920,452)],INK,4)
        q.text(80,540,'BAR TAB','Rye',64,RED,'ls',600);q.text(1920,540,'No. 0080','CourierPrime-Bold',46,INK,'rs',600)
        q.text(80,630,'TABLE','BarlowCondensed-Bold',44,INK,'ls');q.hand(280,632,'the band on stage',size=86,col=PENCIL,seed=1,w=900)
        q.text(80,730,'BOOKED AS','BarlowCondensed-Bold',44,INK,'ls');q.hand(380,732,'The Good Ole Boys',size=86,col=PENCIL,seed=2,w=800)
        q.strike([(370,705),(1150,700)],RED,8);q.hand(1200,742,'NOT THEM',size=96,col=RED,seed=3,w=600,rot=-3)
        y=860;q.lines([(80,y,1920,y)],INK,3)
        q.text(80,y+70,'ITEM','BarlowCondensed-Bold',42,INK,'ls');q.text(1920,y+70,'$','BarlowCondensed-Bold',42,INK,'rs')
        R=[('beer','40.00'),('beer','40.00'),('more beer','60.00'),('beer for the drummer','25.00'),('beer, the whole band again','80.00'),('beer','55.00')]
        for i,(a,b) in enumerate(R):
            yy=y+190+i*110;q.lines([(80,yy+24,1920,yy+24)],(170,160,140),2);q.hand(100,yy,a,size=82,col=PENCIL,seed=10+i,w=1300);q.hand(1900,yy,b,size=82,col=PENCIL,seed=20+i,w=320,a='r')
            for t in range(i%3+2):q.lines([(1300+t*26,yy-56,1300+t*26,yy)],PENCIL,4)
        yy=y+190+6*110+40;q.lines([(1300,yy-30,1920,yy-30)],INK,4)
        for j,(a,b,c) in enumerate((('BEER, TOTAL','300.00',INK),('LESS BAND FEE','200.00',INK),('BALANCE OWING','100.00',RED))):
            q.text(1240,yy+50+j*100,a,'BarlowCondensed-Bold',50,c,'rs',600);q.text(1920,yy+50+j*100,b,'CourierPrime-Bold',58,c,'rs',400)
        N=['put the chicken wire up before they start','played the theme from Rawhide','bottles thrown at the wire: on their tab']
        for j,t in enumerate(N):q.hand(100,yy+430+j*110,t,size=80,col=BIRO,seed=40+j,w=1800,rot=(-1,.6,-.4)[j])
        q.text(80,yy+820,'PAID','BarlowCondensed-Bold',50,INK,'ls');q.hand(260,yy+824,'no. went out the back.',size=90,col=RED,seed=50,w=1000)
        q.stamp('UNPAID',1580,yy+500,-8,120,RED)
    p.slip(1240,1760,2000,3060,1.2,(250,244,222),tab,23)
    p.photo(S('bunker'),(.0,.0,1,1),900,506,1700,3040,-4,1.0,border=18,tapes=((-.7,-1,-30),(.7,-1,30)))
    p.hand(1700,3390,'the band, behind the wire',size=60,col=CREAM if not low else BIRO,seed=60,a='m',rot=-3,w=700)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(30,30,CW-30,F-30,(252,250,242),36)
    p.box(30,30,CW-30,F-30,NAVY,8,36);p.box(52,52,CW-52,F-52,NAVY,3,26)
    for x,y in((130,95),(CW-130,95),(130,F-95),(CW-130,F-95)):p.draw(lambda d,x=x,y=y:d.ellipse((x-16,y-11,x+16,y+11),outline=255,width=5),INK)
    p.text(560,150,'ILLINOIS','AlfaSlabOne',64,RED,'ms',520)
    if not p.low:p.block(80,80,250,190,(240,200,60),6)
    p.box(80,80,250,190,INK,3,6);p.text(165,128,'SEAT','BarlowCondensed-Bold',30,p.on(INK,TONER),'ms',150);p.text(165,176,str(k+1),'AlfaSlabOne',44,p.on(INK,TONER),'ms',150)
    p.cut(S(c['st']),c['crop'],200,200,1010,175,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((1010-104,175-104,1010+104,175+104),outline=255,width=8),p.on(RED,TONER))
    p.lines([(200,410,920,410)],NAVY,3)
    p.text(560,468,c['n'].upper(),'BarlowCondensed-Bold',40,NAVY,'ms',780)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,150,INK)
    p.text(60,105,'Your part in the band','AlfaSlabOne',54,p.on(CREAM,TONER),'ls',700);p.text(CW-60,105,c['n'],'BarlowCondensed-Bold',42,p.on((150,190,240),TONER),'rs',380)
    job(p,c,60,215,1060,44,'BarlowCondensed-Medium',rows=5);p.text(60,515,'Keep it under your hat. The Penguin is watching.','BarlowCondensed-Medium',32,RED,'ls',1060)
def card(p,n):
    c1=(RED,NAVY)[n]
    p.text(90,220,'The order','AlfaSlabOne',150,INK,'ls',1000);p.text(1570,220,'FOR THE WHOLE TABLE','BarlowCondensed-Bold',44,c1,'rs',500)
    p.lines([(90,262,1570,262)],c1,8)
    p.para(90,310,'Jake starts the order. Going round the table, each person says the whole order so far, word for word and in order, then adds one dish of their own. Miss a dish, swap two round, or stall for five seconds and you are out. Write each new dish on the check as it is added.','BarlowCondensed-Medium',46,1480,INK,1.28)
    x0,x1,y0,y1=90,1570,660,2340
    if not p.low:p.block(x0,y0,x1,y1,(236,242,228),10)
    p.box(x0,y0,x1,y1,DGRN,5,10)
    if not p.low:p.block(x0,y0,x1,y0+100,DGRN,10)
    p.text(x0+40,y0+70,'SOUL FOOD CAFE. GUEST CHECK','BarlowCondensed-Bold',50,p.on(CREAM,TONER),'ls',1000);p.text(x1-40,y0+70,'No. '+str(41+n),'CourierPrime-Bold',46,p.on(CREAM,TONER),'rs',300)
    p.text(x0+30,y0+160,'No.','BarlowCondensed-Bold',38,DGRN,'ls');p.text(x0+150,y0+160,'THE ORDER SO FAR','BarlowCondensed-Bold',38,DGRN,'ls');p.text(x1-30,y0+160,'ADDED BY','BarlowCondensed-Bold',38,DGRN,'rs')
    p.lines([(x0+120,y0+110,x0+120,y0+1140),(x1-330,y0+110,x1-330,y0+1140)],(150,180,160),3)
    for r in range(10):
        yy=y0+270+r*92;p.lines([(x0,yy+14,x1,yy+14)],(150,180,160),3);p.text(x0+60,yy,str(r+1),'CourierPrime-Bold',40,DGRN,'ms')
        if r==0:p.hand(x0+150,yy,'four fried chickens and a Coke',size=74,col=BIRO,seed=1+n,w=820);p.hand(x1-300,yy,'Jake',size=74,col=BIRO,seed=3,w=260)
        if r==1:p.hand(x0+150,yy,'dry white toast',size=74,col=BIRO,seed=2+n,w=820);p.hand(x1-300,yy,'Elwood',size=74,col=BIRO,seed=4,w=260)
    yy=y0+1220;p.text(x0+30,yy,'OUT, IN ORDER','BarlowCondensed-Bold',40,DGRN,'ls',400)
    for i in range(4):p.lines([(x0+340+i*290,yy+10,x0+590+i*290,yy+10)],INK,3)
    p.text(x0+30,yy+70,'Last one standing picks the film. First one out washes up.','BarlowCondensed-Medium',40,INK,'ls',1400)
    p.lines([(x0,yy+120,x1,yy+120)],DGRN,4)
    p.text(x0+50,yy+200,'SLICES OF DRY WHITE TOAST, OUT OF FIVE','BarlowCondensed-Bold',40,c1,'ls',900)
    for i in(0,1):
        for q in range(5):toast(p,880+q*130,DISH['y'][i]-14,66)
IST=['bunker','gate','aretha','penguin','mystery','cafe'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['wear the hat','the Bluesmobile will pick you up','bring your appetite','manners, please','come alone','the kitchen opens at seven']
def invite(k):
    p=Page(IW,IH,(120,30,36),740+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(90,90,990,1830,CREAM,4);p.lines([(540,96,540,130),(540,1790,540,1824)],(200,190,170),3)
    p.text(540,230,'TRIPLE ROCK','AlfaSlabOne',96,NAVY,'ms',800);p.text(540,320,'BAPTIST CHURCH','AlfaSlabOne',62,NAVY,'ms',800)
    p.text(540,385,'SUNDAY BULLETIN. PREACHING: REV. CLEOPHUS JAMES','BarlowCondensed-Bold',30,INK,'ms',800)
    p.photo(S(IST[k]),ICR[k],640,360,540,630,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,920,'Have you seen the light?','PinyonScript',80,RED,'ms',800)
    p.text(540,1010,'THIS WEEK\'S NOTICE','BarlowCondensed-Bold',36,NAVY,'ms',700)
    p.text(540,1080,'A warm welcome to','BarlowCondensed-Medium',42,INK,'ms',700)
    p.lines([(220,1232,860,1232)],INK,3)
    p.text(540,1300,'joining us for dinner and a film, as '+CAST[k]['n'],'BarlowCondensed-Medium',40,INK,'ms',780)
    p.hand(540,1385,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    for y,s in((1490,'HOST'),(1598,'WHEN')):p.text(180,y,s,'BarlowCondensed-Bold',32,INK,'ls',140);p.lines([(320,y+16,890,y+16)],INK,3)
    p.text(540,1730,'The collection plate goes round after dessert.','BarlowCondensed-Medium',36,RED,'ms',780)
    return p
TABLE=(30,26,24);ORDER='fried chicken|peanut|hush|chops|toast|shortbread|tea'
META={'host':'the man on a mission from God','door':('Door sign: tonight at the Palace Hotel Ballroom','Tonight at the Palace Hotel Ballroom: dinner, a film and the band. Black suits, hats and sunglasses welcome, the Bluesmobile parks out back. The Blues Brothers tonight.'),'show':('The bar tab at Bob\'s Country Bunker','The band\'s bar tab at Bob\'s Country Bunker: booked as the Good Ole Boys, three hundred dollars of beer against a two hundred dollar fee, and they went out the back'),'place':('Licence plate place cards with a secret job','Six Illinois licence plates with the guest\'s name across the middle, a round photo sticker and a secret part in the band on the back'),'game':('The order','Four fried chickens and a Coke, dry white toast, then everyone repeats the whole order and adds a dish; slices of dry white toast for the food'),'whole':'The Blues Brothers kit laid out flat: the Palace Hotel Ballroom door sign, the bar tab from Bob\'s Country Bunker, licence plate place cards, the order card and a church bulletin invite','inside':['A Palace Hotel Ballroom sign for the door','The band\'s bar tab at Bob\'s Country Bunker','A licence plate and a secret part for each guest','An order card for every two guests','A Triple Rock church bulletin invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
