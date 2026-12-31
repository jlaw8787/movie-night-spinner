"""The Fugitive (1993). A Chicago surgeon wrongly convicted of his wife's murder escapes custody to find the real killer, with a tireless US Marshal one step behind.
Showpiece: the hospital's prosthetics patient list, crossed off down to one name. Door: hands up, the standoff in the storm drain. Place: a borrowed maintenance badge. Game: search the area, hot and cold for a coin. Invite: the marshals' search order."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="The Fugitive (1993)";KEY='the-fugitive-1993';PRE='fu'
STILLS={'kimble':(28,),'gerard':(25,),'eastman':(14,),'marshals':(26,),'parade':(20,),'beard':(24,),'handsk':(17,),'handsg':(19,)
}
CREDIT="The Fugitive (1993), Warner Bros. Still via TMDB.";SHORT='The Fugitive (1993). Still via TMDB.'
INK=(26,30,36);NAVY=(32,48,80);GREEN=(40,140,72);SLATE=(110,118,128);CREAM=(242,240,232);DARK=(24,30,40)
S=lambda i:f'fu-{i}'
BADGE=(246,246,240);TEAL=(24,110,104);BOARD=(150,104,62);RED_=(190,34,30)
stock=lambda k:(202,212,214)
NAME=dict(x=500,y=350,w=540,s=112)
FIELDS=dict(guest=dict(x=540,y=520,w=840,s=128,f='felt',rot=-1,col=[26,30,36],a='m'),host=dict(x=330,y=1650,w=640,s=84),day=dict(x=330,y=1760,w=340,s=84),time=dict(x=760,y=1760,w=220,s=84))
CAST=[dict(n='Kimble',st='kimble',f=(0.6, 0.3, 0.56),job='You are always one step ahead. Get to the food first without anyone noticing.'),
 dict(n='Gerard',st='gerard',f=(0.42, 0.36, 0.66),job='You never stop chasing. Track down whoever took the last bread roll.'),
 dict(n='Dr Eastman',st='eastman',f=(0.47, 0.42, 0.8),job='You notice everything. Check everyone has had enough to drink.'),
 dict(n='The Marshals',st='marshals',f=(0.6, 0.5, 0.94),job='You work as a team. Search the house for anything that is missing from the table.'),
 dict(n='The Parade',st='parade',f=(0.5, 0.32, 0.58),job='You love a crowd. Start a cheer every time a new dish arrives.'),
 dict(n='The Beard',st='beard',f=(0.66, 0.4, 0.78),job='You have had a very long day. Tell the table your side of the story, and point a lot.')]
GSTOCK=[CREAM,(232,236,232)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def glass(p,x,y,s=1.):
    """a little magnifying glass, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-22*s,x+8*s,y+6*s),outline=255,width=3),INK,1.)
    p.lines([(x+4*s,y+2*s,x+22*s,y+22*s)],INK,4)
