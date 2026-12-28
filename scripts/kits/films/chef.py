"""Chef (2014). A top chef quits a Los Angeles restaurant after a fight with a critic goes viral, and starts again in Miami with a Cuban sandwich truck called El Jefe, driving it home with his son and his line cook.
Showpiece: the El Jefe food truck menu. Door: the kitchen is open. Place: a knife roll with the name on masking tape. Game: the twelve word review, guess the dish. Invite: a food truck order ticket on the rail."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Chef (2014)";KEY='chef-2014';PRE='cf'
STILLS={
 'truck':(0,),
 'franklin':(7,),
 'miami':(9,),
 'line':(10,),
 'crew':(11,),
 'board':(12,),
 'bbq':(15,),
 'plancha':(28,),
 'carl':(29,),
 'molly':(45,)
}
CREDIT="Chef (2014), Open Road Films. Still via TMDB.";SHORT='Chef (2014). Still via TMDB.'
INK=(34,28,26);ORG=(232,146,38);RED=(196,48,38);GRN=(30,128,84);CREAM=(250,243,226);TAN=(236,224,192);CANVAS=(96,78,56);STEEL=(150,156,160);BLUE=(36,74,150)
S=lambda i:f'cf-{i}'
CAST=[dict(n='Carl Casper',st='carl',crop=(0.40,0.06,0.80,0.80),g=1.0,job='You quit a fancy kitchen to cook what you love. Taste everything before it goes out. Stay off Twitter tonight. You know why.'),
 dict(n='Percy',st='plancha',crop=(0.26,0.40,0.52,0.92),g=1.05,job='You run the truck\'s socials. Film one second of everyone tonight. Answer yes, chef whenever anyone asks you anything.'),
 dict(n='Martin',st='board',crop=(0.47,0.0,0.76,0.58),g=1.0,job='You turned down a promotion to ride in the truck. Dance while you serve. Teach the table one word of Spanish before dessert.'),
 dict(n='Inez',st='miami',crop=(0.44,0.04,0.70,0.56),g=1.0,job='You always knew he could do it. Tell the host the food is wonderful. Then say a holiday in Miami would do everyone good.'),
 dict(n='Molly',st='molly',crop=(0.56,0.04,0.92,0.84),g=1.0,job='You run the front of house. Seat people, keep the peace and keep the critic happy. If anyone cooks you pasta late, call it the best you have had.'),
 dict(n='El Jefe',st='franklin',crop=(0.08,0.36,0.66,0.84),g=1.0,job='You were a rusty old van before they scrubbed you clean. Now you are the best looking thing at the table. Ask everyone where to park next.')]
stock=lambda k:CREAM
NAME=dict(x=500,y=372,w=560,s=112,rot=-1.5)
GSTOCK=[CREAM,(246,240,228)]
DISH=dict(x=130,y=(1260,1350),w=560,s=38)
FIELDS=dict(guest=dict(x=580,y=1316,w=660,s=100,f='felt',rot=-1,col=[34,28,26],a='m'),host=dict(x=300,y=1492,w=600,s=72),day=dict(x=300,y=1594,w=330,s=72),time=dict(x=790,y=1594,w=150,s=72))
def sun(p,cx,cy,r,n,c1,c2,box):
    """flat sunburst rays like the truck's paint, kept inside box"""
    x0,y0,x1,y1=box
    if p.low:return
    p.block(x0,y0,x1,y1,c2,0,1.)
    def f(d):
        for i in range(n):
            a0=2*np.pi*i/n;a1=a0+np.pi/n;d.polygon([(cx,cy),(cx+r*np.cos(a0),cy+r*np.sin(a0)),(cx+r*np.cos(a1),cy+r*np.sin(a1))],fill=255)
        d.rectangle((0,0,p.W,y0),fill=0);d.rectangle((0,y1,p.W,p.H),fill=0);d.rectangle((0,0,x0,p.H),fill=0);d.rectangle((x1,0,p.W,p.H),fill=0)
    p.draw(f,c1,1.)
