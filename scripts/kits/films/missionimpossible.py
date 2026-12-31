"""Mission: Impossible (1996). An agent framed for the deaths of his team goes rogue, putting together a new crew to break into the most secure vault in the world and find the real traitor.
Showpiece: the vault monitor, with noise, heat and weight. Door: the red light, green light chewing gum. Place: an agent file screen. Game: the vault. Invite: a video cassette that will self destruct."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Mission: Impossible (1996)";KEY='mission-impossible-1996';PRE='mi'
STILLS={'ethan':(67,),'claire':(6,),'crew':(16,),'sarah':(28,),'vault':(8,),'aquarium':(5,)
}
CREDIT="Mission: Impossible (1996), Paramount Pictures. Still via TMDB.";SHORT='Mission: Impossible (1996). Still via TMDB.'
INK=(22,24,30);RED=(200,36,40);STEEL=(120,132,148);ICE=(80,150,210);CREAM=(242,242,240);DARK=(16,18,24)
S=lambda i:f'mi-{i}'
TERM=(150,230,170);NIGHTG=(10,26,24);GO=(40,160,84);STOP=(214,40,38)
stock=lambda k:NIGHTG
NAME=dict(x=560,y=250,w=540,s=112)
FIELDS=dict(guest=dict(x=540,y=560,w=720,s=120,f='felt',rot=-1,col=[22,24,30],a='m'),host=dict(x=360,y=1500,w=600,s=84,col=[240,240,236]),day=dict(x=360,y=1610,w=330,s=84,col=[240,240,236]),time=dict(x=760,y=1610,w=210,s=84,col=[240,240,236]))
CAST=[dict(n='Ethan',st='ethan',f=(0.46, 0.4, 0.78),job='You always have a plan B. Have a backup plan for everything tonight, even where to sit.'),
 dict(n='Claire',st='claire',f=(0.22, 0.36, 0.68),job='You are hard to read. Answer every question with a question.'),
 dict(n='Luther',st='crew',f=(0.32, 0.34, 0.62),job='You are the tech expert. Fix anything that goes wrong, like the remote or the lights.'),
 dict(n='Krieger',st='crew',f=(0.65, 0.39, 0.68),job='You do not trust anyone. Check your food has not been swapped before each bite.'),
 dict(n='Sarah',st='sarah',f=(0.5, 0.42, 0.82),job='You are calm under pressure. Keep the conversation going if it ever goes quiet.'),
 dict(n='The Vault',st='vault',f=(0.52, 0.5, 1.0),job='You are impossible to get into. Guard the dessert until it is time.')]
GSTOCK=[CREAM,(232,236,240)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def scope(p,x,y,s=1.):
    """a little crosshair, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-20*s,x+20*s,y+20*s),outline=255,width=3),INK,1.)
    p.lines([(x-26*s,y,x-8*s,y),(x+8*s,y,x+26*s,y),(x,y-26*s,x,y-8*s),(x,y+8*s,x,y+26*s)],INK,2)
