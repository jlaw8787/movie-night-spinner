"""Coming to America (1988). The Prince of Zamunda goes to Queens to find a wife who loves him for himself, and takes a job mopping floors at McDowell's.
Showpiece: a page of the McDowell's staff handbook. Door: the King of Zamunda is in Queens. Place: a crown with the guest's portrait as its jewel. Game: the barbershop debate, side with the most voices. Invite: a royal proclamation."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Coming to America (1988)";KEY='coming-to-america-1988';PRE='ca'
STILLS={
 'wed':(5,),
 'taxi':(10,),
 'king':(7,),
 'swing':(8,),
 'counter':(17,),
 'ball':(20,0,0,1,.62),
 'lion':(13,),
 'pelt':(14,),
 'jackets':(21,)
}
CREDIT="Coming to America (1988), Paramount Pictures. Still via TMDB.";SHORT='Coming to America (1988). Still via TMDB.'
INK=(30,24,22);RED=(190,34,38);GOLD=(206,160,48);DGOLD=(150,110,30);GRN=(22,84,58);DGRN=(14,52,38);PURP=(84,36,96);CREAM=(250,244,228);NAVY=(28,40,90)
S=lambda i:f'ca-{i}'
CAST=[dict(n='Prince Akeem',st='wed',crop=(0.57,0.0,0.85,0.6),g=1.0,job='You are a prince from Zamunda pretending to be poor. Offer to take everyone\'s rubbish out. Greet the whole table, warmly, like they are your neighbours.'),
 dict(n='Semmi',st='taxi',crop=(0.14,0.0,0.43,0.62),g=1.0,job='You miss the palace and everyone will hear about it. Complain about the flat. Spend a little of the prince\'s money when he is not looking.'),
 dict(n='King Jaffe Joffer',st='king',crop=(0.41,0.0,0.74,0.7),g=1.0,job='You are the King of Zamunda and you do not queue. Wait for someone to stand when you sit down. Offer the host a very large cheque for no clear reason.'),
 dict(n='Lisa McDowell',st='swing',crop=(0.64,0.04,0.95,0.7),g=1.0,job='You want someone who thinks for themselves. Ask the person beside you what they really think. If they agree with everything, look unimpressed.'),
 dict(n='Maurice',st='counter',crop=(0.61,0.12,0.82,0.57),g=1.0,job='You love working the counter and you think everyone should. Tell the table how much you enjoy your job. Ask the quietest guest if they want fries with that.'),
 dict(n='Imani Izzi',st='ball',crop=(0.27,0.1,0.5,0.9),g=1.0,job='You were raised to please the prince, and only the prince. Whatever anyone asks you to do, do it at once and with a smile. Agree with every opinion at the table.')]
stock=lambda k:CREAM
NAME=dict(x=590,y=436,w=760,s=112,a='m')
GSTOCK=[CREAM,(244,240,232)]
DISH=dict(x=232,y=(492,566),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1215,w=660,s=104,f='felt',rot=-1,col=[30,24,22],a='m'),host=dict(x=330,y=1530,w=560,s=78),day=dict(x=330,y=1640,w=330,s=78),time=dict(x=780,y=1640,w=200,s=78))
def plaid(p,x0,y0,x1,y1,base=RED):
    """a red tartan, like the McDowell's vests"""
    if p.low:p.box(x0,y0,x1,y1,TONER,5);return
    p.block(x0,y0,x1,y1,base,0,1.)
    w=x1-x0;h=y1-y0
    for x in range(int(x0)+20,int(x1),90):p.draw(lambda d,x=x:d.rectangle((x,y0,x+26,y1),fill=255),(40,40,70),.55)
    for y in range(int(y0)+18,int(y1),90):p.draw(lambda d,y=y:d.rectangle((x0,y,x1,y+26),fill=255),(40,40,70),.45)
    for x in range(int(x0)+60,int(x1),90):p.draw(lambda d,x=x:d.rectangle((x,y0,x+5,y1),fill=255),(240,210,120),.7)
    for y in range(int(y0)+58,int(y1),90):p.draw(lambda d,y=y:d.rectangle((x0,y,x1,y+5),fill=255),(240,210,120),.7)
