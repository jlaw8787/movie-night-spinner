"""The Devil Wears Prada (2006). A young journalist takes a job as junior assistant to Miranda Priestly, the feared editor of Runway magazine, and nearly loses herself to it.
Showpiece: Miranda's errands list for the day, ticked, crossed out and coffee stained. Door: a warning that she is on her way up. Place: a coffee cup sleeve with the name in marker. Game: real paint or made up, read to your partner. Invite: a garment rack tag."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Devil Wears Prada (2006)";KEY='the-devil-wears-prada-2006';PRE='dp'
STILLS={
 'andy':(56,),
 'miranda':(72,),
 'emily':(35,),
 'nigel':(28,),
 'nate':(20,),
 'serena':(40,),
 'office':(79,),
 'hands':(73,),
 'closet':(12,),
 'paris':(26,),
 'phone':(67,),
 'rack':(57,),
 'show':(29,),
 'toast':(61,),
 'fitting':(27,)
}
CREDIT="The Devil Wears Prada (2006), 20th Century Fox. Still via TMDB.";SHORT='The Devil Wears Prada (2006). Still via TMDB.'
INK=(24,22,28);PLUM=(84,38,78);CER=(40,104,172);GOLD=(184,148,78);CREAM=(250,247,240);KRAFT=(192,152,106);DKRAFT=(140,104,66);STAIN=(120,80,44);RED=(176,32,36)
S=lambda i:f'dp-{i}'
CAST=[dict(n='Andy Sachs',st='andy',crop=(0.26,0.0,0.74,0.62),g=1.02,role='JUNIOR ASSISTANT',job='You are new and not sure about any of this. Ask one clever question. By dessert, be better dressed than when you arrived.'),
 dict(n='Miranda Priestly',st='miranda',crop=(0.24,0.06,0.66,0.66),g=1.02,role='EDITOR IN CHIEF',job='You never raise your voice. Ask for everything quietly, once. Purse your lips at one dish. End the night by saying: that\'s all.'),
 dict(n='Emily',st='emily',crop=(0.2,0.0,0.76,0.72),g=1.02,role='FIRST ASSISTANT',job='You are the first assistant and you worked very hard for it. Mention Paris at least twice. Tell the newest guest they are doing it wrong, kindly.'),
 dict(n='Nigel',st='nigel',crop=(0.18,0.0,0.62,0.64),g=1.0,role='FASHION',job='You know clothes better than anyone here. Give one guest a quiet note on their outfit, then tell them it works.'),
 dict(n='Nate',st='nate',crop=(0.6,0.06,0.92,0.62),g=1.1,role='THE BOYFRIEND',job='You cook for a living and you like the old Andy. Ask someone if their job is worth it. Offer to make everyone a grilled cheese later.'),
 dict(n='Serena',st='serena',crop=(0.06,0.18,0.42,0.78),g=1.02,role='RUNWAY STAFF',job='You work at the magazine and you have seen it all before. Raise one eyebrow at the menu. Agree with Emily about everything.')]
stock=lambda k:(244,240,232)
NAME=dict(x=560,y=300,w=470,s=118)
GSTOCK=[CREAM,(244,244,246)]
DISH=dict(x=130,y=(2150,2250),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1222,w=600,s=100,f='felt',rot=-1,col=[24,22,28],a='m'),host=dict(x=360,y=1500,w=520,s=70),day=dict(x=360,y=1610,w=300,s=70),time=dict(x=780,y=1610,w=170,s=70))
def solid(p,fn,fill,edge,w=5):
    if not p.low:p.draw(fn,fill,1.)
    im=Image.new('L',(p.W,p.H),0);fn(ImageDraw.Draw(im));m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w));e=np.clip(cv2.dilate(m,kk)-cv2.erode(m,kk),0,1);p.paint(blur(e,.7),p.on(edge,TONER),.95)
def shoe(p,x,y,s=1.,fill=PLUM,edge=INK):
    """a plain stiletto pump in profile, toe to the left. x,y is the toe on the ground. s=1 is 100 wide"""
    P=[(0,0),(1,-7),(8,-15),(22,-21),(36,-23),(46,-21),(58,-26),(70,-35),(82,-48),(91,-57),(98,-58),(100,-52),(98,-44),(92,-40),(80,-34),(64,-21),(48,-9),(30,-2),(12,1)]
    pts=[(x+a*s,y+b*s) for a,b in P]
    p.draw(lambda d:d.polygon([(x+88*s,y-42*s),(x+97*s,y-45*s),(x+93*s,y),(x+89*s,y)],fill=255),p.on(edge,TONER))
    solid(p,lambda d:d.polygon(pts,fill=255),fill,edge,max(3,int(3*s)))
def ring(p,cx,cy,r,op=.22):
    """a coffee cup ring left on the paper"""
    if p.low:return
    im=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(im);d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=16);d.arc((cx-r+10,cy-r+4,cx+r-6,cy+r-10),200,330,fill=255,width=28)
    m=blur(np.asarray(im,np.float32)/255,4)*np.clip(1+.6*noise(p.H,p.W,40,7),0,1.4);p.paint(m,STAIN,op,wear=False)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (232,228,224),2101,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    p.text(1240,250,'A WARNING FROM THE FRONT DESK','JosefinSans',62,p.on(PLUM,TONER),'ms',2000,wt=700,sp=16)
    p.lines([(380,320,2100,320)],INK,4)
    p.text(1240,720,'Gird','AbrilFatface',430,INK,'ms',2100)
    p.text(1240,1110,'your loins.','AbrilFatface',380,INK,'ms',2200)
    p.text(1240,1290,'SHE IS ON HER WAY UP','JosefinSans',84,p.on(CER,TONER),'ms',2000,wt=700,sp=18)
    p.photo(S('office'),(.0,.0,1,1),1900,1068,1240,1990,1.2,1.02,border=26,tapes=((-.92,-1,-32),(.92,-1,32)))
    for i,t in enumerate(('Coats and bags on the assistant\'s desk.','Change your shoes. Fix your face.','Nobody asks her a question twice.')):p.text(1240,2760+i*130,t,'DMSerifDisplay',96,INK,'ms',2100)
    for k in range(6):shoe(p,640+k*210,3240,1.6,(PLUM,CER,PLUM,CER,PLUM,CER)[k] if not low else PLUM)
    p.text(1240,3420,'THE DEVIL WEARS PRADA TONIGHT, WITH DINNER','JosefinSans',68,p.on(PLUM,TONER),'ms',2200,wt=700,sp=10)
    return p.out('door-black' if low else 'door')
ER=[('Coffee. Hot. On the desk before she is.','done. it was hot.',1),
 ('Ten or fifteen skirts, sent up for the run through.','what kind?  do not ask.',1),
 ('A steak for lunch. Ready the second she wants it.','kept warm',1),
 ('The twins\' book that is not out yet. Two copies, bound.','found it. somehow.',1),
 ('Get her home from Miami tonight.','hurricane. all flights grounded.',0),
 ('The Book to the townhouse. Leave it on the table.','do NOT go upstairs',1),
 ('Every name on the guest list for the benefit.','learn the faces too',1),
 ('Pick up the dry cleaning.','and the other dry cleaning',1),
 ('Tell Emily about Paris.','not today',0)]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (70,38,66),2103,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    def memo(q):
        q.text(100,170,'From the desk of','DMSerifDisplay',62,INK,'ls')
        q.text(100,330,'Miranda Priestly','PinyonScript',170,q.on(PLUM,TONER),'ls',1500)
        q.text(2050,180,'TODAY','JosefinSans',54,INK,'rs',wt=700,sp=10);q.text(2050,250,'IN THIS ORDER','JosefinSans',40,q.on(CER,TONER),'rs',wt=700,sp=6)
        q.lines([(100,390,2050,390)],INK,5);q.lines([(100,404,2050,404)],INK,2)
        y=520
        for i,(t,n,ok) in enumerate(ER):
            q.box(100,y-58,164,y+6,INK,5,6)
            if ok:q.strike([(108,y-30),(130,y-2),(172,y-80)],BIRO,10)
            else:q.strike([(108,y-58),(160,y+4)],RED,9);q.strike([(160,y-58),(108,y+4)],RED,9)
            q.text(200,y,t,'CourierPrime-Bold',46,INK,'ls',1840)
            if n:q.hand(260,y+92,n,size=74,col=RED if not ok else BIRO,seed=40+i,w=1500,rot=-.6)
            y+=190
        q.lines([(100,y-40,2050,y-40)],INK,2)
        q.text(1075,y+60,'"By all means, move at a glacial pace.','DMSerifDisplay',62,INK,'ms',1900)
        q.text(1075,y+140,'You know how that thrills me."','DMSerifDisplay',62,INK,'ms',1900)
        q.text(1075,y+220,'MIRANDA PRIESTLY','JosefinSans',38,q.on(PLUM,TONER),'ms',wt=700,sp=8)
        ring(q,1820,520,170)
    p.slip(1240,1370,2150,2600,-1.2,CREAM,memo,2111)
    p.stamp('THAT\'S ALL.',1900,2640,-7,110,RED,'AbrilFatface',None,.8)
    p.photo(S('hands'),(.0,.0,1,1),940,528,700,3030,-3,1.02,border=16,tapes=((0,-1,90),))
    p.photo(S('closet'),(.0,.0,1,1),940,528,1780,3060,3,1.0,border=16,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    T=[(40,70),(CW-40,70),(CW-90,F-50),(90,F-50)]
    solid(p,lambda d:d.polygon(T,fill=255),KRAFT,DKRAFT,6)
    if not p.low:p.lines([(x,74,x+(x-CW/2)*-.09,F-54) for x in range(70,CW-60,26)],DKRAFT,2)
    p.block(70,96,CW-70,140,(232,212,180),0,1.,0) if not p.low else p.lines([(70,140,CW-70,140)],INK,3)
    p.text(CW/2,132,'CAUTION, HOT. ON HER DESK BEFORE SHE IS','JosefinSans',28,INK,'ms',1000,wt=700,sp=2)
    p.block(118,170,468,F-70,(250,248,244),4,1.) if not p.low else p.box(118,170,468,F-70,INK,4,4)
    p.cut(S(c['st']),c['crop'],330,300,293,325,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),0,c['g'])
    p.box(128,175,458,475,INK,3)
    p.lines([(560,320,CW-130,320)],INK,3)
    for j,t in enumerate(('HOT','EXTRA SHOT','NO FOAM')):
        x=560+j*170
        p.box(x,354,x+34,388,INK,4,4)
        if j!=2 or k%2:p.strike([(x+4,370),(x+14,386),(x+38,346)],FELT,7)
    p.text(560,436,'HOT.  EXTRA SHOT.  NO FOAM.','JosefinSans',28,INK,'ls',520,wt=700,sp=1)
    p.text(560,470,'FOR: '+c['n'].upper(),'JosefinSans',30,INK,'ls',520,wt=700,sp=2)
def back(p,k,c):
    p.text(60,130,'Your orders','AbrilFatface',72,p.on(PLUM,TONER),'ls',620);p.text(CW-60,124,c['role'],'JosefinSans',30,INK,'rs',420,wt=700,sp=3)
    p.lines([(60,160,CW-60,160)],INK,4)
    job(p,c,60,236,1060,46,'DMSerifDisplay')
    p.text(60,505,'Do not ask anyone to repeat this. That\'s all.','JosefinSans',30,p.on(CER,TONER),'ls',1060,wt=700,sp=1)
PAINT=[[('Gamboge','R'),('Thornbury green','M'),('Mummy brown','R'),('Calloway blue','M'),('Smalt','R'),('Hanley umber','M'),('Dragon\'s blood','R'),('Payne\'s grey','R'),('Marchmont yellow','M'),('Caput mortuum','R'),('Pewter rose','M'),('Orpiment','R')],
 [('Verdigris','R'),('Gosford grey','M'),('Indian yellow','R'),('Whitlock red','M'),('Lead tin yellow','R'),('Ambrose violet','M'),('Vandyke brown','R'),('Dunmore pink','M'),('Scheele\'s green','R'),('Bishop\'s ochre','M'),('Bone black','R'),('Ferrand blue','M')]]
SW={'Gamboge':(228,155,15),'Thornbury green':(96,120,80),'Mummy brown':(143,75,40),'Calloway blue':(80,120,170),'Smalt':(0,51,153),'Hanley umber':(110,80,50),'Dragon\'s blood':(140,20,20),'Payne\'s grey':(83,104,120),'Marchmont yellow':(236,206,110),'Caput mortuum':(89,39,32),'Pewter rose':(190,150,150),'Orpiment':(232,170,40),
 'Verdigris':(67,179,174),'Gosford grey':(150,150,140),'Indian yellow':(227,168,87),'Whitlock red':(190,60,50),'Lead tin yellow':(236,214,96),'Ambrose violet':(130,100,170),'Vandyke brown':(102,66,40),'Dunmore pink':(230,160,170),'Scheele\'s green':(71,139,51),'Bishop\'s ochre':(200,150,70),'Bone black':(30,28,28),'Ferrand blue':(60,90,140)}
def card(p,n):
    c1=(PLUM,CER)[n];L=PAINT[n]
    p.text(90,250,'Real paint,','AbrilFatface',150,INK,'ls',1100);p.text(90,410,'or made up?','AbrilFatface',150,c1,'ls',1100)
    p.text(1570,200,'CARD '+'AB'[n],'JosefinSans',40,INK,'rs',wt=700,sp=10)
    p.lines([(90,480,1570,480)],INK,4)
    p.para(90,560,'For two. Keep this card hidden. Read each name to your partner. They say real or made up, you tick their answer. Every real one is an old painter\'s colour. The key runs up the right edge.','DMSerifDisplay',44,1360,INK,1.3)
    y0=900
    for i,(nm,a) in enumerate(L):
        col,row=i//6,i%6;x=90+col*700;y=y0+row*170
        if not p.low:p.block(x,y,x+110,y+110,SW[nm],6,1.)
        p.box(x,y,x+110,y+110,INK,3,6)
        p.text(x+140,y+52,f'{i+1}. {nm}','DMSerifDisplay',46,INK,'ls',380)
        for j,t in enumerate(('REAL','MADE UP')):
            xx=x+140+j*170;p.box(xx,y+72,xx+34,y+106,INK,3,4);p.text(xx+46,y+102,t,'JosefinSans',28,INK,'ls',wt=700)
    K='   '.join(f'{i+1} {a}' for i,(nm,a) in enumerate(L))
    p.lines([(1480,880,1480,1930)],(150,150,150),2)
    p.text(1530,1920,'KEY. R REAL, M MADE UP','JosefinSans',30,INK,'ls',1040,rot=90,wt=700)
    p.text(1580,1920,K,'CourierPrime-Bold',40,INK,'ls',1040,rot=90)
    p.text(90,1990,'One nod for every right answer. Twelve right is the one actual smile.','DMSerifDisplay',40,INK,'ls',1480)
    p.box(90,2060,1570,2320,INK,4,14)
    p.text(130,2105,'STILETTOS FOR THE FOOD, OUT OF FIVE','JosefinSans',30,c1,'ls',600,wt=700,sp=3)
    for i in(0,1):
        for q in range(5):shoe(p,830+q*140,DISH['y'][i]+6,1.0,c1)
IST=['paris','phone','rack','show','toast','fitting'];ICR=[(.0,.0,1,1),(.1,.0,.9,.8),(.0,.0,1,1),(.0,.0,1,1),(.0,.1,1,.9),(.0,.0,1,1)];IG=[1.0,1.02,1.02,1.02,1.15,1.02]
INT=['no florals for spring','cerulean is not just blue','one look each','the run through moved up','dress for paris','the closet is open']
def invite(k):
    p=Page(IW,IH,(226,224,228),2140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(0,96,IW,118,(160,162,168),0,1.);p.lines([(0,96,IW,96),(0,118,IW,118)],INK,3)
    for x in(130,950):p.draw(lambda d,x=x:[d.arc((x-30,70,x+30,150),180,0,fill=255,width=7),d.line((x,150,x-120,240),fill=255,width=7),d.line((x,150,x+120,240),fill=255,width=7),d.line((x-120,240,x+120,240),fill=255,width=7)],INK)
    p.draw(lambda d:[d.arc((510,70,570,150),180,0,fill=255,width=7),d.line((540,150,540,250),fill=255,width=4)],INK)
    T=[(170,300),(470,250),(610,250),(910,300),(910,1840),(170,1840)]
    if not p.low:p.draw(lambda d:d.polygon(T,fill=255),(230,208,160),1.)
    p.draw(lambda d:d.line(T+T[:1],fill=255,width=5),INK)
    p.draw(lambda d:d.ellipse((515,265,565,315),outline=255,width=8),INK)
    p.text(540,410,'LOOK '+str(k+1)+' OF 6','JosefinSans',40,p.on(PLUM,TONER),'ms',640,wt=700,sp=12)
    p.text(540,530,'Dinner','AbrilFatface',120,INK,'ms',660)
    p.text(540,600,'AND A FILM. FITTING AT THE HOST\'S','JosefinSans',30,INK,'ms',680,wt=700,sp=3)
    p.photo(S(IST[k]),ICR[k],620,350,540,840,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,1080,'Wear it like you mean it.','DMSerifDisplay',46,INK,'ms',680)
    p.lines([(240,1250,840,1250)],INK,3)
    p.text(540,1320,'STYLED AS '+CAST[k]['n'].upper(),'JosefinSans',34,p.on(CER,TONER),'ms',680,wt=700,sp=3)
    for y,s in((1500,'HOST'),(1610,'WHEN')):p.text(220,y,s,'JosefinSans',30,INK,'ls',130,wt=700);p.lines([(360,y+16,860,y+16)],INK,2)
    p.hand(540,1740,INT[k],'WaitingfortheSunrise',46,PENCIL,.5,k,640,'m')
    return p
TABLE=(56,32,54);ORDER='steak|martini|tart|grilled cheese|tarragon|canap|crudit'
META={'host':'the one who is never late','door':('Door sign: gird your loins','A warning from the front desk: gird your loins, she is on her way up, over Miranda in her office. Coats and bags on the assistant\'s desk, change your shoes, nobody asks her a question twice.'),'show':('Miranda\'s errands list','Today, in this order: coffee, skirts, a steak, the twins\' book, a flight out of a hurricane, the Book to the townhouse, ticked, crossed out and coffee stained, stamped that\'s all'),'place':('Coffee cup sleeve place cards with a secret job','Six coffee cup sleeves with a photo and the guest\'s name in marker, and their orders on the back'),'game':('Real paint or made up','Read twelve colour names to your partner, old painters\' colours mixed with made up ones, with the key up the side and stilettos for the food'),'whole':'The Devil Wears Prada kit laid out flat: the gird your loins door sign, Miranda\'s errands list, coffee cup sleeve place cards, a real paint or made up card and a garment rack tag invite','inside':['A gird your loins warning for the door','Miranda\'s errands list for the day','A coffee cup sleeve and a secret job for each guest','A real paint or made up card for every two guests','A garment rack tag invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
