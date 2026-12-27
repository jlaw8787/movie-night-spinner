"""Beetlejuice (1988). A dinner party in a house that is already taken. Whatever you do, do not say his name three times.
Showpiece: the afterlife waiting room ticket and form. Door: the haunted house sign. Place: headstones. Game: summon me, secret words. Invite: a mourning card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='Beetlejuice (1988)';KEY='beetlejuice-1988';PRE='beetlejuice'
STILLS={
 'bj':(78,),
 'lydia':(74,),
 'couple':(28,),
 'delia':(19,),
 'worm':(60,),
 'wait':(12,),
 'couch':(13,),
 'book':(16,),
 'model':(32,),
 'camera':(62,),
 'otho':(56,)
}
CREDIT='Beetlejuice (1988), Warner Bros. Still via TMDB.';SHORT='Beetlejuice (1988). Still via TMDB.'
INK=(24,22,26);PUR=(96,52,140);LIME=(140,190,40);OR=(226,110,40);STONE=(206,204,198);PAPER=(244,242,236);GRN=(196,214,186)
S=lambda i:f'beetlejuice-{i}'
CAST=[dict(n='Beetlejuice',st='bj',crop=(0.22,0.0,0.72,1),g=1.05,job='You are the ghost with the most. Offer to sort out anyone\'s problems. Charge them for it. Never say your own name.'),
 dict(n='Lydia Deetz',st='lydia',crop=(0.15,0.0,0.75,1),g=1.1,job='You are strange and unusual. Take photos of things nobody else can see. Be the only one who talks to the ghosts.'),
 dict(n='Barbara Maitland',st='couple',crop=(0.12,0.0,0.52,1),g=1.05,job='You are very new at being scary. Pull one face at the table. Apologise for it straight away.'),
 dict(n='Adam Maitland',st='couple',crop=(0.48,0.0,0.92,1),g=1.05,job='You love a tiny model. Build something small out of whatever is on the table. Read the instructions out loud.'),
 dict(n='Delia Deetz',st='delia',crop=(0.3,0.0,0.85,1),g=1.1,job='You are an artist. Rearrange the table so it is more you. Call one dish a statement.'),
 dict(n='The Sandworm',st='worm',crop=(0.0,0.0,0.6,0.9),g=1.05,job='You live outside. If anybody leaves the table without asking, rise up and chase them back in.')]
stock=lambda k:STONE
NAME=dict(x=420,y=360,w=560,s=118,a='l')
GSTOCK=[PAPER,(236,240,228)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=996,w=880,s=124,f='felt',rot=.3,col=[24,22,26],a='m'),host=dict(x=330,y=1560,w=670,s=96),day=dict(x=330,y=1680,w=400,s=96),time=dict(x=790,y=1680,w=220,s=96))
def stripes(p,x0,y0,x1,y1,w=60,col=INK,ang=0):
    p.draw(lambda d:[d.rectangle((x,y0,x+w,y1),fill=255) for x in range(int(x0),int(x1),2*w)],col)
def door(low):
    p=Page(2480,3508,(236,226,200),141,low,tex='Paper006',amt=.8);p.CREDIT=CREDIT
    if not low:stripes(p,0,0,2480,120,70)
    p.bleed(S('model'),(.0,.0,1,1),0,120,2480,1500,1.1)
    p.text(1240,1960,'THIS HOUSE','Limelight',230,PUR,'ms',2300);p.text(1240,2200,'IS HAUNTED','Limelight',230,PUR,'ms',2300)
    p.text(1240,2340,'PLEASE COME IN ANYWAY','Righteous',110,INK,'ms',2200)
    for i,t in enumerate(('The owners are at home. They just look different.','If the sculptures move, say thank you.','Whatever you do, do not say his name three times.')):p.text(1240,2530+i*120,t,'IMFell',80,INK,'ms',2240)
    p.text(1240,2980,'BEETLEJUICE TONIGHT, WITH DINNER','Righteous',112,p.on(OR),'ms',2260)
    p.hand(1240,3260,'shoes off, the floors are new',size=140,col=BIRO,rot=-2,seed=4,a='m',w=1900)
    if not low:stripes(p,0,3388,2480,3508,70)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(232,236,228),143,low);p.CREDIT=CREDIT;t=lambda x,y,s,z=56,c=INK,a='ls',w=None,f='SpecialElite':p.text(x,y,s,f,z,c,a,w)
    def ticket(q):
        q.box(20,20,q.W-20,q.H-20,INK,5);q.text(q.W/2,150,'TAKE A NUMBER','Righteous',80,PUR,'ms',q.W-80);q.text(q.W/2,470,'9,000,113','ArchivoBlack',190,INK,'ms',q.W-80)
        q.text(q.W/2,590,'NOW SERVING: 3','SpecialElite',60,OR,'ms',q.W-80);q.text(q.W/2,700,'Please wait. You have time.','IMFell',52,INK,'ms',q.W-80)
    p.slip(640,560,1060,800,-6,(246,236,170),ticket,seed=4,torn=True)
    p.photo(S('wait'),(.0,.0,1,1),1060,600,1780,560,4,1.15,border=30,tapes=((0,-1,90),))
    p.block(140,1020,2340,1170,PUR,low=6);p.text(180,1120,'AFTERLIFE CASEWORK, INTAKE FORM 1','SpecialElite',76,p.on(WHITE),'ls',1900)
    F=[('NAME OF DECEASED','Adam and Barbara Maitland'),('HOW','Car off a covered bridge. Dog on the bridge.'),('CASEWORKER','Juno (busy)'),('THE PROBLEM','Living people in the house. They have redecorated.'),('ALREADY TRIED','Sheets over our heads. Taking our faces off. Nobody noticed.'),('HANDBOOK READ?','Yes. It reads like stereo instructions.')]
    for i,(a,b) in enumerate(F):
        y=1300+i*190;t(180,y,a,40,PUR);p.lines([(180,y+110,2300,y+110)],INK,3);p.hand(620,y+90,b,size=92,col=BIRO,rot=.3,seed=i+3,w=1680)
    y=2480;t(180,y,'DO YOU WISH TO HIRE A BIO-EXORCIST?',52)
    for j,(s,x) in enumerate((('YES',1500),('NO',1800))):p.box(x,y-50,x+60,y+10,INK,5);t(x+90,y,s,52)
    p.strike([(1810,2450),(1830,2475),(1870,2420)],BIRO,10)
    t(180,2600,'If yes: do not write his name on this form, and do not say it three times.',42,w=2120)
    p.photo(S('book'),(.1,.0,.8,1),560,460,640,3010,-3,1.2,border=26,tapes=((0,-1,90),))
    p.stamp('PENDING',1700,2900,-8,130,PUR);t(1240,3260,'Expected wait: longer than you lived. Do not leave the house.',42,w=1100);t(1240,3330,'Sandworms outside.',42,OR)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    def stone(d,w=CW,h=F):d.rounded_rectangle((330,30,w-30,h+200),300,fill=255)
    p.draw(lambda d:d.rounded_rectangle((40,30,CW-40,F+300),360,fill=255),(176,174,168) if not p.low else (250,250,250),1.,1)
    p.draw(lambda d:d.rounded_rectangle((40,30,CW-40,F+300),360,outline=255,width=6),INK)
    p.text(CW/2,150,'HERE SITS','Limelight',58,INK,'ms',700);p.lines([(420,380,1000,380)],INK,3)
    p.photo(S(c['st']),c['crop'],270,300,236,320,(3,-2.5,2,-3,2.5,-2)[k],c['g'],border=16)
    p.text(CW/2+160,460,'as '+c['n'],'IMFell',44,PUR,'ms',580);p.text(CW/2,524,'RESTING HERE FOR DINNER ONLY','IMFell',28,INK,'ms',700)
def back(p,k,c):
    stripes(p,0,0,CW,50,40);p.text(60,140,"Tonight you're",'IMFell',50,INK,'ls');p.text(CW-60,146,c['n'],'Limelight',64,PUR,'rs',620)
    job(p,c,60,186,1060,52,'IMFell');p.text(60,505,'Do not say his name three times.','Righteous',34,OR,'ls')
def card(p,n):
    c1=(PUR,OR)[n]
    if not p.low:stripes(p,0,0,GW,60,50)
    p.text(90,240,'Summon me','Limelight',160,c1,'ls',1480);p.text(90,320,'SAY IT THREE TIMES. THAT IS ALL IT TAKES','Righteous',44,INK,'ls',1480)
    p.para(90,390,'Write a secret word below. Fold it under. During dinner, get the other guests to say your word out loud without knowing it. Every time someone says it, tick a box beside their name. Three ticks and they are summoned: stand up and tell them.','IMFell',46,1480)
    p.text(90,760,'MY SECRET WORD','Righteous',50,c1,'ls');p.box(90,790,1570,940,INK,5,14);p.lines([(90,970,1570,970)],INK,2);p.text(1570,1000,'fold here, word side down','IMFell',30,INK,'rs')
    for q in range(6):
        y=1100+q*120;p.lines([(90,y+30,820,y+30)],INK,3);p.text(90,y+16,'guest','IMFell',30,(120,120,120),'ls')
        for r in range(3):x=900+r*140;p.box(x,y-40,x+90,y+40,INK,5,6)
        p.text(1360,y+20,'summoned!','IMFell',40,c1,'ls')
    p.text(90,1880,'Most people summoned picks the next film.','Righteous',50,c1,'ls',1480);p.text(90,1950,'Summoned the most times yourself? You are on the dishes. Sorry.','IMFell',44,INK,'ls',1480)
    p.lines([(90,2010,1570,2010)],INK,5)
    for i in(0,1):
        for q in range(5):
            x=780+q*130;y=DISH['y'][i]-16;p.box(x-48,y-36,x+48,y+36,INK,4,8)
            for s in range(3):p.lines([(x-30+s*24,y-30,x-30+s*24,y+30)],INK,9)
    p.text(90,2320,'HOW MANY STRIPES DOES THE FOOD EARN? COLOUR THEM IN','Righteous',36,INK,'ls',1480)
IST=['couch','camera','wait','worm','otho','bj'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.1,.0,.9,1)];IG=[1.1,1.0,1.15,1.0,1.05,1.05]
INT=['dress strange and unusual','bring a camera','bring something to read, it may be a while','do not leave the house','wear a very large hat','bring a business card']
def invite(k):
    p=Page(IW,IH,(250,248,244),200+k);p.CREDIT=SHORT
    p.box(40,40,IW-40,IH-40,INK,26);p.box(90,90,IW-90,IH-90,INK,4)
    p.text(540,260,'You are cordially','IMFell',70,INK,'ms',800);p.text(540,380,'summoned','Limelight',120,PUR,'ms',800)
    p.photo(S(IST[k]),ICR[k],800,420,540,640,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=20)
    p.text(160,850,'GUEST','Righteous',36,INK,'ls');p.lines([(160,1010,920,1010)],INK,3)
    p.text(540,1110,'to a small gathering, strange and unusual.','IMFell',46,INK,'ms',840);p.text(540,1180,'Dinner, then a film. The house is taken.','IMFell',46,INK,'ms',840)
    p.text(540,1300,'COMING AS','Righteous',40,INK,'ms');p.text(540,1410,CAST[k]['n'],'Limelight',84,OR,'ms',820)
    for y,s in((1560,'FROM'),(1680,'WHEN')):p.text(150,y,s,'Righteous',44,INK,'ls');p.lines([(320,y+20,960,y+20)],INK,3)
    p.hand(540,1810,INT[k],'WaitingfortheSunrise',60,PENCIL,.5,k,820,'m');return p
TABLE=(48,40,62);ORDER='shrimp|prawn|crab|cocktail|banana'
META={'host':'the ghost with the most','door':('Door sign: this house is haunted','This house is haunted, please come in anyway. Do not say his name three times. Beetlejuice tonight.'),'show':('The waiting room ticket and form','An afterlife take a number ticket, a waiting room photo and an intake form for the Maitlands, stamped pending'),'place':('Headstone place cards with a secret job','Six headstones to cut and fold, a photo on the front and a secret job on the back'),'game':('Summon me','A secret word to get the other guests to say three times, then stripes for the food'),'whole':'The Beetlejuice kit laid out flat: the haunted house door sign, the waiting room ticket and form, headstones, a summoning game and a mourning card invite','inside':['A haunted house sign for the door','The afterlife waiting room ticket and intake form','A headstone and a secret job for each guest','A summon me card each','A mourning card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
