"""Step Brothers (2008). Two grown men who still live at home become stepbrothers when his mum marries his dad, and have to share a bedroom.
Showpiece: the Prestige Worldwide business plan. Door: the bedroom door sign in marker. Place: a drum kit, the photo on the bass drum. Game: six things in common in two minutes. Invite: the Catalina Wine Mixer."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Step Brothers (2008)";KEY='step-brothers-2008';PRE='sb'
STILLS={
 'brennan':(11,),
 'dale':(18,),
 'robert':(12,),
 'nancy':(7,),
 'bunk':(1,),
 'mixer':(12,),
 'beds':(26,),
 'fight':(9,)
}
CREDIT="Step Brothers (2008), Columbia Pictures. Still via TMDB.";SHORT='Step Brothers (2008). Still via TMDB.'
INK=(26,26,32);NAVY=(30,44,86);RED=(194,36,44);CREAM=(248,244,232);GOLD=(204,162,70);SKY=(118,166,206);WOOD=(150,104,62);CARD=(198,162,114)
S=lambda i:f'sb-{i}'
CAST=[dict(n='Brennan Huff',st='brennan',crop=(0.34,0.16,0.62,0.68),g=1.0,job='You are a gifted singer, whatever anyone says. Hum a little between courses. If anyone asks what you do, say you are in entertainment.'),
 dict(n='Dale Doback',st='dale',crop=(0.2,0.08,0.48,0.58),g=1.0,job='Nobody touches your drum set, and nobody touches your plate. Guard both. Before dessert, have everyone name their favourite dinosaur on three.'),
 dict(n='Robert Doback',st='robert',crop=(0.37,0.12,0.65,0.62),g=1.0,job='You are a doctor and a patient man, up to a point. Mention your boat at least twice. Tell the two youngest at the table to get jobs.'),
 dict(n='Nancy Huff',st='nancy',crop=(0.37,0.15,0.535,0.45),g=1.0,job='You love everyone at this table, even the difficult ones. Calm down every argument. Tell the host they are very talented.'),
 dict(n='The Bunk Beds',st='bunk',crop=(0.2,0.0,0.8,1),g=1.05,job='You were built to save space, and it worked. Agree with everyone. If anyone leans on you, wobble a little.'),
 dict(n='The Drum Set',st='brennan',crop=(0.6,0.3,1.0,1.0),g=1.0,job='You are not to be touched. If anyone reaches across you, clear your throat. At the end, give a drum roll on the table.')]
stock=lambda k:CREAM
NAME=dict(x=560,y=300,w=560,s=112)
GSTOCK=[CREAM,(242,244,240)]
DISH=dict(x=130,y=(1040,1140),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1200,w=640,s=104,f='felt',rot=-1,col=[30,44,86],a='m'),host=dict(x=330,y=1430,w=560,s=76),day=dict(x=330,y=1540,w=330,s=76),time=dict(x=780,y=1540,w=200,s=76))
def bunk(p,x,y,s,col,w=4):
    """a bunk bed side on, with its ladder. x,y is the middle"""
    a=s*.5;L=[(x-a,y-s*.55,x-a,y+s*.45),(x+a,y-s*.55,x+a,y+s*.45),(x+a*.55,y-s*.25,x+a*.55,y+s*.15)]
    L+=[(x+a*.55,y-s*.25+i*s*.13,x+a,y-s*.25+i*s*.13) for i in range(4)]
    p.lines(L,col,w);p.draw(lambda d:[d.rectangle((x-a,y-s*.32,x+a,y-s*.2),outline=255,width=w),d.rectangle((x-a,y+s*.12,x+a,y+s*.24),outline=255,width=w)],col)
def door(low):
    p=Page(2480,3508,CARD,1301,low,tex='Paper006',amt=.55);p.CREDIT=CREDIT
    p.hand(1240,420,'KEEP OUT','PermanentMarker',300,RED,-2,1,2100,'m')
    p.hand(1240,640,'Brennan and Dale\'s room','PermanentMarker',150,NAVY,1,2,2100,'m')
    p.photo(S('bunk'),(.0,.0,1,1),1860,1046,1240,1360,1.5,1.05,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    R=[('Knock first. Then knock again.',NAVY),('The bunk beds stay up. Do not ask how.',INK),('Nobody touches the drum set. Nobody.',RED),('Dinner is at the table, not in bed.',NAVY)]
    for i,(t,c) in enumerate(R):p.hand(260,2140+i*200,str(i+1)+'.  '+t,'PermanentMarker',92,c,(-1,.6,-.4,.8)[i],10+i,1960)
    p.lines([(260,2980,2220,2980)],p.on(NAVY,TONER),5)
    p.text(1240,3160,'STEP BROTHERS TONIGHT, WITH DINNER','Bungee',96,p.on(NAVY,TONER),'ms',2100)
    p.hand(1240,3330,'(this means you, Derek)','PermanentMarker',70,RED,-1,30,1200,'m')
    return p.out('door-black' if low else 'door')
PLAN=[('THE COMPANY','Prestige Worldwide. An entertainment company. Music, events, parties, karaoke and more entertainment.'),
 ('FOUNDERS','Brennan Huff, vocals. Dale Doback, drums. Stepbrothers. Equal partners. Very equal.'),
 ('HEAD OFFICE','Upstairs bedroom, top bunk and bottom bunk. Meetings by appointment.'),
 ('EQUIPMENT','One drum set (do not touch). One microphone. One karaoke machine, on order.'),
 ('PROMO VIDEO','Filmed on the sailboat. The sailboat is fine.'),
 ('LAUNCH','Derek\'s birthday party. Big crowd. Projector borrowed.'),
 ('FUNDING','Mum and Dad. Possibly Derek, if he is nice about it.'),
 ('FIVE YEAR PLAN','Biggest entertainment company in the world.')]
def show(low):
    p=Page(2480,3508,(40,54,96),1303,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def plan(q):
        q.lines([(0,y,2100,y) for y in range(460,2580,68)],q.on((170,196,224),(220,220,220)),2);q.lines([(200,0,200,2500)],q.on((214,110,110),(200,200,200)),3)
        q.text(1080,200,'PRESTIGE WORLDWIDE','Bungee',150,NAVY,'ms',1800)
        q.text(1080,290,'BUSINESS PLAN. DRAFT ONE. PRIVATE AND CONFIDENTIAL','CourierPrime-Bold',46,RED,'ms',1800)
        q.lines([(240,340,1960,340)],INK,5)
        y=440
        for i,(a,b) in enumerate(PLAN):
            q.text(240,y,str(i+1)+'. '+a,'CourierPrime-Bold',46,NAVY,'ls',560)
            L=['Filmed on the sailboat.','The sailboat is fine.'] if a=='PROMO VIDEO' else wrap(b,'CourierPrime-Regular',44,1180)
            for j,l in enumerate(L):q.text(800,y+j*68,l,'CourierPrime-Regular',44,INK,'ls')
            if a=='PROMO VIDEO':
                w=width(L[1],'CourierPrime-Regular',44);yy=y+68
                q.strike([(790,yy-14),(800+w/2,yy-20),(810+w,yy-12)],RED,7);q.hand(840+w,yy+4,'sorry Dad','PermanentMarker',62,RED,-3,4,420)
            y+=len(L)*68+58
        q.hand(1980,y-20,'then the moon','PermanentMarker',60,RED,-4,7,420,'r')
        y+=60;q.lines([(240,y,1960,y)],INK,4)
        q.text(240,y+80,'Signed, the board:','CourierPrime-Bold',44,INK,'ls')
        q.hand(300,y+210,'Brennan Huff','Yellowtail',100,NAVY,-2,11,700);q.hand(1100,y+210,'Dale Doback','NothingYouCouldDo',90,BIRO,-1,12,700)
        q.hand(260,y+370,'Did we just become best friends?','PermanentMarker',56,RED,-2,13,900)
        q.stamp('APPROVED. 2 VOTES TO 0',1640,y+300,-6,60,RED)
    p.slip(1240,1420,2100,2580,-1.2,(251,250,246),plan,31)
    p.photo(S('mixer'),(.0,.0,1,1),860,484,700,3110,-3,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('beds'),(.0,.0,1,1),860,484,1780,3130,2.5,1.0,border=14,tapes=((0,-1,80),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(40,40,CW-40,F-40,NAVY,4,8)
    cx,cy,r=270,290,215
    p.lines([(cx-260,cy-215,cx+60,cy+40),(cx+260,cy-215,cx-60,cy+40)],p.on(WOOD,TONER),14)
    if not p.low:p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),RED,1.)
    p.draw(lambda d:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=8),p.on((60,60,66),TONER))
    for i in range(10):
        a=i*np.pi/5;x,y=cx+(r-14)*np.cos(a),cy+(r-14)*np.sin(a)
        p.draw(lambda d,x=x,y=y:d.ellipse((x-11,y-11,x+11,y+11),fill=255),p.on((200,200,206),TONER))
    p.cut(S(c['st']),c['crop'],330,330,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    p.draw(lambda d:d.ellipse((cx-165,cy-165,cx+165,cy+165),outline=255,width=5),p.on((230,226,214),TONER))
    p.lines([(560,390,CW-90,390)],INK,3)
    p.text(560,440,c['n'].upper()+'. KIT '+str(k+1),'Bungee',30,RED,'ls',560)
    p.text(560,482,'Look, do not touch.','CourierPrime-Bold',30,NAVY,'ls',560)
def back(p,k,c):
    p.text(60,120,'Your job, tonight only','Bungee',50,NAVY,'ls',700);p.text(CW-60,115,c['n'],'CourierPrime-Bold',36,RED,'rs',360)
    p.lines([(60,150,CW-60,150)],INK,4)
    job(p,c,60,225,1060,46,'CourierPrime-Regular');p.text(60,505,'Keep your job quiet. Walls are thin in this house.','CourierPrime-Bold',30,NAVY,'ls',1060)
TRY=[['your favourite dinosaur','your best karate move','your worst job interview','a song you would sing at karaoke','your dream job','a food you would fight over'],
 ['top bunk or bottom bunk','a sandwich you could eat every day','the best holiday you ever had','your first concert','a talent nobody knows about','a film you can quote']]
def card(p,n):
    c1=(RED,NAVY)[n];c2=(NAVY,RED)[n]
    p.text(90,250,'SIX THINGS','Bungee',176,c1,'ls',1480);p.text(90,430,'IN COMMON','Bungee',176,c2,'ls',1480)
    p.hand(100,545,'Did we just become best friends?','PermanentMarker',66,c1,-1.5,3+n,1400)
    p.para(90,640,'For two. Set a timer for two minutes. Find six things you both have in common and write them down. Nothing easy, like having a nose. You must both agree it is true.','CourierPrime-Regular',42,1480,INK,1.32)
    p.box(90,850,1570,1190,INK,4,10)
    p.text(130,920,'BUNK BEDS FOR THE FOOD. FILL IN ONE TO FIVE','CourierPrime-Bold',38,c1,'ls',1400)
    for i in(0,1):
        for q in range(5):bunk(p,820+q*165,DISH['y'][i]-16,78,INK,4)
    y=1290
    p.text(90,y,'WE BOTH...','Bungee',54,c1,'ls',800);p.text(1570,y,'TRUE?','Bungee',40,c2,'rs',300)
    for i in range(6):
        yy=y+90+i*100;p.text(110,yy,str(i+1),'Bungee',58,c1,'ls');p.lines([(200,yy+8,1380,yy+8)],INK,3);p.box(1450,yy-62,1540,yy+12,INK,4,6)
    yy=1915
    p.box(90,yy,1570,yy+275,c2,4,10)
    p.text(130,yy+65,'STUCK? TRY','Bungee',44,c2,'ls',600)
    p.para(130,yy+125,'. '.join(t[0].upper()+t[1:] for t in TRY[n])+'.','CourierPrime-Regular',38,1400,INK,1.22)
    p.para(90,2265,'Six before the timer: you just became best friends, so you pick the film. Fewer: try again at dessert.','CourierPrime-Bold',38,1480,c1,1.3)
IST=['mixer','bunk','brennan','dale','beds','fight'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.15,.0,.85,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.05,1.0,1.0,1.0,1.0]
INT=['rosé on arrival','the band has been booked','bring your drumsticks','dress to impress','sleepover rules apply','no fighting on the lawn']
def glass(p,x,y,s,col):
    p.draw(lambda d:[d.chord((x-s*.5,y-s*1.2,x+s*.5,y-s*.2),0,180,outline=255,width=5),d.line((x-s*.5,y-s*.7,x+s*.5,y-s*.7),fill=255,width=5),d.line((x,y-s*.2,x,y+s*.4),fill=255,width=5),d.line((x-s*.3,y+s*.4,x+s*.3,y+s*.4),fill=255,width=5)],col)
def invite(k):
    p=Page(IW,IH,NAVY,1330+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(80,80,1000,1840,CREAM,6);p.box(110,110,970,1810,GOLD,8,6);p.box(136,136,944,1784,GOLD,3,4)
    p.text(540,230,'YOU ARE INVITED TO','Cinzel',40,NAVY,'ms',760,wt=600,sp=4)
    p.text(540,360,'The Catalina','PinyonScript',120,GOLD,'ms',780)
    p.text(540,460,'WINE MIXER','Cinzel',96,NAVY,'ms',780,wt=700)
    p.photo(S(IST[k]),ICR[k],640,360,540,700,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,960,'Dinner and a film. Smart casual. Helicopters optional.','DMSerifDisplay',36,INK,'ms',780)
    p.hand(540,1050,INT[k],'WaitingfortheSunrise',50,PENCIL,.5,k,720,'m')
    p.lines([(220,1220,860,1220)],INK,3)
    p.text(540,1290,'ATTENDING AS '+CAST[k]['n'].upper(),'Cinzel',34,RED,'ms',760,wt=700)
    for y,s in((1430,'HOST'),(1540,'WHEN')):p.text(190,y,s,'Cinzel',30,INK,'ls',140,wt=700);p.lines([(320,y+16,880,y+16)],INK,3)
    p.text(540,1680,'Live music, if the band stays.','DMSerifDisplay',36,NAVY,'ms',760)
    for i,x in enumerate((300,780)):glass(p,x,1745,60,GOLD)
    return p
TABLE=(30,44,86);ORDER='canap|ros|meatloaf|slider|snapper|popcorn|sundae'
META={'host':'the founder of Prestige Worldwide','door':('Door sign: Brennan and Dale\'s room','A keep out sign in marker on cardboard: knock first, the bunk beds stay up, nobody touches the drum set. Step Brothers tonight.'),'show':('The Prestige Worldwide business plan','The Prestige Worldwide business plan, draft one: an entertainment company run from the top bunk and the bottom bunk, approved two votes to nil'),'place':('Drum kit place cards with a secret job','Six bass drums with a photo on the drum head and a secret job on the back'),'game':('Six things in common','Two minutes to find six things you and your partner have in common, then bunk beds for the food'),'whole':'The Step Brothers kit laid out flat: the keep out sign, the Prestige Worldwide business plan, drum kit place cards, a six things in common card and a Catalina Wine Mixer invite','inside':['A keep out sign for the door','The Prestige Worldwide business plan','A drum kit and a secret job for each guest','A six things in common card for every two guests','A Catalina Wine Mixer invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