def ribbon(p,cx,cy,w,h,col,edge=INK):
    """a scroll banner with swallow tails, drawn flat"""
    t=h*.55;L=[(cx-w/2-t,cy-h/2+t*.6),(cx-w/2+t*.2,cy-h/2+t*.6),(cx-w/2+t*.2,cy+h/2+t*.6),(cx-w/2-t,cy+h/2+t*.6),(cx-w/2-t*.55,cy+t*.6)]
    R=[(cx+w/2+t,cy-h/2+t*.6),(cx+w/2-t*.2,cy-h/2+t*.6),(cx+w/2-t*.2,cy+h/2+t*.6),(cx+w/2+t,cy+h/2+t*.6),(cx+w/2+t*.55,cy+t*.6)]
    B=(cx-w/2,cy-h/2,cx+w/2,cy+h/2)
    if not p.low:p.draw(lambda d:[d.polygon(L,fill=255),d.polygon(R,fill=255)],tuple(int(v*w) for v,w in zip(col,(.9,.84,.72))),1.);p.draw(lambda d:d.rectangle(B,fill=255),col,1.)
    p.draw(lambda d:[d.line(L+L[:1],fill=255,width=6),d.line(R+R[:1],fill=255,width=6),d.rectangle(B,outline=255,width=7)],edge)
def cubano(p,x,y,s=1.,fill=None,ink=INK):
    """a pressed Cuban sandwich from above, cut on the diagonal. x,y is its middle"""
    w,h=int(86*s),int(40*s);R=(x-w/2,y-h/2,x+w/2,y+h/2)
    if fill and not p.low:p.draw(lambda d:d.rounded_rectangle(R,int(12*s),fill=255),fill,1.)
    p.draw(lambda d:[d.rounded_rectangle(R,int(12*s),outline=255,width=max(3,int(4*s))),d.line((x-h*.45,y+h/2-2,x+h*.45,y-h/2+2),fill=255,width=max(3,int(4*s)))],ink)
    p.draw(lambda d:[d.line((x+k*w*.13-6*s,y-h*.3,x+k*w*.13+6*s,y+h*.3),fill=255,width=max(2,int(3*s))) for k in(-3,-2,2,3)],p.on((150,110,60),TONER))