def crown(p,cx,base,w,h,col=GOLD,edge=DGOLD,jewels=True):
    """a crown drawn flat: five points on a band"""
    x0,x1=cx-w/2,cx+w/2;bt=base-h*.42;P=[(x0,base),(x0,base-h)]
    for i in range(4):a=x0+w*i/4;b=x0+w*(i+1)/4;P+=[((a+b)/2,bt),(b,base-h)]
    P+=[(x1,base)]
    if not p.low:p.draw(lambda d:d.polygon(P,fill=255),col,1.)
    p.draw(lambda d:d.line(P+P[:1],fill=255,width=6,joint='curve'),p.on(edge,TONER))
    for i in range(5):
        x=x0+w*i/4;y=base-h;r=h*.07
        if not p.low:p.draw(lambda d,x=x,y=y:d.ellipse((x-r,y-r,x+r,y+r),fill=255),CREAM,1.)
        p.draw(lambda d,x=x,y=y:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=4),p.on(edge,TONER))
    p.lines([(x0,base-h*.16,x1,base-h*.16)],p.on(edge,TONER),4)
    if jewels:
        for i,x in enumerate(np.linspace(x0+w*.12,x1-w*.12,5)):
            r=h*.055;c=(RED,GRN,NAVY,GRN,RED)[i];y=base-h*.08
            if not p.low:p.draw(lambda d,x=x,y=y:d.ellipse((x-r,y-r*.8,x+r,y+r*.8),fill=255),c,1.)
            p.draw(lambda d,x=x,y=y:d.ellipse((x-r,y-r*.8,x+r,y+r*.8),outline=255,width=3),p.on(edge,TONER))
