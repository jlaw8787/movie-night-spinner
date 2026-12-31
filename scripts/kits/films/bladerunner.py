"""Blade Runner (1982). A tired cop hunts escaped replicants through a rainy Los Angeles in November 2019.
Showpiece: the empathy test, scored in pen. Door: the noodle bar's neon over the street. Place: a photograph on the enhancing machine. Game: spot the replicant. Invite: the off-world advert."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Blade Runner (1982)";KEY='blade-runner-1982';PRE='br'
STILLS={'deckard':(24,),'rachael':(39,),'roy':(41,),'bar':(45,),'owl':(69,),'eye':(4,),'street':(38,),'car':(0,),'desk':(16,),'uni':(71,)
}
CREDIT="Blade Runner (1982), Warner Bros. Still via TMDB.";SHORT='Blade Runner (1982). Still via TMDB.'
INK=(14,18,24);NEON=(230,60,110);CYAN=(40,170,190);AMBER=(232,160,60);CREAM=(232,236,238);DARK=(10,16,26)
S=lambda i:f'br-{i}'
CAST=[dict(n='Deckard',st='deckard',f=(.7,.4,.72),job='You are tired but you notice everything. Quietly point out one thing that changed on the table since dinner started.'),
 dict(n='Rachael',st='rachael',f=(.3,.36,.76),job='You are calm and very elegant. Ask someone a hard question, then wait patiently for the answer.'),
 dict(n='Roy',st='roy',f=(.46,.3,.62),job='You love a big speech. Give a short, very dramatic toast before dessert.'),
 dict(n='The Noodle Bar',st='bar',f=(.7,.55,.8),job='You run the counter. Decide how many of everything each person gets.'),
 dict(n='The Owl',st='owl',f=(.55,.45,.95),job='You see everything and you hardly blink. Stare at whoever took the last piece until they own up.'),
 dict(n='The Test',st='eye',f=(.5,.5,1),job='You are always testing. Watch people\'s eyes and guess who likes the food most.')]
stock=lambda k:(12,20,30)
NAME=dict(x=660,y=330,w=430,s=112)
GSTOCK=[CREAM,(222,228,232)]
DISH=dict(x=110,y=(1880,1970),w=600,s=40)
FIELDS=dict(guest=dict(x=540,y=1290,w=800,s=124,f='felt',rot=-1,col=[250,240,220],a='m'),host=dict(x=330,y=1500,w=600,s=78,col=[250,240,220]),day=dict(x=330,y=1620,w=340,s=78,col=[250,240,220]),time=dict(x=800,y=1620,w=200,s=78,col=[250,240,220]))
def brolly(p,x,y,s=1.):
    """a little umbrella, for scores"""
    p.draw(lambda d:d.chord((x-26*s,y-22*s,x+26*s,y+20*s),180,360,outline=255,width=3),INK,1.)
    p.lines([(x,y-1*s,x,y+20*s)],INK,3)
    p.draw(lambda d:d.arc((x-8*s,y+14*s,x,y+26*s),0,180,fill=255,width=3),INK,1.)
WORDS=['Umbrella','Noodles','Owl','Chess','Neon','Rooftop','Snake','Photograph','Piano','Toy']
def card(p,n):
    c1=(NEON,CYAN)[n];c2=(CYAN,NEON)[n]
    p.text(90,240,'Spot the replicant','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'EVERYONE SHARES A WORD. ONE DOES NOT','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'One person is the tester. They pick a word below in secret and write it on folded slips for everyone, except one slip that says replicant. Deal them out. Going round, each person says one word linked to the secret word. Then everyone points at who they think the replicant is. Catch them and everyone else scores. Miss, and the replicant scores two.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SECRET WORDS','Oswald',38,c2,'ls',1480,wt=600)
    for i,t in enumerate(WORDS):
        x=110+(i%2)*740;y=920+(i//2)*90
        p.text(x,y,t,'BarlowCondensed-Medium',44,INK,'ls',600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'UMBRELLAS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,720,DISH['y'][i]+14)],(150,156,162),2)
        for q in range(5):brolly(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the night shift: the dishes.','BarlowCondensed-Medium',42,INK,'ls',1480)
def neon(p,x,y,t,font,size,col,w=None,wt=None):
    if not p.low:
        s=shrink(t,font,size,w,wt) if w else size;W=int(width(t,font,s,wt)+400);H=int(s*2.4);im=Image.new('L',(W,H),0);ImageDraw.Draw(im).text((W/2,H*.68),t,font=ft(font,s,wt),fill=255,anchor='ms');m=np.asarray(im,np.float32)/255
        p.paint(np.clip(blur(m,34)*1.5,0,.62),col,1.,x-W/2,y-H*.68,False)
    p.text(x,y,t,font,size,p.on(tuple(int(v+(255-v)*.45) for v in col)),'ms',w,wt)
def door(low):
    p=Page(2480,3508,DARK,3701,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    neon(p,1240,620,'WHITE DRAGON','Righteous',330,NEON,1980);neon(p,1240,900,'NOODLES. OPEN ALL NIGHT','Righteous',160,CYAN,2050)
    p.box(140,200,2340,1030,p.on(CYAN),10,60)
    p.bleed(S('street'),(0,0,1,1),0,1160,2480,1395,1.12)
    for i,t in enumerate(('Los Angeles. November 2019.','Shake off your umbrella before you sit.','He will say two is enough. Ask for four.','Humans and replicants both welcome.')):p.text(1240,2740+i*140,t,'BarlowCondensed-Medium',100,p.on(CREAM),'ms',2100)
    neon(p,1240,3370,'BLADE RUNNER TONIGHT','Righteous',120,AMBER,1900)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(222,228,222),3703,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    p.bleed(S('eye'),(0,.1,1,.9),0,0,2480,1000,1.12)
    p.text(120,1180,'EMPATHY TEST','Michroma',130,INK,'ls',1500);p.text(2360,1180,'FORM VK','ShareTechMono',70,INK,'rs')
    p.lines([(120,1220,2360,1220)],INK,8)
    for i,(a,b) in enumerate((('SUBJECT','The cook'),('TESTED BY','Deckard'),('LENGTH','Usually 20 or 30 questions. This took five.'))):x=(120,760,1400)[i];p.text(x,1290,a,'ShareTechMono',42,(20,110,130),'ls');p.para(x,1312,b,'CourierPrime-Bold',50,(560,560,950)[i],INK,1.15)
    y=1500;p.text(120,y,'QUESTION','ShareTechMono',46,(20,110,130),'ls');p.text(1500,y,'ANSWER','ShareTechMono',46,(20,110,130),'ls');p.text(2130,y,'PUPIL','ShareTechMono',46,(20,110,130),'ls')
    Q=[('A guest puts tomato sauce on the ramen. What do you do?','Nothing. Quietly.',30),('Someone brings a tortoise to dinner.','Is it on its back?',46),('You are given a wallet for your birthday.','It is not my birthday.',22),('There is one dumpling left on the plate.','Is there?',62),('Describe the good things about your mother\'s cooking.','(left the room)',8)]
    y=1530
    for i,(a,b,r) in enumerate(Q):
        p.lines([(120,y,2360,y)],(120,140,140),3);p.text(120,y+94,str(i+1),'Michroma',56,INK,'ls');p.para(230,y+36,a,'CourierPrime-Bold',56,1180,INK,1.2);p.hand(1500,y+130,b,size=100,seed=20+i,w=580)
        p.draw(lambda d,y=y:d.ellipse((2130,y+30,2270,y+170),outline=255,width=5),INK);p.draw(lambda d,y=y,r=r:d.ellipse((2200-r,y+100-r,2200+r,y+100+r),fill=255),INK);y+=200
    p.lines([(120,y,2360,y)],INK,6)
    r=np.random.default_rng(4);X=np.linspace(120,1500,300);Y=y+250+34*np.sin(X/26)*np.exp(-((X-900)/260)**2)*3+r.normal(0,5,300);p.lines([(120,y+250+j*70,1500,y+250+j*70) for j in(-2,-1,0,1,2)],(170,190,186),2);p.draw(lambda d:d.line(list(zip(X,Y)),fill=255,width=6),(178,34,40));p.text(120,y+70,'BLUSH RESPONSE','ShareTechMono',46,(20,110,130),'ls');p.hand(900,y+100,'the dumpling',size=90,seed=5,a='m')
    p.photo(S('desk'),(.1,0,1,.9),660,410,1990,y+330,2.5,1.1,border=18,tapes=((0,-1,5),))
    p.stamp('INCONCLUSIVE',760,y+530,-4,130,(20,110,130));p.hand(120,y+760,'who cares. the noodles are real.',size=120,seed=7,w=1450)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    # the photograph, up on the machine
    p.bleed(S(c['st']),face(c['f'],560/485),30,30,560,485,1.12,credit=True)
    p.lines([(30+i*140,30,30+i*140,515) for i in range(5)]+[(30,30+i*121,590,30+i*121) for i in range(5)],p.on(CYAN,(120,120,120)),2)
    x,y=30+140*(1+k%2),30+121;p.box(x,y,x+280,y+242,p.on(AMBER),6)
    p.text(630,92,f'ENHANCE {34+k*11} TO {36+k*11}','ShareTechMono',50,p.on(CYAN),'ls',510);p.text(630,150,'TRACK RIGHT. STOP.','ShareTechMono',38,p.on((130,160,170)),'ls',510)
    p.block(626,190,1140,380,CREAM,8,1.)
    p.text(630,452,c['n'].upper(),'Michroma',50,p.on(NEON),'ls',510);p.text(630,508,'GIVE ME A HARD COPY','ShareTechMono',36,p.on(CYAN),'ls',510)
def back(p,k,c):
    if not p.low:p.lines([(0,y,CW,y) for y in range(8,F,14)],p.on((20,34,48),(255,255,255)),3)
    p.text(CW/2,104,c['n'].upper(),'Michroma',60,p.on(CYAN),'ms',1050);p.lines([(400,132,780,132)],p.on(NEON),5)
    job(p,c,80,170,1020,56,'BarlowCondensed-Medium',p.on(CREAM));p.text(CW/2,500,'If you can keep this straight, you may be human.','BarlowCondensed-Medium',42,p.on(AMBER),'ms',1040)
def invite(k):
    p=Page(IW,IH,DARK,3740+k,amt=.2);p.CREDIT=SHORT
    p.bleed(S('car'),(.05,0,.95,1),0,0,1080,700,1.25,credit=False);p.text(1066,548,SHORT,'CourierPrime-Regular',17,(210,216,220),'rs');p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],420/420),560,560,420,420,1.12);p.box(560,560,980,980,NEON,8)
    neon(p,300,800,'OFF-WORLD','Righteous',96,NEON,430);p.text(90,880,'A NEW LIFE','Oswald',62,CREAM,'ls',430,wt=600);p.text(90,950,'AWAITS YOU. SO DO NOODLES','Oswald',38,CREAM,'ls',430,wt=500)
    p.text(540,1110,'A chance to begin again, with dinner','BarlowCondensed-Medium',56,CYAN,'ms',940)
    p.lines([(120,1330,960,1330)],CYAN,4)
    for y,s in((1500,'HOST'),(1620,'LIFT OFF')):p.text(90,y,s,'Oswald',44,NEON,'ls',220,wt=600);p.lines([(330,y+16,1000,y+16)],CYAN,3)
    p.text(540,1740,'Seated with '+CAST[k]['n'].replace('The ','the ')+'. Blade Runner after.','BarlowCondensed-Medium',46,CREAM,'ms',940);p.text(540,1840,'BRING AN UMBRELLA','Righteous',60,AMBER,'ms',900);return p
TABLE=(16,22,32);ORDER="gyoza|origami crackers|salmon rolls|tempura udon|ramen|origami cookies|whisky highball"
META={'host': 'the cook at the White Dragon noodle bar', 'door': ('Door sign: the White Dragon', 'The White Dragon noodle bar in pink and blue neon, over a still of the crowded street. Los Angeles, November 2019. Blade Runner tonight.'), 'show': ('The empathy test', 'The empathy test, taken by the cook: five questions, the answers in pen, how wide the pupil went, and an inconclusive stamp'), 'place': ('Enhanced photograph place cards', 'Six photographs up on the enhancing machine, with a secret on the back'), 'game': ('Spot the replicant', 'Everyone shares a secret word except the replicant, give clues and vote, then umbrellas for the food'), 'whole': 'The Blade Runner kit laid out flat: the White Dragon neon door sign, the empathy test, enhanced photograph place cards, a spot the replicant game card and an off-world advert', 'inside': ['The White Dragon neon sign for the door', 'The empathy test, already failed', 'A photograph and a secret for each guest', 'A spot the replicant card for the table', "An off-world advert for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