def door(low):
    p=Page(2480,3508,CREAM,611,low,tex='Paper001',amt=.42);p.CREDIT=CREDIT
    sun(p,1240,1180,2600,36,ORG,(246,214,150),(0,0,2480,1180))
    ribbon(p,1240,520,1700,420,TAN)
    p.text(1240,620,'KITCHEN\'S OPEN','Rye',190,p.on(RED,TONER),'ms',1560)
    p.text(1240,860,'CUBANOS, DINNER AND A FILM','LilitaOne',96,p.on(INK,TONER),'ms',2000)
    if not p.low:p.block(0,1180,2480,1220,GRN,0,1.)
    p.photo(S('crew'),(.0,.0,1,1),1760,990,1240,1840,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    R=['Say behind when you pass someone.','Hot plates get called. Answer yes, chef.','Clean as you go. Wipe your station.','Nothing burnt leaves the window.']
    for i,t in enumerate(R):
        y=2610+i*150;cubano(p,300,y-34,1.2,ORG);p.text(400,y,t,'Nunito',84,INK,'ls',1900,wt=700)
    p.text(1240,3300,'CHEF TONIGHT, WITH DINNER','Rye',96,p.on(GRN,TONER),'ms',2200)
    p.text(1240,3410,'Miami to Los Angeles, one stop at a time.','Nunito',52,INK,'ms',2000,wt=500)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(42,40,58) if not low else (250,250,250),613,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    def menu(q):
        W=2040;sun(q,W/2,640,1600,30,ORG,(246,214,150),(0,0,W,640))
        ribbon(q,W/2,260,1260,300,TAN)
        q.text(W/2,340,'EL JEFE','Rye',200,q.on(RED,TONER),'ms',1120)
        q.text(W/2,590,'CUBANOS','Rye',110,q.on(GRN,TONER),'ms',1400)
        if not q.low:q.block(0,640,W,700,GRN,0,1.)
        q.text(W/2,684,'FOOD TRUCK MENU. WE POST WHERE WE PARK.','Nunito',40,q.on(CREAM,TONER),'ms',1900,wt=800)
        y=800;q.text(90,y,'EVERY DAY','LilitaOne',76,RED,'ls');q.lines([(90,y+22,W-90,y+22)],INK,4)
        M=[('Cubano','$7','Pork shoulder in mojo overnight, roasted low and slow, sliced thin. Ham, Swiss, pickles and yellow mustard on Cuban bread, buttered and pressed on the plancha.'),
           ('Medianoche','$7','The same build on soft, sweet egg bread. The midnight one.'),
           ('Yuca fries','','Boiled until tender, fried until the edges crack. Mojo on the side.'),
           ('Arroz con pollo','','Chicken and rice, the way Miami makes it.')]
        y+=100
        for n,pr,dsc in M:
            q.text(90,y,n,'LilitaOne',72,INK,'ls',900)
            if pr:q.text(W-90,y,pr,'LilitaOne',72,RED,'rs')
            q.lines([(90+width(n,'LilitaOne',72)+30,y-8,W-(220 if pr else 90),y-8)],(170,150,120),2)
            y=q.para(90,y+34,dsc,'Nunito',46,W-260,INK,1.25,wt=500)+92
        y+=30;q.text(90,y,'ON THE ROAD','LilitaOne',76,RED,'ls');q.lines([(90,y+22,W-90,y+22)],INK,4)
        Rd=[('MIAMI','Where it started. Cubanos for the crew who helped clean the truck.'),('NEW ORLEANS','Beignets under a drift of icing sugar. Po\' boys on the board.'),('AUSTIN','Smoked brisket special, while it lasts.'),('LOS ANGELES','Home. Same truck, same Cubano.')]
        y+=60;xs=[220,700,1180,1660];q.lines([(xs[0],y+50,xs[-1],y+50)],INK,8)
        for i,(c,t) in enumerate(Rd):
            x=xs[i];q.cut_dot(x,y+50,30,(ORG,GRN,BLUE,RED)[i] if not q.low else (255,255,255))
            q.text(x,y+150,c,'LilitaOne',50,INK,'ms',440);q.para(x,y+215,wrap(t,'Nunito',38,400),'Nunito',38,400,INK,1.25,'m',wt=500)
        y=2290;q.block(90,y,W-90,y+400,(244,232,206),14);q.box(90,y,W-90,y+400,INK,4,14)
        q.text(130,y+75,'FROM THE PASS. HOW WE BUILD A CUBANO','LilitaOne',54,GRN,'ls',1700)
        for i,t in enumerate(('Mojo: sour orange, garlic, oregano, cumin. Pork sits in it overnight.','Roast low and slow until tender. Rest it, then slice it thin.','Butter the outside of the bread, not the inside.','Press on the plancha, weight on top, until the Swiss melts through.','Cut on the diagonal. Burnt ones go in the bin.')):
            cubano(q,160,y+138+i*56,.8,ORG);q.text(220,y+152+i*56,t,'Nunito',40,INK,'ls',1680,wt=600)
        q.text(W/2,2750,'Cooked on a flat top, in a truck, by people who love it.','Nunito',44,GRN,'ms',1860,wt=800)
    p.slip(1150,1500,2040,2800,-1.2,CREAM,menu,31)
    p.photo(S('board'),(.0,.0,1,1),760,428,620,3170,-4,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('franklin'),(.0,.0,1,1),760,428,1520,3190,3,1.0,border=14,tapes=((0,-1,80),))
    def note(q):q.hand(50,120,'never serve a burnt one.',size=82,col=BIRO,seed=4,w=560);q.hand(50,230,'not ever. C.',size=82,col=BIRO,seed=5,w=560)
    p.slip(2140,3040,640,300,7,(250,240,150),note,37)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(36,36,CW-36,F-36,CANVAS,22,1.)
    p.box(36,36,CW-36,F-36,p.on((60,48,34),TONER),5,22)
    p.draw(lambda d:[d.line((x,62,x+14,62),fill=255,width=3) for x in range(60,CW-60,30)]+[d.line((x,F-62,x+14,F-62),fill=255,width=3) for x in range(60,CW-60,30)],p.on((200,180,140),TONER))
    H=[(80,54,0),(170,40,1),(246,48,2),(330,36,1),(400,46,0)]
    for i,(x,w,t) in enumerate(H):
        top=(70,96,80,104,86)[i]
        p.block(x,top,x+w,174,((40,34,30),(120,82,48),(30,30,34))[t],int(w*.45),1.)
        p.block(x-3,170,x+w+3,192,STEEL,3,1.)
        p.draw(lambda d,x=x,w=w,top=top:[d.ellipse((x+w/2-6,yy-6,x+w/2+6,yy+6),fill=255) for yy in(top+30,top+70)],p.on((210,200,180),TONER))
    if not p.low:p.block(54,190,470,228,(78,62,44),4,1.)
    p.lines([(54,190,470,190),(54,228,470,228)],p.on((200,180,140),TONER),4)
    p.photo(S(c['st']),c['crop'],330,238,262,372,-1.5,c['g'],border=8,credit=False)
    if not p.low:p.block(1050,40,1110,F-40,(150,104,60),6,1.)
    p.box(1050,40,1110,F-40,p.on((70,50,30),TONER),4,6)
    p.block(1036,240,1124,320,(200,200,196),6,1.);p.box(1036,240,1124,320,p.on((90,90,90),TONER),5,6)
    p.text(500,150,'KNIFE ROLL OF','LilitaOne',38,p.on(TAN,TONER),'ls',520)
    p.place(np.ones((170,560,3),np.float32)*np.array([150,214,232],np.float32) if not p.low else np.ones((170,560,3),np.float32)*245,np.ones((170,560),np.float32),760,330,-1.5,.3,5)
    if p.low:p.box(480,245,1040,415,TONER,3,0)
    p.text(500,462,c['n'].upper()+'. DO NOT TOUCH','LilitaOne',36,p.on(TAN,TONER),'ls',520)
def back(p,k,c):
    p.text(60,118,'Your station tonight','Rye',60,RED,'ls',700);p.text(CW-60,112,c['n'],'LilitaOne',40,GRN,'rs',340)
    p.lines([(60,148,CW-60,148)],INK,4)
    job(p,c,60,225,1060,46,'Nunito');p.text(60,510,'Keep it to yourself. Clean as you go.','Nunito',32,GRN,'ls',1060)
BOARD=['Cubano','Medianoche','Yuca fries','Arroz con pollo','Grilled cheese','Aglio e olio','Beignets','Po\' boy','Smoked brisket','Chocolate lava cake','Kettle corn','What is on your plate']
def card(p,n):
    c1=(RED,GRN)[n];c2=(GRN,RED)[n]
    p.place(np.ones((170,1380,3),np.float32)*np.array([150,214,232],np.float32) if not p.low else np.ones((170,1380,3),np.float32)*245,np.ones((170,1380),np.float32),GW/2,170,-1,.3,5)
    if p.low:p.box(140,85,1520,255,TONER,3,0)
    p.hand(GW/2,215,'TWELVE WORD REVIEW','PermanentMarker',100,INK,-1,7+n,1260,'m')
    p.text(GW/2,330,'A GAME FOR TWO. ONE WRITES LIKE A CRITIC, ONE GUESSES THE DISH','LilitaOne',38,c1,'ms',1500)
    p.para(110,420,'Secretly pick a dish off the board. Review it in exactly twelve words, one to a line, without naming it or its city. Your partner gets three guesses: right first time is 3 points, then 2, then 1. Swap. Be harsh, be kind, but be a critic.','Nunito',42,1440,INK,1.3,wt=500)
    y0=680;p.box(110,y0,1550,y0+400,INK,4,10)
    p.text(140,y0+64,'TODAY\'S BOARD','LilitaOne',46,c1,'ls',500)
    for i,t in enumerate(BOARD):
        x=150+i//6*720;y=y0+126+i%6*50
        p.text(x,y,str(i+1),'LilitaOne',40,c2,'ls');p.text(x+70,y,t,'Nunito',40,INK,'ls',600,wt=600)
    y=1110;p.text(110,y+40,'CUBANOS FOR THE FOOD, OUT OF FIVE','LilitaOne',40,c1,'ls',1000)
    p.lines([(110,y+70,1550,y+70)],INK,3)
    for i in(0,1):
        p.lines([(DISH['x'],DISH['y'][i]+16,DISH['x']+DISH['w'],DISH['y'][i]+16)],(190,180,170),2)
        for q in range(5):cubano(p,900+q*140,DISH['y'][i]-14,1.15)
    p.lines([(110,1400,1550,1400)],INK,3)
    for r in range(4):
        y=1416+r*215
        p.text(110,y+56,'ROUND '+str(r+1),'LilitaOne',42,c1,'ls',210)
        p.text(110,y+118,'GUESSES','Nunito',28,INK,'ls',200,wt=800)
        for g in range(3):p.box(110+g*62,y+132,162+g*62,y+184,INK,3,4)
        for j in range(12):
            x=330+j%4*285;yy=y+(j//4)*62+64
            p.lines([(x+44,yy,x+262,yy)],INK,3);p.text(x+30,yy-4,str(j+1),'Nunito',28,(120,110,100),'rs',wt=700)
        p.text(1510,y+50,'PTS','Nunito',28,INK,'ms',wt=800);p.box(1470,y+64,1550,y+144,INK,4,6)
        if r<3:p.lines([(110,y+211,1550,y+211)],(200,190,175),2)
    p.text(GW/2,2350,'Most points picks the film. Fewest points cleans the flat top.','Nunito',40,INK,'ms',1480,wt=700)
IST=['truck','board','plancha','franklin','line','bbq'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['extra pickles, please','come hungry','cooked to order','we post where we park','yes, chef','save room for dessert']
def invite(k):
    p=Page(IW,IH,(246,214,150),640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    sun(p,540,-200,2600,32,ORG,(246,214,150),(0,0,IW,IH))
    p.block(40,70,1040,120,STEEL,10,1.);p.lines([(40,118,1040,118)],(110,114,118),4)
    def tk(q):
        q.text(450,120,'EL JEFE','Rye',92,RED,'ms',760);q.text(450,175,'CUBANOS. FOOD TRUCK','LilitaOne',36,GRN,'ms',760)
        q.lines([(40,210,860,210)],INK,3)
        q.text(40,265,'ORDER '+str(101+k),'VT323',58,INK,'ls');q.text(860,265,'DINE IN','VT323',58,INK,'rs')
        q.photo(S(IST[k]),ICR[k],760,428,450,560,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=10)
        for i,(a,b) in enumerate((('1','Dinner and a film'),('1','Cubano, pressed'),('1','Seat at the table'))):
            y=870+i*62;q.text(40,y,a,'VT323',56,INK,'ls');q.text(110,y,b,'VT323',56,INK,'ls',720)
        q.lines([(40,1080,860,1080)],INK,3,);q.text(40,1140,'FOR','VT323',52,INK,'ls')
        q.lines([(120,1170,860,1170)],INK,3)
        q.text(450,1240,'COOKING AS '+CAST[k]['n'].upper(),'LilitaOne',36,RED,'ms',800)
        for y,s in((1330,'HOST'),(1432,'WHEN')):q.text(40,y,s,'VT323',52,INK,'ls');q.lines([(200,y+14,860,y+14)],INK,3)
        q.hand(450,1560,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,760,'m')
    p.slip(540,980,900,1640,(0,-.6,.5,-.4,.6,-.5)[k],(252,252,246),tk,70+k,torn=True)
    p.block(500,90,580,200,(120,124,128),8,1.)
    return p
TABLE=(42,40,58);ORDER='cubano|aglio|grilled cheese|beignet|lava|mojito|yuca'
META={'host':'the chef with the truck','door':('Door sign: the kitchen is open','Kitchen\'s open: say behind when you pass, answer yes, chef, clean as you go, and nothing burnt leaves the window. Chef tonight.'),'show':('The El Jefe food truck menu','The El Jefe menu: Cubanos and medianoches at $7, yuca fries, arroz con pollo, and the road specials from Miami to New Orleans to Austin to Los Angeles'),'place':('Knife roll place cards with a secret job','Six canvas knife rolls with a photo in the pocket, the name on masking tape and a secret job on the back'),'game':('Twelve word review','Pick a dish off the board, review it like a critic in twelve words, your partner guesses it, then Cubanos for the food'),'whole':'The Chef kit laid out flat: the kitchen\'s open door sign, the El Jefe menu, knife roll place cards, a twelve word review card and a food truck order ticket invite','inside':['A kitchen\'s open sign for the door','The El Jefe food truck menu','A knife roll and a secret job for each guest','A twelve word review card for every two guests','A food truck order ticket for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