def card(p,n):
    c1=(RED,ICE)[n];c2=(ICE,RED)[n]
    p.text(90,240,'The vault','Oswald',140,c1,'ls',1480,wt=600)
    p.text(90,360,'SNEAK THE PRIZE AWAY WITHOUT A SOUND','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the guard. The guard sits blindfolded with a prize in front of them, like a set of keys. The host silently points to one agent, who has to creep up and take the prize. If the guard hears them and points right at them, they are caught. Get away clean and you score a point.','BarlowCondensed-Medium',46,1480,INK,1.28)
    p.text(90,840,'SUCCESSFUL HEISTS','Oswald',38,c2,'ls',1480,wt=600)
    for i in range(6):
        y=920+i*80;p.text(110,y,'Agent '+str(i+1),'BarlowCondensed-Medium',44,INK,'ls',340);p.lines([(460,y+10,1000,y+10)],(150,154,160),2)
    p.text(90,1450,'BEST GUARD','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'TARGETS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,154,160),2)
        for q in range(5):scope(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points cleans up. Quietly.','BarlowCondensed-Medium',42,INK,'ls',1480)
def door(low):
    p=Page(2480,3508,(222,226,230),9701,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    # one stick of gum: red end, green end
    p.block(300,110,2180,1180,STOP,60,1.);p.block(300,2330,2180,3400,GO,60,1.);W=p.on(WHITE)
    p.block(300,900,2180,1180,STOP,0,1.,0);p.block(300,2330,2180,2600,GO,0,1.,0)
    if not p.low:p.lines([(x,150,x,1130) for x in range(420,2100,150)],p.on((236,90,84)),5);p.lines([(x,2380,x,3360) for x in range(420,2100,150)],p.on((90,196,124)),5)
    p.text(1240,560,'RED LIGHT','ArchivoBlack',330,W,'ms',1700);p.text(1240,760,'No running, no shouting','BarlowCondensed-Bold',130,W,'ms',1600);p.text(1240,910,'and no gum near the fish tank','BarlowCondensed-Bold',130,W,'ms',1600)
    p.bleed(S('aquarium'),(.04,0,.96,1),0,1180,2480,1150,1.12)
    p.text(1240,2760,'GREEN LIGHT','ArchivoBlack',330,W,'ms',1700);p.text(1240,2960,'Dinner is on the table','BarlowCondensed-Bold',130,W,'ms',1600);p.text(1240,3220,'MISSION: IMPOSSIBLE TONIGHT','Oswald',128,W,'ms',1650,wt=600)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(16,20,26),9703,low,tex='Paper001',amt=.2);p.CREDIT=CREDIT;T='ShareTechMono';C=p.on((214,224,232));RD=p.on((250,80,70));GR=p.on((120,220,140))
    p.text(110,190,'THE VAULT','Michroma',130,C,'ls',1500);p.text(2370,130,'CEILING CAMERA',T,64,C,'rs');p.text(2370,210,'ONE GUARD, IN THE BATHROOM',T,54,RD,'rs')
    p.bleed(S('vault'),(.13,0,.96,1),110,290,2260,1530,1.02);p.box(110,290,2370,1820,C,8)
    lw=p.low;p.low=False;p.slip(1960,1660,700,170,-2,(250,248,240),lambda q:q.hand(350,112,'do not sneeze',size=130,col=RED,seed=4,a='m',w=640),5);p.low=lw
    M=[('NOISE','ANYTHING ABOVE A WHISPER',.42,'you, breathing','cutlery'),('HEAT','ONE DEGREE TOO WARM',.6,'body heat','someone opened the oven'),('FLOOR','THE WEIGHT OF ONE DROP',.12,'nothing yet','a pea')]
    for i,(a,b,v,m,z) in enumerate(M):
        y=1960+i*430;p.text(110,y+70,a,'Michroma',86,C,'ls',620);p.text(110,y+150,'ALARM: '+b,T,46,RD,'ls',760)
        x0,x1=920,2370;p.box(x0,y,x1,y+110,C,6)
        n=36;w=(x1-x0-40)/n
        for j in range(n):
            q=j/n;col=(90,200,120) if q<.55 else (240,190,60) if q<.8 else (230,60,50)
            if q<v:p.block(x0+20+j*w,y+20,x0+20+j*w+w-10,y+90,col,3,1.,4)
        xx=x0+20+.84*(x1-x0-40);p.lines([(xx,y-24,xx,y+134)],RD,9)
        X=x0+20+v*(x1-x0-40);p.lines([(X,y+116,X,y+180)],GR,5);p.text(X+20 if v<.5 else X-20,y+216,m,T,56,GR,'ls' if v<.5 else 'rs');p.lines([(xx,y+134,xx,y+250)],RD,5);p.text(x1,y+310,z,T,56,RD,'rs')
    p.text(1240,3290,'TONIGHT\'S TARGET: THE LAST BIT OF DESSERT','Michroma',62,C,'ms',2260);p.text(1240,3400,'Lower yourself in slowly. Leave the plate exactly where you found it.','BarlowCondensed-Medium',84,C,'ms',2260)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    C=p.on(TERM);T='ShareTechMono'
    if not p.low:p.C[::5]*=.8
    p.box(20,20,CW-20,F-20,C,5,18);p.bleed(S(c['st']),face(c['f'],.92),54,54,424,460,1.12,credit=False);p.box(54,54,478,514,C,5)
    p.block(520,54,1126,116,TERM,0,1.);p.text(540,102,'AGENT FILE. TOP SECRET',T,50,p.on(NIGHTG),'ls',570)
    p.block(520,140,1126,300,(236,250,240),0,1.);p.box(520,140,1126,300,C,4)
    for i,(a,b) in enumerate((('ALIAS',c['n']),('STATUS','hungry'),('LAST SEEN','near the snacks'))):p.text(524,368+i*66,a,T,44,C,'ls');p.text(760,368+i*66,b,T,50,p.on(WHITE),'ls',360)
def back(p,k,c):
    C=p.on(TERM);p.box(20,20,CW-20,F-20,C,5,18);p.text(60,112,'YOUR MISSION','Michroma',62,C,'ls',660);p.text(1120,110,c['n'],'Oswald',46,p.on(WHITE),'rs',340,wt=600);p.lines([(60,142,1120,142)],C,5);job(p,c,60,180,1060,60,'BarlowCondensed-Medium',p.on(WHITE),lead=1.24);p.text(60,494,'If caught, we have never met you.','BarlowCondensed-Medium',48,C,'ls',1060)
def invite(k):
    p=Page(IW,IH,(34,36,42),9740+k,tex='Paper006',amt=1.1);p.CREDIT=SHORT;W=(240,240,236)
    # a video cassette: label, window, two reels
    p.box(40,40,1040,1290,(78,82,92),10,26);p.block(110,120,970,640,(246,242,228),10,1.)
    for i,c_ in enumerate((STOP,(236,150,50),(240,206,80))):p.block(110,120+i*26,970,146+i*26,c_,0,1.)
    p.text(540,310,'FOR YOUR EYES, THEN THE BIN','ArchivoBlack',52,INK,'ms',800);p.text(140,400,'AGENT','Oswald',40,INK,'ls',wt=600);p.lines([(140,600,940,600)],INK,4)
    p.block(110,700,970,1200,(16,17,20),30,1.);p.box(110,700,970,1200,(78,82,92),6,30)
    for x,r in((272,120),(808,86)):
        p.draw(lambda d:d.ellipse((x-r-16,950-r-16,x+r+16,950+r+16),fill=255),(58,44,38),1.);p.draw(lambda d:d.ellipse((x-58,950-58,x+58,950+58),fill=255),(220,220,214),1.);p.draw(lambda d:[d.polygon([(x+58*np.cos(a-.14),950+58*np.sin(a-.14)),(x+58*np.cos(a+.14),950+58*np.sin(a+.14)),(x+34*np.cos(a),950+34*np.sin(a))],fill=255) for a in np.linspace(0,2*np.pi,7)[:-1]],(16,17,20),1.)
    p.bleed(S(CAST[k]['st']),face(CAST[k]['f'],270/380),406,760,270,380,1.12)
    p.text(540,1376,'PARTNER: '+CAST[k]['n'].upper(),'ShareTechMono',52,W,'ms',900)
    for y,s in((1500,'HOST'),(1610,'WHEN')):p.text(110,y,s,'Oswald',46,W,'ls',wt=600);p.lines([(350,y+18,970,y+18)],W,3)
    p.text(540,1734,'MISSION: IMPOSSIBLE, AFTER DINNER','Oswald',56,(250,96,84),'ms',900,wt=600);p.text(540,1830,'This invite will self destruct if you are late','BarlowCondensed-Medium',52,W,'ms',900);return p
TABLE=(20,22,30);ORDER="open sandwiches|crackers|cheese stacks|goulash|snapper|pastry|ginger shandy"
META={'host': 'the quartermaster of a secret safe house', 'door': ('Door sign: red light, green light', 'A giant stick of the red and green chewing gum with a still of the restaurant tank bursting in the middle'), 'show': ('The vault monitor', 'The vault from the ceiling camera with three alarm meters for noise, heat and the floor. One pea sets it off.'), 'place': ('Agent file place cards', 'Six agent file screens with a photo and an alias, and a mission on the back'), 'game': ('The vault', 'Sneak a prize away from a blindfolded guard without being heard, then targets for the food'), 'whole': 'The Mission: Impossible kit laid out flat: a red light, green light door sign, the vault monitor, agent file place cards, a vault game card and a video cassette', 'inside': ['Red light, green light for the door', 'The vault monitor', 'An agent file and a mission for each guest', 'A vault card for the table', "A video cassette for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