def door(low):
    p=Page(2480,3508,DGRN if not low else (250,250,250),511,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    G=p.on(GOLD,TONER);W=p.on(CREAM,TONER)
    p.box(90,90,2390,3418,G,14,10);p.box(130,130,2350,3378,G,4,8)
    crown(p,1240,470,520,300)
    p.text(1240,640,'BY ORDER OF THE KING','CinzelDecorative',80,W,'ms',1900,sp=8)
    p.text(1240,900,'ZAMUNDA','CinzelDecorative',300,G,'ms',2000)
    p.text(1240,1050,'HAS COME TO QUEENS FOR DINNER','IMFellSC',100,W,'ms',2000)
    p.photo(S('lion'),(.0,.0,1,1),1800,1012,1240,1790,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Rose petals will be thrown as you come in.','Fur coats welcome. Lions may stay on.','If you are secretly a prince, tell no one.')):p.text(1240,2560+i*150,t,'IMFell',96,W,'ms',2050)
    p.lines([(500,3010,1980,3010)],G,4)
    p.text(1240,3170,'COMING TO AMERICA TONIGHT, WITH DINNER','CinzelDecorative',84,G,'ms',2050)
    return p.out('door-black' if low else 'door')
RULES=[('OUR NAME','We are McDowell\'s. They are McDonald\'s. Mr McDowell and the McDonald\'s people have a small misunderstanding. Do not bring it up with customers.'),
 ('OUR SIGN','Ours are the Golden Arcs. Theirs are arches. Say it right, every time.'),
 ('OUR BURGER','They have the Big Mac. We have the Big Mick. Different name, different bun. See the quote below.'),
 ('UNIFORM','Plaid vest, bow tie and cap on every shift. Wear your name badge where the customer can read it.'),
 ('RUBBISH','Floor staff mop every hour and empty the bins. Smile while you do it. It could get you on the wall.'),
 ('HOLD-UPS','Hand over the till. Do not fight robbers, with a mop or with anything else.'),
 ('VISITORS','If a king in a lion skin walks in, fetch Mr McDowell. Do not ask about the lion.')]
def show(low):
    p=Page(2480,3508,(112,86,64) if not low else (250,250,250),513,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def page(q):
        plaid(q,0,0,2160,110)
        q.text(90,330,'McDowell\'s','BowlbyOne',190,RED,'ls',1300)
        q.text(92,420,'QUEENS BOULEVARD. STAFF HANDBOOK','Oswald',54,INK,'ls',1300,wt=600)
        q.text(92,500,'PAGE 7. WE ARE NOT THE OTHER PLACE','CourierPrime-Bold',46,RED,'ls',1300)
        q.lines([(90,550,2070,550)],INK,5)
        y=650
        for i,(h,t) in enumerate(RULES):
            q.text(90,y,f'{i+1}.','CourierPrime-Bold',46,RED,'ls');q.text(170,y,h,'CourierPrime-Bold',46,INK,'ls',1100)
            if i==2:q.hand(560,y-6,'no seeds!!',size=70,col=BIRO,seed=3,rot=-3,w=360)
            if i==4:q.hand(520,y-8,'Akeem, again',size=62,col=BIRO,seed=4,rot=-2,w=420)
            y=q.para(170,y+22,t,'CourierPrime-Regular',44,1150,INK,1.26)+74
        q.lines([(90,y+10,2070,y+10)],INK,4)
        if not q.low:q.block(90,y+60,2070,y+400,(244,232,206),6)
        q.box(90,y+60,2070,y+400,RED,5,6)
        q.text(1080,y+230,'"My buns have no seeds."','BowlbyOne',96,RED,'ms',1900)
        q.text(1080,y+330,'MR CLEO McDOWELL, OWNER, ON THE BIG MICK','Oswald',44,INK,'ms',1900,wt=500)
        q.text(90,y+520,'Read and understood:','CourierPrime-Regular',44,INK,'ls');q.lines([(620,y+530,1300,y+530)],INK,3);q.hand(640,y+510,'Akeem',size=90,col=BIRO,seed=7,w=500)
        q.text(1380,y+520,'Floor','CourierPrime-Regular',44,INK,'ls');q.lines([(1540,y+530,2070,y+530)],INK,3);q.hand(1560,y+510,'mopping',size=80,col=BIRO,seed=8,w=480)
        q.stamp('STAFF COPY',1700,330,-6,96,RED)
        q.block(1470,1330,2070,2250,(26,24,26),4);q.block(1500,1360,2040,2220,(246,240,226),2)
        q.text(1770,1450,'EMPLOYEE','Oswald',58,INK,'ms',500,wt=700);q.text(1770,1515,'OF THE MONTH','Oswald',46,RED,'ms',500,wt=600)
        q.bleed(S('counter'),(0.33,0.14,0.53,0.62),1560,1560,420,560)
        q.text(1770,2185,'FLOOR STAFF. QUEENS BLVD','Oswald',34,INK,'ms',500,wt=500)
    p.slip(1240,1760,2160,3180,-1,CREAM,page,19)
    p.photo(S('counter'),(.0,.0,1,1),760,428,1880,1000,3,1.0,border=16,tapes=((0,-1,90),))
    p.draw(lambda d:d.rectangle((230,228,330,240),fill=255),(130,130,136))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(0,0,CW,F,(70,30,82))
    p.box(30,30,CW-30,F-30,p.on(GOLD,TONER),4,8)
    crown(p,590,330,720,268)
    p.cut(S(c['st']),c['crop'],224,272,590,222,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((590-114,222-138,590+114,222+138),outline=255,width=8),p.on(GOLD,TONER))
    if not p.low:p.block(250,352,930,458,CREAM,14)
    else:p.box(250,352,930,458,TONER,3,14)
    p.text(590,500,('SEAT '+str(k+1)+'. '+c['n']+'. GUEST OF THE ROYAL TABLE').upper(),'IMFellSC',30,p.on(GOLD,TONER),'ms',1000)
def back(p,k,c):
    if not p.low:p.block(0,0,CW,150,GRN)
    p.text(60,108,'By royal decree','CinzelDecorative',60,p.on(GOLD,TONER),'ls',640);p.text(CW-60,108,c['n'],'IMFellSC',44,p.on(CREAM,TONER),'rs',440)
    job(p,c,60,225,1060,48,'IMFell');p.text(60,508,'Keep it secret, like a prince in Queens.','IMFell',34,GRN,'ls',1060)
DEB=[('Joe Louis','Rocky Marciano'),('Big Mick','Big Mac'),('Thin fries','Thick fries'),('Queens in winter','Zamunda all year'),('Prince in disguise','Prince in a crown'),('Pick your own partner','Let the King pick'),('Shake with a straw','Shake with a spoon'),('Rose petals everywhere','No petals, thanks'),('Soul Glo curls','Hair left alone'),('Mop the floor','Take out the rubbish')]
def pole(p,x0,x1,y0,y1):
    if not p.low:
        p.block(x0,y0,x1,y1,(246,244,240),0,1.)
        w=int(x1-x0);H=int(y1-y0)
        for k,col in enumerate((RED,NAVY)):
            im=Image.new('L',(w,H),0);q=ImageDraw.Draw(im)
            for y in range(-200+k*90,H+200,180):q.polygon([(0,y),(w,y-70),(w,y-30),(0,y+40)],fill=255)
            p.paint(blur(np.asarray(im,np.float32)/255,.8),col,.95,x0,y0)
    p.box(x0,y0,x1,y1,p.on(INK,TONER),4,0)
def card(p,n):
    c1=(RED,NAVY)[n]
    pole(p,50,130,50,GH-50)
    p.text(200,200,'The barbershop debate','Bevan',100,c1,'ls',1400)
    p.text(202,270,'MY-T-SHARP RULES: SIDE WITH THE MOST VOICES','BarlowCondensed-Bold',42,INK,'ls',1400)
    p.box(190,340,1590,610,INK,4,10)
    p.text(232,410,'CROWNS FOR THE FOOD, OUT OF FIVE','Bevan',32,c1,'ls',900)
    for i in(0,1):
        for q in range(5):crown(p,950+q*130,DISH['y'][i]+8,90,58,jewels=False)
    p.para(200,690,'The host reads out a debate. On three, everyone points left or right. If your side has the most voices, tick your point. A tie scores nobody. Anyone on their own may argue their case for twenty seconds, then sit down.','BarlowCondensed-Medium',46,1390,INK,1.3)
    y=1000;p.text(200,y,'LEFT','BarlowCondensed-Bold',40,c1,'ls');p.text(900,y,'RIGHT','BarlowCondensed-Bold',40,c1,'ls');p.text(1590,y,'POINT','BarlowCondensed-Bold',40,c1,'rs')
    p.lines([(190,y+22,1590,y+22)],INK,4)
    for r,(a,b) in enumerate(DEB):
        yy=y+120+r*108
        p.box(190,yy-66,800,yy+22,INK,3,40);p.box(890,yy-66,1500-10-60,yy+22,INK,3,40)
        p.text(495,yy-8,a,'BarlowCondensed-Medium',46,INK,'ms',560);p.text(1160,yy-8,b,'BarlowCondensed-Medium',46,INK,'ms',500)
        p.text(845,yy-8,'or','IMFell',40,INK,'ms')
        p.box(1500,yy-66,1590,yy+22,INK,4,6)
    yy=y+130+10*108
    p.text(1450,yy,'TOTAL','BarlowCondensed-Bold',44,INK,'rs');p.box(1480,yy-70,1590,yy+24,INK,6,6)
    p.text(200,yy+100,'Most points picks the film. Fewest points sweeps up the hair.','BarlowCondensed-Medium',44,INK,'ls',1390)
IST=['jackets','taxi','pelt','swing','counter','ball'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0]*6
INT=['wear your best fur','the limousine is outside','bring the lion','meet us at the swings','fries come with it','do whatever you like']
def invite(k):
    p=Page(IW,IH,DGRN,520+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(80,80,1000,1840,CREAM,8);p.box(108,108,972,1812,GOLD,10,6);p.box(136,136,944,1784,GOLD,3,4)
    crown(p,540,300,220,120,jewels=False)
    p.text(540,380,'Royal Proclamation','CinzelDecorative',78,GRN,'ms',780)
    p.text(540,440,'FROM THE PALACE OF ZAMUNDA','IMFellSC',36,INK,'ms',760)
    p.photo(S(IST[k]),ICR[k],640,360,540,700,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,980,'His Majesty the King commands','IMFell',44,INK,'ms',760)
    p.text(540,1040,'the presence of','IMFell',44,INK,'ms',760)
    p.lines([(220,1240,860,1240)],INK,3)
    p.text(540,1310,'at dinner and a film, seated as '+CAST[k]['n'],'IMFell',38,INK,'ms',780)
    p.hand(540,1400,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    for y,s in((1530,'HOST'),(1640,'WHEN')):p.text(190,y,s,'IMFellSC',32,INK,'ls',140);p.lines([(330,y+16,880,y+16)],INK,3)
    p.draw(lambda d:d.ellipse((480,1680,600,1800),fill=255),RED,1.);crown(p,540,1762,74,44,col=(150,24,28),edge=(120,18,22),jewels=False)
    return p
TABLE=(40,22,46);ORDER='big mick|fries|soul glo|shake|boxing|apple|rose'
META={'host':'the King of Zamunda','door':('Door sign: Zamunda has come to Queens','By order of the King, Zamunda has come to Queens for dinner: rose petals at the door, lions may stay on, and if you are secretly a prince, tell no one. Coming to America tonight.'),'show':('The McDowell\'s staff handbook','Page 7 of the McDowell\'s staff handbook: we are not the other place, Golden Arcs not arches, the Big Mick, plaid vests, mopping, and a king in a lion skin'),'place':('Crown place cards with a secret job','Six gold crowns with the guest\'s portrait as the jewel and a royal secret job on the back'),'game':('The barbershop debate','Ten debates from the My-T-Sharp barbershop: point to a side and score with the most voices, then crowns for the food'),'whole':'The Coming to America kit laid out flat: the Zamunda door sign, the McDowell\'s staff handbook, crown place cards, a barbershop debate card and a royal proclamation invite','inside':['A Zamunda sign for the door','A page of the McDowell\'s staff handbook','A crown and a secret job for each guest','A barbershop debate card for every two guests','A royal proclamation for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