def card(p,n):
    c1=(NAVY,GREEN)[n];c2=(GREEN,NAVY)[n]
    p.text(90,240,'Search the area','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'HOT AND COLD, ONE HIDING PLACE','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the one on the run. Everyone else steps out while you hide a coin somewhere in the room. Then the searchers come back in. You can only say hot or cold as they get closer or further away. Whoever finds it scores a point and hides it next. Not found in two minutes, and the hider scores two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'FOUND IT','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Searcher '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,156,156),2)
    p.text(90,1450,'BEST HIDING PLACE','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'MAGNIFIERS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,156,156),2)
        for q in range(5):glass(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes. No escaping.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(14,18,28),9101,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    p.bleed(S('handsk'),(0,0,1,.92),0,0,2480,1280,1.3,credit=False);p.bleed(S('handsg'),(0,.06,1,.98),0,2228,2480,1280,1.75)
    p.block(0,1280,2480,2228,(240,196,40),0,1.);p.draw(lambda d:(hazard(d,0,1280,2480,1360,80),hazard(d,0,2148,2480,2228,80)),INK)
    p.text(1240,1760,'HANDS UP','ArchivoBlack',420,INK,'ms',2240);p.text(1240,1940,'IF YOU WANT DINNER','Oswald',150,INK,'ms',2100,wt=600);p.text(1240,2090,'THE FUGITIVE TONIGHT, WITH DINNER','Oswald',92,p.on((150,30,24)),'ms',2100,wt=600)
    p.slip(560,1130,960,170,-2,(250,248,240),lambda q:q.text(480,118,'"I didn\'t kill my wife!"','CourierPrime-Bold',84,INK,'ms',900),5);p.slip(2060,3080,760,170,1.8,(250,248,240),lambda q:q.text(380,118,'"I don\'t care!"','CourierPrime-Bold',84,INK,'ms',700),8)
    return p.out('door-black' if low else 'door')
ROWS=[('Mr A. B.','R','too tall'),('Mr C. D.','L','wrong arm'),('Mr E. F.','R','in jail. solid alibi'),('Mrs G. H.','R','not a mister'),('Mr J. K.','R','moved to Florida'),('Mr L. M.','L','wrong arm again'),('Mr N. P.','R','very nice man. made me soup'),('Mr F. Sykes','R',''),('Mr R. T.','R','right man, wrong moustache')]
def show(low):
    p=Page(2480,3508,BOARD,9103,low,tex='Paper006',amt=1.5);p.CREDIT=CREDIT
    def sheet(q):
        q.text(120,330,'PATIENT LIST','ArchivoBlack',150,INK,'ls',1300);q.text(124,420,'PROSTHETICS CLINIC, COUNTY HOSPITAL. PLEASE RETURN','CourierPrime-Bold',56,INK,'ls',1980);q.lines([(120,460,2100,460)],INK,8)
        for x,t in((120,'PATIENT'),(820,'ARM'),(1090,'NOTES')):q.text(x,560,t,'Oswald',56,TEAL if not q.low else TONER,'ls',wt=600)
        for i,(a,b,n) in enumerate(ROWS):
            y=700+i*170;q.lines([(120,y+44,2100,y+44)],(180,186,190),3);q.text(120,y,a,'CourierPrime-Bold',84,INK,'ls');q.text(850,y,b,'CourierPrime-Bold',84,INK,'ls')
            if n:q.hand(1090,y+8,n,size=118,seed=i+2,w=1000);q.strike([(96,y-20),(420,y-32),(780,y-16)],BIRO,10)
            else:q.hand(1090,y+16,'HIM. go and look',font='PermanentMarker',size=110,col=RED_,seed=4,w=980);q.draw(lambda d:d.ellipse((60,y-106,980,y+60),outline=255,width=14),RED_)
        q.photo(S('parade'),(.33,.05,.72,.9),620,720,1700,2700,3,1.05,border=28,tapes=((-.8,-.96,-30),(.8,-.96,30)))
        q.hand(120,2420,'to do today',font='PermanentMarker',size=110,col=FELT,seed=5)
        for i,t in enumerate(('shave','borrow a badge','save a boy, quickly','blend in at a parade','clear my name','be home for dinner')):
            q.box(124,2494+i*118,184,2554+i*118,INK,5);q.hand(220,2556+i*118,t,size=122,seed=i+6,w=1010)
            if i<4:q.strike([(134,2520+i*118),(154,2546+i*118),(208,2470+i*118)],BIRO,10)
    p.slip(1240,1870,2220,3200,-.5,(250,250,244),sheet,7)
    lw=p.low;p.low=False;p.block(840,40,1640,300,(150,158,166),40,1.);p.block(870,64,1610,120,(206,212,218),24,1.);p.block(700,230,1780,330,(120,128,136),18,1.);p.draw(lambda d:d.ellipse((1190,120,1290,220),fill=255),(90,60,36),1.);p.low=lw
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(40,36,CW-40,F-36,BADGE,28,1.);p.box(40,36,CW-40,F-36,(120,130,136),4,28)
    p.block(40,36,CW-40,160,TEAL,28,1.);p.block(40,120,CW-40,160,TEAL,0,1.,0);p.block(CW/2-70,54,CW/2+70,80,(202,212,214),12,1.,4)
    p.text(80,140,'COUNTY HOSPITAL','Oswald',56,p.on(WHITE),'ls',400,wt=600);p.text(1100,140,'MAINTENANCE','Oswald',56,p.on(WHITE),'rs',400,wt=600)
    p.cut(S(c['st']),face(c['f'],.92),304,330,264,330,lambda d,w,h:d.rectangle((0,0,w,h),fill=255),(-3,2,-2,3,-2.5,2)[k],1.12,shadow=.4)
    p.lines([(470,374,1080,374)],INK,4);p.text(470,214,'NAME','Oswald',34,TEAL if not p.low else TONER,'ls',wt=600);p.text(470,436,c['n'],'CourierPrime-Bold',56,INK,'ls',620);p.text(470,484,'Photo glued on. Do not look closely','BarlowCondensed-Medium',42,p.on(RED_),'ls',620)
def back(p,k,c):
    p.block(0,0,CW,F,(250,250,244),0,1.,0);p.text(60,112,'YOUR ALIBI','ArchivoBlack',80,TEAL if not p.low else TONER,'ls',640);p.text(1120,112,c['n'],'Oswald',48,INK,'rs',420,wt=600);p.lines([(60,140,1120,140)],INK,6);job(p,c,60,180,1060,60,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'If a marshal asks, you are the plumber.','BarlowCondensed-Medium',48,p.on(RED_),'ls',1060)
LOOK=['gas station','residence','warehouse','farmhouse','henhouse','outhouse','doghouse']
def invite(k):
    p=Page(IW,IH,(244,240,226),9140+k,tex='Paper001',amt=.5);p.CREDIT=SHORT;N=NAVY
    p.block(0,0,IW,230,N,0,1.);p.text(60,120,'SEARCH ORDER','ArchivoBlack',98,WHITE,'ls',960);p.text(62,192,'CHECKPOINTS AT FIFTEEN MILES. BRING A JACKET','Oswald',40,(210,220,236),'ls',940,wt=500,sp=2)
    p.text(80,330,'WE ARE LOOKING FOR','Oswald',44,N,'ls',wt=600);p.lines([(80,550,1000,550)],N,4)
    p.text(80,650,'WE CHECKED EVERY','Oswald',44,N,'ls',wt=600)
    for i,t in enumerate(LOOK+['kitchen']):
        y=740+i*92;p.box(84,y-46,132,y+2,INK,4);p.text(160,y,t,'CourierPrime-Bold',54,INK,'ls',360);p.strike([(90,y-26),(106,y-6),(150,y-68)],BIRO if i<7 else RED_,8)
    p.hand(84,1484,'found them. follow the smell',size=108,col=RED_,seed=k+3,w=900)
    p.photo(S(CAST[k]['st']),face(CAST[k]['f'],430/520),430,520,790,980,(2,-2,1.8,-2.2,2,-1.6)[k],1.12,border=20,tapes=((.86,-.97,36),));p.hand(790,1350,'seen with '+the(CAST[k]['n']),size=78,seed=k+5,a='m',w=480)
    for y,s in((1650,'HOST'),(1760,'WHEN')):p.text(80,y,s,'Oswald',46,N,'ls',wt=600);p.lines([(310,y+18,1000,y+18)],N,3)
    p.text(540,1862,'THE FUGITIVE, AFTER DINNER','Oswald',56,RED_,'ms',900,wt=600);return p
TABLE=(26,34,46);ORDER="hot dogs|liver pate|italian beef|corned beef|donuts|lime soda"
META={'host': 'the night cook at a Chicago diner', 'door': ('Door sign: hands up', 'The standoff in the storm drain, both men with their hands up, on a yellow sign that says hands up if you want dinner'), 'show': ('The patient list', "The hospital list on its clipboard with every name crossed off but one, and Kimble's to do list for the day"), 'place': ('Borrowed badge place cards', 'Six hospital maintenance badges with the photo glued on, and an alibi on the back'), 'game': ('Search the area', 'Hide a coin in the room and guide the searchers with hot and cold, then magnifiers for the food'), 'whole': 'The Fugitive kit laid out flat: a hands up door sign, the crossed off patient list, borrowed badge place cards, a search the area game card and a search order', 'inside': ['The hands up sign for the door', 'The patient list, down to one name', 'A borrowed badge and an alibi for each guest', 'A search the area card for the table', "A search order for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
