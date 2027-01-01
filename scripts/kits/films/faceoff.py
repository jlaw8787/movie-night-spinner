"""Face/Off (1997). An agent and the man he is hunting end up wearing each other's faces.
Showpiece: the swap sheet, a face split down the middle with a note on who owns what. Door: a sign that works either way up, one side for each of them. Place: a sterile pouch with the face inside, peel here. Game: mix and match faces. Invite: the choir programme."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Face/Off (1997)";KEY='face-off-1997';PRE='fo'
STILLS={'castor':(11,),'hangar':(21,),'sasha':(24,),'church':(19,),'cell':(23,),'boat':(26,),'scan':(13,)
}
CREDIT="Face/Off (1997), Paramount Pictures. Still via TMDB.";SHORT='Face/Off (1997). Still via TMDB.'
INK=(20,22,26);RED=(200,32,40);CREAM=(244,242,236);STEEL=(70,90,110);ORANGE=(236,120,40);GREY=(150,154,160)
S=lambda i:f'fo-{i}'
NAVY=(24,44,84);BLOOD=(150,24,30);MINT=(206,226,220);GOLD=(232,186,84);MAROON=(96,16,30)
stock=lambda k:(226,236,240)
NAME=dict(x=640,y=322,w=440,s=112)
FIELDS=dict(guest=dict(x=540,y=1300,w=800,s=112,f='felt',rot=-1,col=[60,14,20],a='m'),host=dict(x=430,y=1440,w=530,s=96,col=[26,48,142]),day=dict(x=430,y=1560,w=330,s=96,col=[26,48,142]),time=dict(x=800,y=1560,w=180,s=96,col=[26,48,142]))
CAST=[dict(n='Castor Troy',st='castor',f=(.39,.48,.84),fi=(.39,.5,1.),job='You are the life of the party. Burst into a little dance once tonight, for no reason at all.'),
 dict(n='Sean Archer',st='hangar',f=(.69,.155,.31),fi=(.7,.17,.34),g=1.1,job='You cannot switch off from work. Question one person about where they were before dinner.'),
 dict(n='Sasha',st='sasha',f=(.54,.45,.82),fi=(.56,.5,1.),g=1.3,job='You can tell when someone is not quite themselves. Call out anyone who acts out of character.'),
 dict(n='Archer, Probably',st='church',f=(.74,.43,.82),fi=(.74,.5,1.),g=1.25,job='You look like somebody else tonight. Swap seats with the person opposite between courses.'),
 dict(n='Castor, Probably',st='cell',f=(.37,.25,.5),fi=(.36,.25,.5),g=1.15,job='You are suspiciously good at being nice. Give each person a compliment and enjoy it a bit too much.'),
 dict(n='The Speedboat',st='boat',f=(.5,.55,.7),job='You are fast. Be first to clear your plate tonight, then help someone else clear theirs.')]
GSTOCK=[CREAM,(238,236,230)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
def peach(p,x,y,s=1.):
    """a peach, for scores"""
    p.draw(lambda d:d.ellipse((x-20*s,y-18*s,x+20*s,y+22*s),outline=255,width=3),INK,1.)
    p.draw(lambda d:d.arc((x-6*s,y-18*s,x+14*s,y+22*s),110,250,fill=255,width=2),INK,1.)
    p.draw(lambda d:d.ellipse((x+2*s,y-30*s,x+18*s,y-20*s),outline=255,width=2),INK,1.)
def ovalface(p,x,y,w,h):
    p.draw(lambda d:d.ellipse((x-w//2,y-h//2,x+w//2,y+h//2),outline=255,width=4),INK,1.)
    for i in range(x-w//2-40,x+w//2+40,40):p.lines([(i,y,i+20,y)],GREY,3)
def card(p,n):
    c1=(RED,STEEL)[n];c2=(STEEL,RED)[n]
    p.text(90,240,'Mix and match faces','Oswald',120,c1,'ls',1480,wt=600)
    p.text(90,360,'EVERYONE NEEDS A PEN AND A SCRAP OF PAPER','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Everyone draws the top half of a face, down to the nose, then folds the paper over so nobody can see it. Pass it left. Without peeking, draw the bottom half: mouth, chin, maybe a beard. Unfold them all. Everyone votes for the best new face. Each vote is a point to both artists.','BarlowCondensed-Medium',46,1480,INK,1.28)
    ovalface(p,450,1100,400,500);ovalface(p,1150,1100,400,500)
    p.text(450,790,'TOP HALF','Oswald',34,c2,'ms',300,wt=600);p.text(1150,790,'TRY IT HERE FIRST','Oswald',34,c2,'ms',500,wt=600)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',600,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'PEACHES FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):peach(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points does the dishes, with somebody else\'s hands.','BarlowCondensed-Medium',42,INK,'ls',1480)
def half(low,which):
    q=Page(2480,1754,(250,250,250) if low else (NAVY,BLOOD)[which],2801+which,low,tex='Paper006',amt=.8);q.CREDIT=CREDIT;W=q.on(CREAM);G=q.on((150,190,230),) if not which else q.on(GOLD)
    q.box(70,70,2410,1660,G,8)
    T=(('ARCHER LIVES HERE','He seems a bit different lately.','Shoes off. Hands where we can see them.'),('CASTOR LIVES HERE','Nicest he has ever been.','Dance in. Help yourself to the peaches.'))[which]
    q.text(1240,330,T[0],'Oswald',290,W,'ms',2140,wt=700)
    q.photo(S(('church','cell')[which]),((.06,.02,1,1),(.04,.0,.99,1))[which],1290,800,830,930,(-1.2,1.2)[which],(1.3,1.15)[which],border=24,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    y=q.para(1590,530,T[1],'Oswald',122,740,G,1.16,wt=600);q.para(1590,y+50,T[2],'BarlowCondensed-Medium',92,720,W,1.1)
    q.text(1240,1540,'FACE/OFF TONIGHT, WITH DINNER','Oswald',120,G,'ms',2100,wt=600);return q
def door(low):
    p=Page(2480,3508,(250,250,250),2801,low);p.CREDIT=CREDIT;a,b=half(low,0),half(low,1);p.C[:1754]=a.C;p.C[1754:]=b.C[::-1,::-1]
    wipe(p,520,1690,1960,1820);p.block(520,1690,1960,1818,CREAM,62,1.,8);p.text(1240,1780,'IF HE LOOKS LIKE THE OTHER ONE, TURN ME OVER','Oswald',70,INK,'ms',1340,wt=600)
    return p.out('door-black' if low else 'door')
def bez(a,b,c,d,n=24):return [tuple((1-t)**3*np.array(a)+3*(1-t)**2*t*np.array(b)+3*(1-t)*t*t*np.array(c)+t**3*np.array(d)) for t in np.linspace(0,1,n)]
def mapface(p,cx,cy,s):
    """a surgeon's chart of a face, ruled with contour lines. Nobody's face in particular"""
    L=p.on(NAVY);R=p.on(BLOOD);X=lambda P,m:[(cx+m*a*s,cy+b*s) for a,b in P]
    H=bez((0,-1.28),(.55,-1.28),(.86,-.95),(.86,-.45))+bez((.86,-.45),(.86,.1),(.8,.5),(.6,.86))+bez((.6,.86),(.45,1.12),(.24,1.27),(0,1.27))
    E=bez((.86,-.28),(1.03,-.36),(1.0,.06),(.84,.2));N=bez((0,1.27),(0,1.27),(.3,1.2),(.46,1.04))+[(.48,1.5),(.95,1.72)]
    hw=lambda y:float(np.interp(y,[b for a,b in H],[a for a,b in H]))
    for m,c,f in((-1,L,(214,226,242)),(1,R,(246,218,214))):
        if not p.low:p.draw(lambda d:d.polygon(X(H+[(0,-1.28)],m),fill=255),f,.9)
        for y in np.arange(-1.12,1.2,.12):
            w=hw(y);q=[(w*t,y+.10*(1-t*t)*(1 if y>-.1 else -.7)-.05*np.exp(-((t-.0)/.16)**2)*(abs(y-.12)<.3)) for t in np.linspace(0,1,22)];p.draw(lambda d:d.line(X(q,m),fill=255,width=3,joint='curve'),c,.55)
        for t in(.2,.4,.6,.8):p.draw(lambda d:d.line(X([(hw(y)*t*(1+.06*np.cos(y*2)),y) for y in np.linspace(-1.2,1.18,40)],m),fill=255,width=3,joint='curve'),c,.5)
        for P,w in((H,10),(E,8),(bez((.16,-.2),(.3,-.34),(.5,-.34),(.62,-.18)),9),(bez((.16,-.2),(.3,-.1),(.5,-.1),(.62,-.18)),8),(bez((.12,-.42),(.3,-.58),(.52,-.56),(.68,-.42)),16),(bez((.06,-.3),(.1,.1),(.2,.22),(.19,.32)),7),(bez((.19,.32),(.17,.42),(.06,.36),(0,.42)),8),(bez((0,.64),(.1,.58),(.22,.62),(.34,.7)),8),(bez((0,.72),(.12,.71),(.24,.71),(.34,.7)),6),(bez((0,.86),(.12,.86),(.26,.8),(.34,.7)),8),(N,8)):p.draw(lambda d,P=P,w=w:d.line(X(P,m),fill=255,width=w,joint='curve'),c,.95)
        x,y=cx+m*.39*s,cy-.2*s;p.draw(lambda d:d.ellipse((x-.085*s,y-.085*s,x+.085*s,y+.085*s),outline=255,width=8),c);p.draw(lambda d:d.ellipse((x-.035*s,y-.035*s,x+.035*s,y+.035*s),fill=255),c)
    for y in range(int(cy-1.42*s),int(cy+1.6*s),44):p.lines([(cx,y,cx,y+26)],INK,7)
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (228,240,236),2803,low,tex='Paper001',amt=.5,folds=(1754,));p.CREDIT=CREDIT;L=p.on(NAVY);R=p.on(BLOOD)
    if not low:
        for x in range(0,2480,62):p.lines([(x,0,x,3508)],(206,226,220),2)
        for y in range(0,3508,62):p.lines([(0,y,2480,y)],(206,226,220),2)
    p.text(1240,246,'WHOSE IS WHOSE','Oswald',200,INK,'ms',2100,wt=700);p.text(1240,330,'KEEP THIS SOMEWHERE SAFE. YOU WILL NEED IT TO PUT EVERYBODY BACK','CourierPrime-Bold',54,INK,'ms',2200)
    wipe(p,120,390,1180,540);wipe(p,1300,390,2360,540)
    p.block(120,390,1200,540,NAVY,10,1.);p.text(660,500,'SEAN ARCHER','Oswald',110,p.on(CREAM),'ms',980,wt=600);p.block(1280,390,2360,540,BLOOD,10,1.);p.text(1820,500,'CASTOR TROY','Oswald',110,p.on(CREAM),'ms',980,wt=600)
    mapface(p,1240,1320,500)
    def note(y,a,b,left,tx,ty):
        x=130 if left else 2350;c=L if left else R;p.text(x,y,a,'Oswald',74,c,'ls' if left else 'rs',520,wt=600)
        for i,l in enumerate(wrap(b,'BarlowCondensed-Medium',60,430)):p.text(x,y+66+i*62,l,'BarlowCondensed-Medium',60,INK,'la' if 0 else ('ls' if left else 'rs'))
        e=x+(width(a,'Oswald',74,600)+24)*(1 if left else -1);m=720 if left else 1760;p.lines([(int(e),y-26,m,y-26),(m,y-26,int(tx),int(ty))],c,5);p.cut_dot(tx,ty,13,NAVY if left else BLOOD,c,2)
    note(760,'HAIR','Trimmed to match. He hates it.',True,980,760);note(1080,'EYES','His own. They give it away.',True,960,1230);note(1400,'NOSE','On loan.',True,1180,1470);note(1740,'FACE','Keep on ice. Do NOT lose it.',True,960,1740)
    note(760,'HAIR','Better before.',False,1500,760);note(1080,'EYES','Also his own. Look closely.',False,1520,1230);note(1400,'VOICE','A tiny chip. Say something.',False,1330,1990);note(1740,'GRIN','Comes as standard.',False,1370,1660)
    p.photo(S('scan'),(0,0,1,1),1060,596,720,2560,-1.6,1.08,border=28,tapes=((-.88,-.97,-34),(.88,-.97,34)))
    p.hand(720,3010,'halfway there. looking good','GochiHand',104,FELT,-1,4,1100,'m')
    p.text(1380,2330,'CHECK BEFORE LETTING HIM IN','Oswald',92,INK,'ls',980,wt=600)
    for i,t in enumerate(('Does he remember how you met?','Is he suddenly great at his job?','Did he wash up without being asked?','Is he dancing?')):
        y=2460+i*132;p.box(1380,y-62,1450,y+8,INK,6,6);p.text(1490,y,t,'BarlowCondensed-Medium',78,INK,'ls',870)
    p.hand(1415,2856,'X','PermanentMarker',110,RED,0,9,None,'m')
    p.text(1380,3000,'One tick: it is not him.','BarlowCondensed-Bold',84,R,'ls',960)
    p.lines([(140,3180,2340,3180)],INK,5);p.text(140,3260,'SIGNED, THE PATIENT','CourierPrime-Bold',46,INK,'ls')
    p.hand(480,3400,'S. Archer','NothingYouCouldDo',150,(24,44,110),-2,11,760);p.strike([(440,3380),(760,3350),(1130,3330)],(150,24,30),11);p.hand(1400,3400,'C. Troy, no, the other one','NothingYouCouldDo',120,(150,24,30),-1,12,920)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    B=(40,110,160)
    if not p.low:p.draw(lambda d:d.rectangle((36,40,CW-28,F-26),fill=255),(120,140,150),.4,8)
    wipe(p,28,28,CW-36,F-34);p.block(28,28,CW-36,F-34,(244,248,250),10,1.,6)
    p.block(28,28,CW-36,92,B,0,1.,5);p.text(60,78,'STERILE','Oswald',50,p.on(WHITE),'ls',wt=600,sp=4);p.text(830,78,'ONE FACE. FRAGILE','Oswald',44,p.on(WHITE),'rs',560,wt=600)
    # the seal, a row of chevrons
    p.lines([l for x in range(40,CW-60,34) for l in((x,F-78,x+15,F-50),(x+15,F-50,x+30,F-78))],p.on((150,180,200)),6)
    p.block(64,116,520,F-94,(214,226,232),24,1.,5);p.cut(S(c['st']),face(c['f'],428/308),428,308,292,284,lambda d,w,h:d.rounded_rectangle((0,0,w,h),36,fill=255),0,c.get('g',1.06))
    p.text(292,F-81,SHORT,'CourierPrime-Regular',14,INK,'ms')
    p.text(590,186,'IF FOUND, RETURN TO','CourierPrime-Bold',34,INK,'ls',340);p.block(590,204,1100,358,WHITE,8,1.);p.box(590,204,1100,358,p.on(B),5,8)
    p.text(590,430,c['n'],'Oswald',60,p.on(RED),'ls',500,wt=600)
    # the corner that is already lifting
    P=[(CW-236,28),(CW-36,28),(CW-36,180)];wipe(p,CW-238,26,CW-34,182) if 0 else None
    poly(p,P,(206,220,228),1.,5,B if not p.low else INK);poly(p,[(CW-236,28),(CW-36,180),(CW-206,164)],(252,253,254),1.,5,B if not p.low else INK);p.text(CW-170,136,'PEEL','Oswald',36,p.on(B),'ms',90,wt=600,rot=-37)
def back(p,k,c):
    p.block(0,0,CW,F,CREAM,0,1.,0);p.block(0,0,CW,126,NAVY if k%2==0 else BLOOD,0,1.,5);p.text(60,92,'Who you are tonight','Oswald',72,p.on(CREAM),'ls',660,wt=600);p.text(CW-60,90,c['n'],'BarlowCondensed-Bold',48,p.on(GOLD),'rs',400);job(p,c,60,162,1060,59,'BarlowCondensed-Medium',lead=1.24);p.text(60,500,'Keep a straight face. Whoever\'s it is.','BarlowCondensed-Bold',48,p.on(RED),'ls',1060)
def invite(k):
    p=Page(IW,IH,MAROON,2840+k,tex='Paper006',amt=.9);p.CREDIT=SHORT;c=CAST[k];G=GOLD
    p.box(36,36,IW-36,IH-36,G,6);p.box(54,54,IW-54,IH-54,G,3);p.text(540,184,'Hallelujah','PinyonScript',160,G,'ms',880);p.text(540,304,'AN EVENING WITH THE CHOIR','Cinzel',54,CREAM,'ms',860,wt=700)
    O=ogee(700,750,190,340,.5);im=lambda d,w,h:d.polygon([((x-190)/700*w,(y-340)/750*h) for x,y in O],fill=255)
    p.cut(S(c['st']),face(c.get('fi',c['f']),700/760) if k!=5 else face((.47,.55,.8),700/760),700,750,540,715,im,0,c.get('g',1.06),.9,True);p.draw(lambda d:d.line(O+O[:1],fill=255,width=12,joint='curve'),G)
    p.block(90,1130,990,1630,(246,238,220),8,1.);p.text(130,1176,'RESERVED FOR','Cinzel',34,MAROON,'ls',wt=700);p.lines([(130,1328,950,1328)],MAROON,4)
    for y,s in((1434,'CHOIR MASTER'),(1554,'FIRST NOTE')):p.text(130,y,s,'Cinzel',38,MAROON,'ls',280,wt=700);p.lines([(420,y+24,950,y+24)],MAROON,3)
    p.text(540,1736,'Face/Off, with dinner','Cinzel',76,G,'ms',880,wt=700);p.text(540,1812,'The priest in the front row is a wonderful dancer.','BarlowCondensed-Medium',46,CREAM,'ms',880);return p
TABLE=(40,44,50);ORDER="cheddar stacks|grilled cheese|peach slices|roast chicken|sloppy joes|peach cobbler|bellini"
META={'host':'the warden who checks every face','door':('Door sign: two faces, one sign','A sign that works either way up. Archer lives here one way, Castor the other, with both of them from the film'),'show':('The swap sheet','A surgeon\'s chart of a face split down the middle, with a note on who owns what and how to tell if it is really him'),'place':('Sterile pouch place cards','Six sterile pouches with a face inside and a corner already peeling, and who you are tonight on the back'),'game':('Mix and match faces','Draw the top half of a face, fold, pass, and the next person draws the bottom half, then peaches for the food'),'whole':'The Face/Off kit laid out flat: a turn me over door sign, the swap sheet, sterile pouch place cards, a mix and match faces game card and a choir programme invite','inside':['A sign for the door that works both ways up','The swap sheet','A face in a pouch and a secret job for each guest','A mix and match faces card for the table',"A choir programme for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
