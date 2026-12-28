"""Hot Fuzz (2007). London's best police officer is sent to a sleepy Gloucestershire village, where the hanging baskets are perfect and the accidents keep happening.
Showpiece: Sandford's Village of the Year entry form, with a first prize rosette. Door: the village sign. Place: a police pocket notebook page. Game: incident report, write a village crime and the table names the culprit. Invite: the village fete programme."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Hot Fuzz (2007)";KEY='hot-fuzz-2007';PRE='hf'
STILLS={
 'angel':(41,),
 'danny':(30,),
 'skinner':(14,),
 'andes':(45,),
 'swan':(46,),
 'street':(23,0.24,0.0,1,1),
 'cones':(42,),
 'tower':(24,),
 'field':(8,),
 'news':(40,),
 'car':(25,)
}
CREDIT="Hot Fuzz (2007), Universal Pictures. Still via TMDB.";SHORT='Hot Fuzz (2007). Still via TMDB.'
INK=(24,28,40);NAVY=(26,38,72);GRN=(54,104,62);DGRN=(32,70,42);RED=(176,34,40);CREAM=(248,244,230);GOLD=(212,168,58);SKY=(196,220,232);PAPER=(250,248,238);LINE=(150,178,206)
S=lambda i:f'hf-{i}'
CAST=[dict(n='Nicholas Angel',st='angel',crop=(0.37,0.07,0.71,0.68),g=1.1,role='SERGEANT',job='You were the best officer in London, so they sent you here. Order cranberry juice. Point out every tiny rule anyone breaks at the table, politely.'),
 dict(n='Danny Butterman',st='danny',crop=(0.16,0.0,0.84,0.86),g=1.05,role='CONSTABLE',job='You have seen every action film twice. Ask the guest opposite which is better and why. Offer everyone an ice cream, whether or not there is any.'),
 dict(n='Simon Skinner',st='skinner',crop=(0.44,0.0,1,1),g=1.15,role='SUPERMARKET MANAGER',job='You run the supermarket and you smile a great deal. Compliment everyone on their choices. Wait a moment, smiling, before every answer.'),
 dict(n='DS Andy Wainwright',st='andes',crop=(0.5,0.02,0.98,1),g=1.05,role='DETECTIVE SERGEANT',job='You think the new sergeant is a bit much. Roll your eyes at one serious remark per course. Back up the other Andy, always.'),
 dict(n='DC Andy Cartwright',st='andes',crop=(0.02,0.02,0.5,1),g=1.05,role='DETECTIVE CONSTABLE',job='You share a name with your partner and most of your opinions. Agree with the other Andy before he finishes. Ask whether anyone needs a lift.'),
 dict(n='The Swan',st='swan',crop=(0.53,0.42,0.97,0.98),g=1.0,role='WANTED',job='You keep escaping and nobody can catch you. Leave your seat twice during dinner and come back as if nothing happened.')]
stock=lambda k:PAPER
NAME=dict(x=600,y=318,w=520,s=112)
GSTOCK=[CREAM,(240,244,240)]
DISH=dict(x=150,y=(912,1022),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1440,w=640,s=100,f='felt',rot=-1,col=[24,28,40],a='m'),host=dict(x=330,y=1625,w=560,s=70),day=dict(x=330,y=1725,w=300,s=70),time=dict(x=790,y=1725,w=180,s=70))
def solid(p,fn,fill,edge,w=5):
    """a flat shape: filled in colour, and an ink edge that also prints on the black only version"""
    if not p.low:p.draw(fn,fill,1.)
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def swan(p,cx,cy,s,fill=(252,252,250),edge=INK,beak=(226,120,40)):
    """a swan on the water, facing right"""
    t=np.linspace(0,1,24);P=np.array([(cx+14*s,cy-4*s),(cx+40*s,cy-36*s),(cx+8*s,cy-50*s),(cx+22*s,cy-70*s)])
    B=[tuple(((1-u)**3)*P[0]+3*((1-u)**2)*u*P[1]+3*(1-u)*u*u*P[2]+u**3*P[3]) for u in t]
    def body(d):
        d.polygon([(cx-44*s,cy-22*s),(cx-20*s,cy-8*s),(cx+10*s,cy-12*s),(cx+28*s,cy-2*s),(cx+24*s,cy+12*s),(cx-4*s,cy+18*s),(cx-34*s,cy+10*s)],fill=255)
        d.line(B,fill=255,width=int(9*s),joint='curve');d.ellipse((B[-1][0]-7*s,B[-1][1]-6*s,B[-1][0]+7*s,B[-1][1]+6*s),fill=255)
    solid(p,body,fill,edge,max(3,int(s*1.6)))
    hx,hy=B[-1];solid(p,lambda d:d.polygon([(hx+4*s,hy-4*s),(hx+20*s,hy+3*s),(hx+4*s,hy+5*s)],fill=255),beak,edge,3)
    p.draw(lambda d:d.ellipse((hx-2*s,hy-3*s,hx+2*s,hy+1*s),fill=255),edge)
def rosette(p,cx,cy,r):
    """a first prize rosette: ribbon tails, a pleated ring and a centre button"""
    for a,c in((-18,RED),(14,(150,26,30))):
        x=cx+np.sin(np.radians(a))*r*1.6;y=cy+r*1.9
        solid(p,lambda d,x=x,y=y:d.polygon([(cx-r*.28+a*2,cy),(cx+r*.28+a*2,cy),(x+r*.32,y),(x,y-r*.3),(x-r*.32,y)],fill=255),c,INK,4)
    n=28;P=[(cx+(r if i%2 else r*.82)*np.cos(2*np.pi*i/(2*n)),cy+(r if i%2 else r*.82)*np.sin(2*np.pi*i/(2*n))) for i in range(2*n)]
    solid(p,lambda d:d.polygon(P,fill=255),RED,INK,4)
    solid(p,lambda d:d.ellipse((cx-r*.62,cy-r*.62,cx+r*.62,cy+r*.62),fill=255),GOLD,INK,4)
    p.text(cx,cy-r*.12,'FIRST','IMFellSC',r*.26,p.on(INK,TONER),'ms')
    p.text(cx,cy+r*.24,'PRIZE','IMFellSC',r*.26,p.on(INK,TONER),'ms')
def bunting(p,x0,x1,y,sag,n,cols,size=60):
    xs=np.linspace(x0,x1,n+1);Y=lambda x:y+sag*(1-((x-(x0+x1)/2)/((x1-x0)/2))**2)
    p.lines([(xs[i],Y(xs[i]),xs[i+1],Y(xs[i+1])) for i in range(n)],INK,4)
    for i in range(n):
        a,b=xs[i]+6,xs[i+1]-6;m=(a+b)/2
        solid(p,lambda d,a=a,b=b,m=m:d.polygon([(a,Y(a)+3),(b,Y(b)+3),(m,Y(m)+size*1.3)],fill=255),cols[i%len(cols)],INK,3)
def checks(p,x0,y0,x1,y1,s):
    """Sillitoe check, the black and white squares on a police hat band"""
    if not p.low:p.block(x0,y0,x1,y1,(250,250,248),0,1.)
    def f(d):
        for i,y in enumerate(range(int(y0),int(y1),s)):
            for j,x in enumerate(range(int(x0),int(x1),s)):
                if (i+j)%2==0:d.rectangle((x,y,min(x+s,x1),min(y+s,y1)),fill=255)
    p.draw(f,INK,1.);p.box(x0,y0,x1,y1,INK,4)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (214,226,206),1601,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.block(200,170,2280,1330,(252,252,250),36,1.);p.box(200,170,2280,1330,INK,14,36);p.box(240,210,2240,1290,INK,5,22)
    p.text(1240,460,'WELCOME TO','Oswald',96,INK,'ms',1700,wt=500,sp=14)
    p.text(1240,820,'SANDFORD','AbrilFatface',380,INK,'ms',1880)
    p.lines([(520,900,1960,900)],INK,5)
    p.text(1240,1030,'VILLAGE OF THE YEAR','IMFellSC',110,p.on(DGRN,TONER),'ms',1800)
    p.text(1240,1180,'Please drive carefully','IMFell',88,INK,'ms',1800)
    for x in(560,1920):p.block(x-40,1330,x+40,1560,(90,90,96),6,1.)
    p.photo(S('street'),(.0,.0,1,1),1800,1300,1240,2290,-1.2,1.05,border=24,tapes=((-.9,-1,-30),(.9,-1,30)))
    for i,t in enumerate(('Swans have right of way.','Hanging baskets are watered daily. Do not touch.','Report anything suspicious. Anything at all.')):p.text(1240,3100+i*100,t,'IMFell',78,INK,'ms',2100)
    p.text(1240,3440,'HOT FUZZ TONIGHT, WITH DINNER','Oswald',74,p.on(NAVY,TONER),'ms',2200,wt=600,sp=8)
    return p.out('door-black' if low else 'door')
FORM=[('Name of village','sandford'),('County','gloucestershire'),('Entered on behalf of','the neighbourhood watch alliance'),('Hanging baskets on the high street','three hundred and twelve'),('Litter found on inspection','none. we looked twice.'),('Crime this year','practically none to speak of'),('Living statues','one. being moved along.'),('Swans','one. returned, eventually.'),('New arrivals','a sergeant from london. very keen.')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (122,152,112),1603,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    def form(q):
        q.box(40,40,1960,2500,INK,5,0);q.box(60,60,1940,2480,INK,2,0)
        q.text(1000,210,'VILLAGE OF THE YEAR','IMFellSC',150,INK,'ms',1700)
        q.text(1000,300,'ENTRY FORM. PLEASE COMPLETE IN INK AND RETURN TO THE ADJUDICATORS','Oswald',40,INK,'ms',1760,wt=500)
        q.lines([(120,340,1880,340)],INK,4)
        y=430
        for i,(a,b) in enumerate(FORM):
            q.text(130,y,f'{i+1}. {a}','IMFell',52,INK,'ls',760)
            q.lines([(900,y+12,1860,y+12)],(120,120,120),2);q.hand(920,y,b,size=80,col=BIRO,seed=10+i,w=920)
            y+=118
        q.text(130,y+20,'Categories entered','IMFell',52,INK,'ls',800)
        for j,t in enumerate(('Best kept village','Best hanging baskets','Tidiest churchyard','Safest streets')):
            x=130+(j%2)*900;yy=y+120+(j//2)*92
            q.box(x,yy-50,x+56,yy+6,INK,4);q.text(x+90,yy,t,'IMFell',52,INK,'ls',720)
            q.strike([(x+8,yy-22),(x+24,yy),(x+64,yy-66)],BIRO,10)
        y+=330
        q.text(130,y,'I confirm Sandford is the tidiest, friendliest and safest village in the county.','IMFell',46,INK,'ls',1740)
        q.text(130,y+130,'Signed','IMFell',52,INK,'ls');q.lines([(330,y+140,1000,y+140)],INK,2);q.hand(350,y+120,'F. Butterman, Inspector',size=84,col=BIRO,seed=40,w=640)
        q.text(1060,y+130,'Motto','IMFell',52,INK,'ls')
        q.stamp('THE GREATER GOOD',1590,y+100,-5,58,RED,'Oswald',600)
        y+=240;q.box(120,y,1880,2440,INK,3,0);q.text(150,y+80,'FOR THE ADJUDICATORS ONLY','Oswald',40,INK,'ls',800,wt=600,sp=4)
        q.text(150,y+200,'Date of visit','IMFell',48,INK,'ls');q.lines([(480,y+210,1300,y+210)],(120,120,120),2)
        q.text(150,y+320,'Result','IMFell',48,INK,'ls');q.lines([(480,y+330,1300,y+330)],(120,120,120),2);q.hand(500,y+312,'winner. again.',size=80,col=RED,seed=77,w=680)
        rosette(q,1640,y+150,140)
    p.slip(1240,1420,2000,2540,-1.2,CREAM,form,1611)
    p.photo(S('swan'),(.0,.0,1,1),860,484,700,3080,-3,1.05,border=16,tapes=((0,-1,90),))
    p.photo(S('cones'),(.0,.0,1,1),860,484,1760,3110,3,1.05,border=16,tapes=((0,-1,84),))
    return p.out('show-black' if low else 'show')
def rings(p,y,col=INK):
    for x in range(70,CW-40,64):
        p.draw(lambda d,x=x:d.ellipse((x-11,y+20,x+11,y+42),fill=255),(70,70,74))
        p.draw(lambda d,x=x:d.arc((x-14,y-14,x+14,y+44),190,350,fill=255,width=7),col)
def page(p):
    p.lines([(40,y,CW-40,y) for y in range(160,F-20,64)],p.on(LINE,(170,170,170)),2)
    p.lines([(120,90,120,F-20)],p.on((214,110,110),(150,150,150)),3)
    rings(p,40)
def front(p,k,c):
    page(p)
    p.photo(S(c['st']),c['crop'],300,300,330,330,(-4,3,-3,4,-3,3)[k],c['g'],border=12,credit=False,tapes=((-.85,-1,-35),))
    p.text(600,215,c['role'],'Oswald',34,p.on(NAVY,TONER),'ls',520,wt=600,sp=3)
    p.lines([(600,342,CW-70,342)],INK,3)
    p.text(600,410,c['n'].upper(),'CourierPrime-Bold',36,INK,'ls',520)
    p.text(600,462,'Sandford, Gloucestershire','IMFell',36,INK,'ls',520)
def back(p,k,c):
    page(p)
    p.text(160,140,'YOUR ORDERS','Oswald',56,p.on(NAVY,TONER),'ls',600,wt=600,sp=4);p.text(CW-60,136,c['n'],'IMFell',40,INK,'rs',420)
    job(p,c,160,222,950,46,'CourierPrime-Regular',INK,1.36)
    p.text(160,500,'Keep this in your notebook. The whole village is watching.','IMFell',34,p.on(RED,TONER),'ls',960)
OFF=['a hanging basket went missing','the swan got out again','a hedge was cut too short','the cake was not homemade','singing after ten o\'clock','parked on the village green']
WHERE=['The Crown','the castle','the church fete','the supermarket','the model village','the high street']
def card(p,n):
    c1=(NAVY,RED)[n];c2=(RED,NAVY)[n]
    checks(p,0,0,64,GH,32)
    p.text(130,200,'INCIDENT REPORT','Oswald',150,c1,'ls',1440,wt=700)
    p.text(130,270,'SANDFORD POLICE. FOR TWO, OR THE WHOLE TABLE','Oswald',40,INK,'ls',1440,wt=500,sp=3)
    p.para(130,350,'Make up a small village crime that someone at this table might have done. Fill in the report, but do not name them. Read it out. On three, everyone points at the culprit.','IMFell',46,1430,INK,1.3)
    p.para(130,560,'You score one for every right guess. Each right guesser scores one too. If the whole table gets it, nobody scores: too easy.','IMFell',46,1430,c2,1.3)
    p.box(130,760,1580,1070,INK,4,0)
    p.text(150,830,'SWANS FOR THE FOOD, OUT OF FIVE','Oswald',38,c1,'ls',900,wt=600,sp=2)
    for i in(0,1):
        for q in range(5):swan(p,860+q*145,DISH['y'][i]-6,1.0)
    y=1110;p.text(130,y+50,'THE REPORT','Oswald',52,c1,'ls',600,wt=700,sp=4);p.lines([(130,y+76,1580,y+76)],INK,4)
    y+=160;p.text(130,y,'Offence. Circle one, or write your own:','IMFell',42,INK,'ls',1400)
    for j,t in enumerate(OFF):p.text(160+(j%2)*720,y+80+(j//2)*70,t,'IMFell',42,INK,'ls',680)
    y+=330;p.text(130,y,'Where:','IMFell',42,INK,'ls')
    for j,t in enumerate(WHERE):p.text(300+(j%3)*430,y+(j//3)*70,t,'IMFell',42,INK,'ls',400)
    y+=170
    for j in range(3):p.text(130,y+j*92,f'Clue {j+1}','IMFell',42,INK,'ls');p.lines([(330,y+j*92+10,1580,y+j*92+10)],(120,120,120),2)
    y+=300;p.text(130,y+20,'ROUND','Oswald',36,c1,'ls',wt=600)
    for r in range(6):x=380+r*200;p.text(x+75,y+20,str(r+1),'Oswald',40,INK,'ms',wt=600);p.box(x,y+40,x+150,y+130,INK,3)
    p.text(130,y+100,'SCORE','Oswald',36,c1,'ls',wt=600)
    p.text(130,y+215,'Highest score picks the film. The culprit with most votes does the washing up.','IMFell',40,INK,'ls',1440)
IST=['street','swan','cones','angel','skinner','andes'];ICR=[(.0,.0,1,1)]*6;IG=[1.05,1.0,1.05,1.1,1.15,1.05]
INT=['the swan is still at large','bring a cake for judging','tombola tickets at the door','no living statues, please','hanging baskets are not prizes','lemonade on the lawn']
def invite(k):
    p=Page(IW,IH,(200,222,232),1640+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(70,150,1010,1860,CREAM,8,1.);p.box(100,180,980,1830,GRN,5,4)
    bunting(p,-20,1100,60,70,9,[RED,(250,250,248),NAVY,GOLD,GRN],56)
    p.text(540,300,'SANDFORD','IMFellSC',70,INK,'ms',800,sp=10)
    p.text(540,440,'SUMMER FETE','AbrilFatface',120,p.on(RED,TONER),'ms',820)
    p.text(540,505,'PROGRAMME OF EVENTS','Oswald',40,INK,'ms',800,wt=500,sp=6)
    p.photo(S(IST[k]),ICR[k],720,405,540,760,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    for i,(t,e) in enumerate((('7.00','Dinner in the marquee'),('8.00','Hot Fuzz on the big screen'),('9.45','Judging of the puddings'))):
        y=1060+i*74;p.text(170,y,t,'Oswald',42,p.on(GRN,TONER),'ls',wt=600);p.text(300,y,e,'IMFell',46,INK,'ls',620)
    p.hand(540,1310,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,720,'m')
    p.lines([(220,1460,860,1460)],INK,3)
    p.text(540,1530,'APPEARING AS '+CAST[k]['n'].upper(),'Oswald',36,RED,'ms',780,wt=600)
    for y,s in((1625,'HOST'),(1725,'WHEN')):p.text(170,y,s,'Oswald',32,INK,'ls',140,wt=600);p.lines([(320,y+16,900,y+16)],INK,3)
    return p
TABLE=(52,80,56);ORDER='cornetto|cranberry|ploughman|pie|scotch|rarebit'
META={'host':'the sergeant from London','door':('Door sign: welcome to Sandford','The village sign for Sandford, Village of the Year, over the high street under its bunting: swans have right of way, hanging baskets are watered daily. Hot Fuzz tonight.'),'show':('Sandford\'s Village of the Year entry form','The Village of the Year entry form, filled in by the Neighbourhood Watch Alliance: 312 hanging baskets, no litter, practically no crime, one swan returned eventually, stamped The Greater Good, with a first prize rosette'),'place':('Police notebook place cards with a secret job','Six pocket notebook pages with a taped photo and the guest\'s name, and their orders on the back'),'game':('Incident report','Make up a village crime about someone at the table, give three clues, everyone points at the culprit, then swans for the food'),'whole':'The Hot Fuzz kit laid out flat: the Sandford village sign, the Village of the Year entry form, police notebook place cards, an incident report card and a summer fete programme invite','inside':['A Sandford village sign for the door','The Village of the Year entry form','A notebook page and secret orders for each guest','An incident report card for every two guests','A summer fete programme invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
