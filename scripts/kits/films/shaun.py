"""Shaun of the Dead (2004). A London electrical shop salesman with no plan finally makes one: get his mum, get his girlfriend, and wait it out at his local, the Winchester.
Showpiece: Ed's bar tab at the Winchester, with Shaun's plan on a beer mat. Door: the Winchester's pub sign. Place: a Winchester beer mat. Game: a pub quiz, answers upside down. Invite: a note stuck on the fridge."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Shaun of the Dead (2004)";KEY='shaun-of-the-dead-2004';PRE='sd'
STILLS={
 'shaun':(12,),
 'ed':(10,),
 'liz':(49,),
 'gang':(0,),
 'yvonne':(23,),
 'bar':(4,),
 'table':(25,),
 'shed':(30,),
 'sofa':(44,),
 'garden':(43,),
 'phone':(48,),
 'jukebox':(31,)
}
CREDIT="Shaun of the Dead (2004), Universal Pictures. Still via TMDB.";SHORT='Shaun of the Dead (2004). Still via TMDB.'
INK=(30,24,22);OX=(112,28,34);DOX=(70,18,22);DGRN=(30,58,44);BRASS=(198,158,74);CREAM=(246,238,216);TIE=(178,32,38);SLATE=(38,46,44);CHALK=(240,238,228);WOOD=(92,58,40)
S=lambda i:f'sd-{i}'
CAST=[dict(n='Shaun',st='shaun',crop=(0.25,0,0.67,0.75),g=1.05,role='THE ONE WITH A PLAN',job='You are 29 and your life is about to sort itself out, any day now. Make one big plan out loud. Get a round in for the table, even if it is water.'),
 dict(n='Ed',st='ed',crop=(0.18,0.0,0.62,0.78),g=1.15,role='THE REGULAR',job='You are Shaun\'s best mate and you are very comfortable. Offer everyone a peanut. Do one orangutan impression, when nobody has asked.'),
 dict(n='Liz',st='liz',crop=(0.52,0.0,0.925,0.72),g=1.05,role='THE GIRLFRIEND',job='You would like Shaun to make an effort, just once. Ask someone where they would take you for dinner. Sigh warmly at the answer.'),
 dict(n='David',st='gang',crop=(0.33,0.0,0.555,0.4),g=1.05,role='THE FLATMATE',job='You live with Liz and you have opinions about everything. Correct one small fact per course. Disagree with any plan you hear.'),
 dict(n='Dianne',st='gang',crop=(0.08,0.0,0.305,0.4),g=1.05,role='THE ACTRESS',job='You are an actress and you are always rehearsing. Teach the table how to look natural. Stay in character, whatever happens.'),
 dict(n='Yvonne',st='yvonne',crop=(0.36,0.0,0.74,0.68),g=1.05,role='THE OLD FRIEND',job='You are an old friend of Shaun\'s and life is going very well, thank you. Mention your friends, who all sound oddly familiar.')]
stock=lambda k:CREAM
NAME=dict(x=580,y=300,w=540,s=116)
GSTOCK=[CREAM,(238,236,228)]
DISH=dict(x=150,y=(1990,2085),w=560,s=40)
FIELDS=dict(guest=dict(x=300,y=955,w=600,s=104,f='felt',rot=-2,col=[30,24,22]),host=dict(x=330,y=1340,w=540,s=74,rot=-1),day=dict(x=330,y=1470,w=300,s=74,rot=-1),time=dict(x=740,y=1470,w=200,s=74,rot=-1))
def solid(p,fn,fill,edge,w=5):
    if not p.low:p.draw(fn,fill,1.)
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def arc(p,cx,cy,R,t,font,size,col,top=True,span=None):
    """lettering round a circle, over the top or under the bottom"""
    w=[ft(font,size).getlength(c) for c in t];tot=sum(w);a0=-tot/2/R
    x=0
    for c,cw in zip(t,w):
        a=a0+(x+cw/2)/R;x+=cw
        if top:px,py,r=cx+R*np.sin(a),cy-R*np.cos(a),-np.degrees(a)
        else:px,py,r=cx+R*np.sin(a),cy+R*np.cos(a),np.degrees(a)
        if c!=' ':p.text(int(px),int(py),c,font,size,col,'mm',rot=r)
def bat(p,cx,cy,s=1.,rot=0):
    """a cricket bat standing up: the blade, the shoulders and a taped handle"""
    a=np.radians(rot);R=lambda u,v:(cx+u*np.cos(a)-v*np.sin(a),cy+u*np.sin(a)+v*np.cos(a))
    B=[R(-13*s,-10*s),R(13*s,-10*s),R(14*s,46*s),R(8*s,52*s),R(-8*s,52*s),R(-14*s,46*s)]
    solid(p,lambda d:d.polygon(B,fill=255),(222,190,130),INK,3)
    solid(p,lambda d:d.polygon([R(-4*s,-10*s),R(4*s,-10*s),R(4*s,-46*s),R(-4*s,-46*s)],fill=255),p.on(TIE,TONER),INK,3)
def beermat(p,x0,y0,s,st=None,crop=None,g=1.,low=False,photo=True,mono=False):
    """a square Winchester beer mat with round corners, a ring of lettering and a round photo"""
    cx,cy=x0+s/2,y0+s/2
    solid(p,lambda d:d.rounded_rectangle((x0,y0,x0+s,y0+s),s*.1,fill=255),OX,INK,5)
    p.draw(lambda d:d.ellipse((cx-s*.44,cy-s*.44,cx+s*.44,cy+s*.44),outline=255,width=max(3,int(s*.012))),p.on(BRASS,TONER))
    arc(p,cx,cy,s*.37,'THE WINCHESTER','PlayfairSC-Black',s*.075,p.on(CREAM,TONER),True)
    arc(p,cx,cy,s*.37,'LONDON','PlayfairSC-Black',s*.06,p.on(CREAM,TONER),False)
    if photo:
        r=int(s*.27);p.cut(st,crop,2*r,2*r,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,g)
        p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=max(3,int(s*.012))),p.on(BRASS,TONER))
    if mono:p.text(cx,cy+s*.1,'W','PirataOne',s*.42,p.on(BRASS,TONER),'ms');p.text(cx,cy+s*.2,'EST. LONG AGO','PlayfairSC-Black',s*.045,p.on(CREAM,TONER),'ms',sp=4)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (40,30,26),1701,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    solid(p,lambda d:d.rounded_rectangle((170,160,2310,1220),30,fill=255),OX,BRASS,16)
    p.box(220,210,2260,1170,p.on(BRASS,TONER),5,18)
    p.text(1240,420,'THE','PlayfairSC-Black',100,p.on(BRASS,TONER),'ms',800,sp=30)
    p.text(1240,820,'Winchester','PirataOne',390,p.on(CREAM,TONER),'ms',1900)
    p.lines([(560,920,1920,920)],p.on(BRASS,TONER),5)
    p.text(1240,1060,'PUBLIC HOUSE. ALL WELCOME','PlayfairSC-Black',70,p.on(BRASS,TONER),'ms',1800,sp=8)
    p.photo(S('bar'),(.0,.0,1,1),1760,991,1240,1910,1.2,1.08,border=26,tapes=((-.9,-1,-30),(.9,-1,30)))
    p.text(1240,2580,'Your round, I think.','DMSerifDisplay',110,p.on(CREAM,TONER),'ms',2000)
    for i,t in enumerate(('Last orders when we say so.','Mind the jukebox. It is on random.','Cricket bats behind the bar, please.')):p.text(1240,2780+i*112,t,'DMSerifDisplay',82,p.on((230,214,186),TONER),'ms',2100)
    p.text(1240,3260,'SHAUN OF THE DEAD TONIGHT, WITH DINNER','PlayfairSC-Black',72,p.on(BRASS,TONER),'ms',2200,sp=4)
    return p.out('door-black' if low else 'door')
TAB=[('2','Pints of lager','4.40'),('1','Peanuts, offered round','0.60'),('1','Crisps, salt and vinegar','0.55'),('1','Go on the fruit machine','1.00'),('2','Pints of lager','4.40'),('1','Jukebox, three plays','1.00'),('2','Pints of lager','4.40'),('1','Packet of peanuts, again','0.60'),('1','Bloody Mary, first thing','tbc')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else WOOD,1703,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    def tab(q):
        q.text(700,190,'The Winchester','PirataOne',170,q.on(OX,TONER),'ms',1200)
        q.text(700,270,'BAR TAB. PAY AT THE BAR BEFORE CLOSING','PlayfairSC-Black',36,INK,'ms',1240,sp=3)
        q.lines([(80,310,1320,310),(80,322,1320,322)],INK,3)
        q.text(80,410,'NAME ON TAB','Oswald',40,INK,'ls',wt=600,sp=3);q.hand(420,410,'Ed',size=96,col=BIRO,seed=3,w=300);q.text(1320,410,'TAB No. 29','Oswald',40,q.on(TIE,TONER),'rs',wt=600)
        q.lines([(80,450,1320,450)],INK,3)
        for j,h in enumerate(('QTY','ITEM','£')):q.text((80,250,1320)[j],520,h,'Oswald',38,INK,('ls','ls','rs')[j],wt=600,sp=3)
        y=620
        for i,(a,b,c) in enumerate(TAB):
            q.hand(110,y,a,size=80,col=BIRO,seed=20+i,w=80);q.hand(250,y,b.lower(),size=74,col=BIRO,seed=40+i,w=880);q.hand(1310,y,c,size=74,col=BIRO,seed=60+i,w=180,a='r')
            q.lines([(80,y+26,1320,y+26)],(170,160,140),2);y+=118
        q.lines([(80,y,1320,y),(80,y+12,1320,y+12)],INK,3)
        q.text(80,y+110,'TOTAL','Oswald',52,INK,'ls',wt=700,sp=4);q.hand(1310,y+110,'21.35',size=96,col=TIE,seed=88,w=260,a='r')
        q.text(80,y+230,'SETTLED BY','Oswald',40,INK,'ls',wt=600,sp=3);q.hand(420,y+230,'Shaun. again.',size=88,col=BIRO,seed=89,w=700)
        q.stamp('PAID',1080,y+220,-10,90,TIE)
        q.hand(80,y+400,'ed. you owe me. again. shaun',size=70,col=PENCIL,seed=91,w=1200)
    p.slip(880,1400,1400,2240,-2,CREAM,tab,1711)
    p.photo(S('table'),(.0,.0,1,1),760,428,2010,540,4,1.5,border=16,tapes=((0,-1,90),))
    p.photo(S('ed'),(.0,.0,1,1),760,428,2040,1150,-3,1.1,border=16,tapes=((0,-1,86),))
    beermat(p,1690,1580,640,photo=False,mono=True)
    def plan(q):
        q.text(50,100,'THE PLAN','Oswald',56,INK,'ls',wt=700,sp=4)
        for i,t in enumerate(('take car','go to mum\'s','grab liz','the winchester','a nice cold pint','wait for it to blow over')):q.hand(50+(i//3)*640,210+(i%3)*100,f'{i+1}. {t}',size=72,col=BIRO,seed=100+i,w=580)
        q.text(50,610,'"How\'s that for a slice of fried gold?"','DMSerifDisplay',58,INK,'ls',1200)
    p.slip(1020,2930,1340,720,3,(250,246,232),plan,1713)
    p.photo(S('shed'),(.0,.0,1,1),560,315,2090,2860,-4,1.05,border=14,tapes=((0,-1,92),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    beermat(p,36,36,F-72,S(c['st']),c['crop'],c['g'],photo=True)
    p.text(580,190,c['role'],'Oswald',34,p.on(TIE,TONER),'ls',540,wt=600,sp=3)
    p.lines([(580,330,CW-60,330)],INK,3)
    p.text(580,400,c['n'].upper(),'PlayfairSC-Black',42,INK,'ls',540,sp=4)
    p.text(580,458,'Regular at the Winchester','DMSerifDisplay',38,INK,'ls',540)
def back(p,k,c):
    if not p.low:p.block(0,0,26,F,OX,0)
    p.text(80,130,'Between you and the barman','PirataOne',66,p.on(OX,TONER),'ls',720);p.text(CW-60,126,c['n'].upper(),'PlayfairSC-Black',34,INK,'rs',300,sp=3)
    p.lines([(80,160,CW-60,160)],INK,3)
    job(p,c,80,236,1040,48,'DMSerifDisplay')
    p.text(80,505,'Keep it quiet. Have a nice cold pint.','DMSerifDisplay',36,p.on(TIE,TONER),'ls',1040)
QZ=[('What is the name of Shaun and Ed\'s local?','The Winchester'),('What colour is Shaun\'s tie?','Red'),('How many players make a cricket team?','Eleven'),('How many balls make an over in cricket?','Six'),('What is the most you can score with three darts?','180'),('How many pints are in a gallon?','Eight'),('What is the name of Shaun\'s mum?','Barbara'),('What is the name of Shaun\'s stepdad?','Philip'),('What does Shaun sell for a living?','Electrical goods'),('Which city is the film set in?','London')]
def card(p,n):
    c1=(OX,DGRN)[n]
    if not p.low:p.block(80,60,820,470,SLATE,14,1.)
    p.box(80,60,820,470,p.on(WOOD,TONER),14,14)
    p.text(450,230,'Pub Quiz','CaveatBrush',190,p.on(CHALK,TONER),'ms',680)
    p.text(450,330,'TONIGHT AT THE WINCHESTER','Oswald',40,p.on(CHALK,TONER),'ms',680,wt=500,sp=3)
    p.text(450,410,'teams of one. no phones.','CaveatBrush',52,p.on(BRASS,TONER),'ms',680)
    p.para(880,110,'The host reads each question out. You and your partner both write an answer. Swap cards and mark each other with the answers upside down at the foot. A point for each right one.','DMSerifDisplay',40,690,INK,1.3)
    y=590;p.text(90,y,'QUESTION','Oswald',36,c1,'ls',wt=600,sp=3);p.text(1080,y,'YOUR ANSWER','Oswald',36,c1,'ls',wt=600,sp=3);p.text(1570,y,'PT','Oswald',36,c1,'rs',wt=600)
    p.lines([(90,y+20,1570,y+20)],INK,3)
    for i,(q,a) in enumerate(QZ):
        yy=y+100+i*112;p.text(90,yy,f'{i+1}','PlayfairSC-Black',44,c1,'ls')
        p.para(150,yy-30,q,'DMSerifDisplay',40,880,INK,1.12) if width(q,'DMSerifDisplay',40)>880 else p.text(150,yy,q,'DMSerifDisplay',40,INK,'ls')
        p.lines([(1080,yy+8,1450,yy+8)],(130,120,110),2);p.box(1490,yy-44,1570,yy+16,INK,3)
    yy=y+100+10*112-30;p.text(1450,yy,'TOTAL','Oswald',40,INK,'rs',wt=600);p.box(1490,yy-50,1570,yy+16,INK,5)
    y0=1820;p.box(90,y0,1570,2140,INK,4,0)
    p.lines([(90,y0+16,1570,y0+16),(90,2124,1570,2124)],p.on(c1,(120,120,120)),6)
    p.text(130,y0+72,'CRICKET BATS FOR THE FOOD, OUT OF FIVE','Oswald',36,c1,'ls',900,wt=600,sp=3)
    for i in(0,1):
        for q in range(5):bat(p,880+q*150,DISH['y'][i]-14,1.3,90)
    p.text(830,2210,'Most points picks the film. Lowest gets the next round in.','DMSerifDisplay',40,INK,'ms',1480)
    ans='  '.join(f'{i+1}. {a}' for i,(q,a) in enumerate(QZ))
    L=wrap('ANSWERS:  '+ans,'DMSerifDisplay',34,1460)
    for j,l in enumerate(L):p.text(830,2330-j*48,l,'DMSerifDisplay',34,(110,100,92),'ms',rot=180)
IST=['shed','sofa','bar','garden','phone','table'];ICR=[(.0,.0,1,1)]*6;IG=[1.05,1.05,1.08,1.05,1.05,1.5]
INT=['nice cold pint waiting','bring crisps. and peanuts.','flowers for your mum. do not forget','book the table this time','mind the jukebox','pete says keep it down']
def magnet(p,cx,cy,r,col):
    solid(p,lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),col,INK,4)
    if not p.low:p.draw(lambda d:d.ellipse((cx-r*.5,cy-r*.6,cx-r*.1,cy-r*.3),fill=255),(255,255,255),.35)
def invite(k):
    p=Page(IW,IH,(222,226,214),1740+k,tex='Paper001',amt=.25);p.CREDIT=SHORT
    p.lines([(0,90,IW,90)],(170,174,164),5);p.block(1010,300,1050,1500,(196,200,190),14,1.)
    def note(q):
        q.lines([(30,y,870,y) for y in range(330,1460,130)],(160,186,214),2);q.lines([(90,0,90,1500)],(214,120,120),3)
        q.hand(120,180,'gone to the pub. back later.','PatrickHand',64,BIRO,-1,k,720)
        q.text(120,560,'FOR','Oswald',34,INK,'ls',wt=600,sp=3)
        q.hand(120,690,'dinner and a film at ours.','PatrickHand',60,BIRO,-1,k+3,720)
        q.hand(120,820,'you are coming as '+CAST[k]['n']+'.','PatrickHand',60,BIRO,-1,k+5,720)
        q.text(120,950,'FROM','Oswald',34,INK,'ls',wt=600,sp=3);q.text(120,1080,'WHEN','Oswald',34,INK,'ls',wt=600,sp=3)
        q.hand(120,1260,'p.s. '+INT[k],'PatrickHand',56,(150,40,40),-2,k+9,720)
    p.slip(510,1110,900,1460,-1.5,(252,250,242),note,1750+k)
    p.photo(S(IST[k]),ICR[k],640,360,560,240,(2.5,-2,1.5,-2.5,2,-1.5)[k],IG[k],border=12)
    magnet(p,190,440,46,(214,60,52))
    magnet(p,560,80,40,(60,110,170))
    return p
TABLE=(60,34,28);ORDER='pint|cornetto|pie|fry|toffee|nuts|crisps'
META={'host':'the one who books the table','door':('Door sign: the Winchester','The Winchester\'s pub sign over a photo of Shaun at the bar: your round, last orders when we say so, mind the jukebox. Shaun of the Dead tonight.'),'show':('Ed\'s bar tab at the Winchester','Ed\'s tab, number 29: pints of lager, peanuts offered round, a go on the fruit machine, three plays on the jukebox, a Bloody Mary first thing, settled by Shaun again, with Shaun\'s plan on a beer mat'),'place':('Winchester beer mat place cards with a secret job','Six beer mats with a round photo in the middle, and a word from the barman on the back'),'game':('Pub quiz','Ten questions read out at the Winchester, swap and mark with the answers upside down, then cricket bats for the food'),'whole':'The Shaun of the Dead kit laid out flat: the Winchester pub sign, Ed\'s bar tab and the plan, beer mat place cards, a pub quiz card and a note on the fridge invite','inside':['The Winchester\'s pub sign for the door','Ed\'s bar tab and Shaun\'s plan','A beer mat and a secret job for each guest','A pub quiz card for every two guests','A note on the fridge invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
