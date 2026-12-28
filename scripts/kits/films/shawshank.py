"""The Shawshank Redemption (1994). A banker wrongly jailed for murder spends two decades in Shawshank, building a library, keeping a friend and keeping hope.
Showpiece: Andy's letters to the State Senate asking for library money, a tally of six years of weekly letters and the reply with the $200 cheque. Door: the prison visitors' board. Place: a prison number card with a height chart. Game: contraband, trade one for one, values are secret. Invite: a library borrower's card in its book pocket."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Shawshank Redemption (1994)";KEY='the-shawshank-redemption-1994';PRE='ss'
STILLS={
 'andy':(22,),
 'red':(2,),
 'heywood':(34,),
 'warden':(48,),
 'hammer':(46,),
 'beach':(27,),
 'roof':(41,),
 'checkers':(0,),
 'pictures':(12,),
 'library':(32,),
 'harmonica':(10,)
}
CREDIT="The Shawshank Redemption (1994), Castle Rock Entertainment. Still via TMDB.";SHORT='The Shawshank Redemption (1994). Still via TMDB.'
INK=(30,32,36);DENIM=(58,84,116);SLATE=(96,104,104);GRN=(40,66,54);RUST=(158,60,38);CREAM=(244,238,220);MANILA=(232,214,170);SEA=(36,130,160);GOLD=(214,168,84);STONE=(188,186,176);PURPLE=(96,58,128)
S=lambda i:f'ss-{i}'
CAST=[dict(n='Andy Dufresne',st='andy',crop=(0.44,0.04,0.80,0.72),g=1.15,tag='37927',job='You are quiet, patient and very good with money. Offer to do everyone\'s tax return. Ask only for three cold beers apiece for your friends in return.'),
 dict(n='Red',st='red',crop=(0.12,0.04,0.46,0.70),g=1.0,tag='30265',job='You are the one who can get things. The salt, a napkin, seconds: you can get it, for a small fee. Never admit you are glad to be here.'),
 dict(n='Heywood',st='heywood',crop=(0.27,0.08,0.54,0.72),g=1.0,tag='ROOF CREW',job='You are on the roof crew and you have an opinion on every book. Get one famous author\'s name slightly wrong, with total confidence.'),
 dict(n='Warden Norton',st='warden',crop=(0.36,0.16,0.72,0.86),g=1.35,tag='WARDEN',job='You run a very tidy institution. Inspect the table settings. Quote scripture at anyone who reaches across. Keep a close eye on the books.'),
 dict(n='The Rock Hammer',st='hammer',crop=(0.36,0.0,1.0,0.86),g=1.1,tag='CONTRABAND',job='You are six or seven inches long and easy to hide. Spend the night tucked somewhere clever. If anyone finds you, you are for rock collecting.'),
 dict(n='Zihuatanejo',st='beach',crop=(0.52,0.42,0.96,0.96),g=1.0,tag='NO MEMORY',job='You are a warm little town on the Pacific. When dinner gets tense, remind the table you have no memory. Offer everyone a boat to fix up.')]
stock=lambda k:(230,231,224)
NAME=dict(x=470,y=300,w=640,s=112)
GSTOCK=[CREAM,(236,238,232)]
DISH=dict(x=130,y=(858,936),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1100,w=620,s=96,f='felt',rot=-1,col=[30,32,36],a='m'),host=dict(x=370,y=1245,w=520,s=68),day=dict(x=370,y=1335,w=300,s=68),time=dict(x=790,y=1335,w=160,s=68))
def solid(p,fn,fill,edge,w=5):
    """a flat shape: filled in colour, and an ink edge that also prints on the black only version"""
    if not p.low:p.draw(fn,fill,1.)
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def hammer(p,cx,cy,s,fill=(150,150,146),wood=(150,104,62)):
    """a rock hammer: a pointed pick head on a short handle, leaning right"""
    solid(p,lambda d:d.polygon([(cx-4*s,cy-16*s),(cx+4*s,cy-16*s),(cx+5*s,cy+34*s),(cx-5*s,cy+34*s)],fill=255),wood,INK,max(3,int(s*.8)))
    solid(p,lambda d:d.polygon([(cx-24*s,cy-30*s),(cx-10*s,cy-30*s),(cx-6*s,cy-27*s),(cx+8*s,cy-26*s),(cx+30*s,cy-19*s),(cx+8*s,cy-14*s),(cx-6*s,cy-15*s),(cx-10*s,cy-11*s),(cx-24*s,cy-11*s)],fill=255),fill,INK,max(3,int(s*.8)))
def tally(p,x,y,n,col,step=22,h=58,w=4,per=60):
    """n tally marks, gates of five, per marks to a row"""
    L=[];k=0
    while k<n:
        r=k//per;c=k%per;g=c//5;i=c%5;xx=x+g*(5*step+14);yy=y+r*(h+26)
        if i<4:L.append((xx+i*step,yy,xx+i*step+3,yy+h))
        else:L.append((xx-8,yy+h-10,xx+3*step+8,yy+8))
        k+=1
    p.lines(L,col,w)
def door(low):
    p=Page(2480,3508,STONE,511,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    p.block(160,150,2320,990,GRN,10);p.box(200,190,2280,950,p.on(CREAM,TONER),6,6)
    p.text(1240,520,'SHAWSHANK','SairaStencilOne',300,p.on(CREAM,TONER),'ms',1900)
    p.text(1240,700,'STATE PRISON. VISITORS','SairaStencilOne',120,p.on(CREAM,TONER),'ms',1900)
    p.text(1240,860,'DINNER IS SERVED IN THE MESS HALL TONIGHT','Oswald',70,p.on(GOLD,TONER),'ms',1900,wt=500,sp=3)
    for x in(260,2220):p.draw(lambda d,x=x:d.ellipse((x-22,1000-22+60,x+22,1000+22+60),fill=255),INK)
    p.photo(S('roof'),(.0,.0,1,1),1880,1058,1240,1720,-1.2,1.0,border=28,tapes=((-.92,-1,-30),(.92,-1,30)))
    R=('Three cold ones apiece for the whole crew.','Rock hammers and posters stay at the door.','Quiet, please, when the opera comes on.')
    for i,t in enumerate(R):p.text(1240,2520+i*150,t,'IMFell',96,INK,'ms',2100)
    p.lines([(380,2895,2100,2895)],INK,4)
    p.stamp('VISITOR. ADMIT ONE',1240,3010,-2,96,RUST,'SairaStencilOne',None,.8)
    p.text(1240,3300,'THE SHAWSHANK REDEMPTION TONIGHT, WITH DINNER','Oswald',86,p.on(GRN,TONER),'ms',2200,wt=600,sp=3)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(96,74,56) if not low else (250,250,250),513,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def letter(q):
        q.text(80,130,'SHAWSHANK STATE PRISON. THE LIBRARY','SpecialElite',58,INK,'ls',1520)
        q.text(80,200,'Letter number 312, sent with the Friday post','SpecialElite',44,INK,'ls',1520)
        q.lines([(80,232,1620,232)],INK,3)
        q.text(80,320,'To the Honourable Members of the State Senate, Augusta, Maine','SpecialElite',44,INK,'ls',1540)
        B=['Dear Senators,','This is my letter for this week, as promised in my letter of last week, and the week before that.','The prison library is a few shelves of tired books, and a great many men with a great deal of time on their hands.','Any books you can spare, any records, any money at all, would be put to very good use. I will write again next week.','Respectfully,']
        y=410
        for t in B:y=q.para(80,y,t,'SpecialElite',44,1540,INK,1.34)+22
        q.hand(110,y+70,'A. Dufresne',font='NothingYouCouldDo',size=84,col=BIRO,seed=3,w=700)
        q.text(80,y+150,'Assistant librarian','SpecialElite',40,INK,'ls',800)
        yt=y+260;q.text(80,yt,'POSTED SO FAR','Oswald',40,RUST,'ls',800,wt=600,sp=3)
        for r in range(6):q.hand(80,yt+92+r*84,'year '+str(r+1),size=58,col=PENCIL,seed=40+r,w=200)
        tally(q,300,yt+44,312,q.on(PENCIL,TONER),20,54,4,52)
        q.hand(1000,yt+640,'one a week. six years.',size=66,col=PENCIL,seed=60,w=620,rot=-2)
    p.slip(1060,1240,1700,2120,-1.4,CREAM,letter,31)
    def reply(q):
        q.text(60,110,'THE STATE SENATE, AUGUSTA','IMFell',62,INK,'ls',1060)
        q.text(60,170,'Appropriations Committee','IMFell',44,INK,'ls',1060);q.lines([(60,200,1080,200)],INK,3)
        q.para(60,280,'Dear Mr Dufresne, in reply to your many letters, please find enclosed a cheque for two hundred dollars, with a donation of used books and records. The Senate considers the matter closed.','IMFell',44,1020,INK,1.3)
        if not q.low:q.block(60,620,1080,790,(222,236,226),4)
        q.box(60,620,1080,790,q.on(GRN,TONER),3,4)
        q.text(90,680,'PAY  Shawshank Prison Library','CourierPrime-Bold',40,INK,'ls',660);q.text(1050,680,'$200.00','CourierPrime-Bold',52,INK,'rs',300)
        q.text(90,750,'Two hundred dollars and no cents','CourierPrime-Regular',36,INK,'ls',900)
        q.stamp('RECEIVED',850,1060,-8,70,RUST)
        q.hand(70,890,'it only took six years.',size=66,col=PENCIL,seed=70,w=760,rot=-1)
        q.hand(70,975,'two letters a week from now on.',size=66,col=PENCIL,seed=71,w=760,rot=-1)
    p.slip(1620,2800,1160,1160,3.2,(250,250,246),reply,33)
    def card(q):
        q.lines([(0,y,700,y) for y in range(150,460,62)],q.on((150,170,200),(200,200,200)),2);q.lines([(70,0,70,470)],q.on((200,90,90),(170,170,170)),2)
        q.text(100,100,'LIBRARY FUND','Oswald',44,INK,'ls',560,wt=600,sp=2)
        q.hand(100,200,'1959. the senate votes',size=56,col=BIRO,seed=80,w=560);q.hand(100,262,'$500 a year. every year.',size=56,col=BIRO,seed=81,w=560)
        q.hand(100,324,'more books. more records.',size=56,col=BIRO,seed=82,w=560);q.hand(100,386,'still writing.',size=56,col=BIRO,seed=83,w=560)
    p.slip(560,2600,700,470,-4,(250,248,236),card,35)
    p.photo(S('andy'),(.0,.0,1,1),760,428,600,3150,3,1.0,border=14,tapes=((0,-1,88),))
    p.photo(S('library'),(.0,.0,1,1),560,315,2120,430,5,1.05,border=14,tapes=((0,-1,92),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    for i,y in enumerate(range(90,F-20,60)):
        p.lines([(0,y,CW,y)],p.on((150,156,160),(190,190,190)),2 if i%2 else 3)
    for i,y in enumerate(range(90,F-20,120)):p.text(CW-40,y-10,str(7-i),'Oswald',30,p.on(SLATE,TONER),'rs',wt=500)
    p.box(24,24,CW-24,F-24,INK,4,6)
    if not p.low:p.block(64,60,384,402,(250,250,248),2)
    p.box(64,60,384,402,INK,3,2)
    p.cut(S(c['st']),c['crop'],300,322,224,231,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.block(64,412,384,500,INK,4);p.text(224,474,c['tag'],'SairaStencilOne',54,p.on(CREAM,TONER),'ms',290)
    p.text(470,140,'SHAWSHANK STATE PRISON','Oswald',36,p.on(RUST,TONER),'ls',640,wt=600,sp=4)
    p.lines([(470,330,CW-90,330)],INK,3)
    p.text(470,392,c['n'].upper(),'SairaStencilOne',44,INK,'ls',620)
    p.text(470,450,'Admitted for dinner and a film','IMFell',34,INK,'ls',620)
def back(p,k,c):
    p.box(24,24,CW-24,F-24,INK,4,6)
    p.text(64,120,'WHAT YOU DO ON THE INSIDE','SairaStencilOne',46,p.on(RUST,TONER),'ls',720);p.text(CW-64,118,c['n'],'IMFell',40,INK,'rs',360)
    p.lines([(64,150,CW-64,150)],INK,4)
    job(p,c,64,225,1050,48,'IMFell');p.text(64,500,'Keep it to yourself. These walls listen.','IMFell',34,p.on(DENIM,TONER),'ls',1050)
G=['A rock hammer','A Rita Hayworth poster','A harmonica','Three cold beers','A Mozart record','A library book','A postcard, Fort Hancock','A checkers set']
VAL=[[2,5,1,4,2,3,1,6],[6,2,4,1,5,1,3,2]];HOLD=[[0,2,4,6],[1,3,5,7]]
def card(p,n):
    c1=(DENIM,RUST)[n]
    for x0,y0,sx,sy in((60,60,1,1),(GW-60,60,-1,1)):p.lines([(x0,y0,x0+70*sx,y0),(x0,y0,x0,y0+70*sy)],INK,7)
    p.text(110,250,'CONTRABAND','SairaStencilOne',190,INK,'ls',1060)
    p.stamp('FOR TWO',1380,200,9,60,c1,'SairaStencilOne',None,.85)
    p.text(110,334,'Red can get it. You just have to trade for it.','IMFell',52,c1,'ls',1440)
    p.para(110,420,'You each start with four goods, ticked below. What each one is worth to you is on your card, and only your card. Trade one for one, as often as you like, for five minutes. Talk, plead, bluff. Never show your card.','IMFell',44,1440,INK,1.28)
    p.box(100,700,1560,970,INK,4,4)
    p.text(130,756,'MESS HALL REPORT. ROCK HAMMERS FOR THE FOOD, OUT OF FIVE','Oswald',34,c1,'ls',1400,wt=600,sp=2)
    for i in(0,1):
        for q in range(5):hammer(p,880+q*140,DISH['y'][i]-14,1.0)
    y=1050;X=[110,880,1150,1360]
    for i,t in enumerate(('THE GOODS','WORTH TO YOU','AT START','AT END')):p.text(X[i],y,t,'Oswald',36,c1,'ls',300,wt=600,sp=2)
    p.lines([(100,y+24,1560,y+24)],INK,4)
    for r,g in enumerate(G):
        yy=y+112+r*108;p.text(X[0],yy,g,'IMFell',50,INK,'ls',740);p.text(X[1]+90,yy,str(VAL[n][r]),'SairaStencilOne',58,INK,'ms')
        p.box(X[2]+40,yy-56,X[2]+110,yy+14,INK,3);p.box(X[3]+40,yy-56,X[3]+110,yy+14,INK,3)
        if r in HOLD[n]:p.hand(X[2]+48,yy+6,'x',font='PermanentMarker',size=70,col=c1,seed=r,w=60)
        p.lines([(100,yy+34,1560,yy+34)],(170,170,170),2)
    yy=y+112+8*108+30
    p.para(110,yy,'Hold the rock hammer and the poster at the end: five more. That is how you get out.','IMFell',46,1440,INK,1.25)
    p.text(110,yy+190,'YOUR TOTAL','Oswald',46,c1,'ls',400,wt=600,sp=2);p.box(420,yy+120,620,yy+212,INK,5)
    p.text(700,yy+180,'Highest total picks the film.','IMFell',44,INK,'ls',860);p.text(700,yy+240,'Lowest total does the dishes. Quietly.','IMFell',44,INK,'ls',860)
IST=['checkers','roof','pictures','beach','red','andy'];ICR=[(.18,.12,.92,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.0,1.05,1.0,1.0,1.1]
INT=['bring your best checkers face','the beers are on the house','popcorn optional','the Pacific is waiting','I can get you a seat','quiet when the music starts']
def invite(k):
    p=Page(IW,IH,(46,70,58),540+k,tex='Paper006',amt=.45);p.CREDIT=SHORT
    p.text(540,150,'SHAWSHANK PRISON LIBRARY','IMFell',64,CREAM,'ms',900)
    p.text(540,214,'ONE BOOK. ONE DINNER. ONE FILM','Oswald',36,GOLD,'ms',900,wt=500,sp=4)
    p.block(120,270,960,1560,MANILA,4);p.box(120,270,960,1560,(150,120,80),3,4)
    p.text(540,350,'BORROWER\'S CARD','SairaStencilOne',62,INK,'ms',780)
    p.photo(S(IST[k]),ICR[k],660,371,540,600,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(170,880,'Title: Dinner and a film','IMFell',44,INK,'ls',740)
    p.lines([(170,1110,910,1110)],INK,3);p.text(170,1150,'BORROWER, PLAYING AS '+CAST[k]['n'].upper(),'Oswald',30,RUST,'ls',740,wt=600,sp=2)
    for y,s in((1260,'ISSUED BY'),(1350,'DATE DUE')):p.text(170,y,s,'Oswald',30,INK,'ls',190,wt=600,sp=1);p.lines([(370,y+14,910,y+14)],INK,3)
    p.text(735,1350,'AT','Oswald',30,INK,'ls',wt=600)
    p.hand(540,968,INT[k],'WaitingfortheSunrise',48,PENCIL,.5,k,720,'m')
    p.block(90,1440,990,1850,(212,190,140),3);p.box(90,1440,990,1850,(130,104,70),3,3)
    p.draw(lambda d:d.arc((440,1380,640,1500),0,180,fill=255,width=4),(130,104,70))
    p.text(540,1560,'PLEASE RETURN THIS CARD TO THE POCKET','Oswald',36,INK,'ms',820,wt=600,sp=2)
    p.text(540,1640,'Late returns join the roof crew.','IMFell',38,INK,'ms',820)
    p.stamp('LIBRARY',540,1760,-3,64,PURPLE,'SairaStencilOne',None,.75)
    return p
TABLE=(54,60,58);ORDER='ginger beer|rocky road|cornbread|stew|chowder|soup|biscuit'
META={'host':'the man who can get things','door':('Door sign: Shawshank visitors','The Shawshank State Prison visitors board: dinner in the mess hall tonight, three cold ones apiece for the crew, rock hammers and posters stay at the door.'),'show':('Andy\'s letters to the State Senate','Andy\'s letter to the State Senate asking for library money, a tally of one letter a week for six years, the reply with a $200 cheque, and the $500 a year that came in 1959'),'place':('Prison number place cards with a secret job','Six prison number cards with a height chart, a photo and a stencilled number, and a secret job on the back'),'game':('Contraband','A trading game for two: trade one for one, each good is worth something different to each of you, then rock hammers for the food'),'whole':'The Shawshank Redemption kit laid out flat: the visitors door sign, Andy\'s letters to the Senate, prison number place cards, a contraband trading card and a library borrower\'s card invite','inside':['A Shawshank visitors sign for the door','Andy\'s letters to the State Senate','A prison number card and a secret job for each guest','A contraband card for every two guests','A library borrower\'s card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
