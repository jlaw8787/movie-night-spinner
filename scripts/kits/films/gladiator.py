"""Gladiator (2000). Maximus, a Roman general, is betrayed by the new emperor Commodus, sold as a slave and fights his way to the Colosseum, where the crowd decides everything.
Showpiece: the programme for a day of games at the Colosseum. Door: a numbered entrance arch of the Colosseum. Place: a wax tablet in a wooden frame. Game: the food bracket, pick the winners before the table votes. Invite: an entry token for the games."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Gladiator (2000)";KEY='gladiator-2000';PRE='gl'
STILLS={
 'max':(3,),
 'commodus':(28,),
 'lucilla':(66,),
 'three':(38,),
 'marcus':(53,),
 'tiger':(1,),
 'arena':(65,),
 'outside':(48,),
 'crowd':(59,),
 'petals':(39,),
 'wheat':(47,),
 'bust':(22,),
 'wide':(32,)
}
CREDIT="Gladiator (2000), DreamWorks Pictures and Universal Pictures. Still via TMDB.";SHORT='Gladiator (2000). Still via TMDB.'
INK=(36,28,22);RED=(142,30,28);DRED=(92,22,20);GOLD=(190,146,60);SAND=(226,206,164);STONE=(222,212,192);DSTONE=(96,86,72);WAX=(214,178,112);WOOD=(150,104,62);LEAF=(84,110,50);PURPLE=(84,36,78);CREAM=(246,238,218)
S=lambda i:f'gl-{i}'
CAST=[dict(n='Maximus',st='max',crop=(0.38,0.0,0.74,0.62),g=1.05,job='You are a farmer who would rather be at home. Mention your wheat fields at least twice. If anyone asks your name, do not give it until dessert.'),
 dict(n='Commodus',st='commodus',crop=(0.44,0.14,0.8,0.86),g=1.25,job='You are the emperor and you want to be loved. Settle every argument with your thumb, up or down. Sulk if anyone gets a bigger cheer than you.'),
 dict(n='Lucilla',st='lucilla',crop=(0.34,0.02,0.74,0.7),g=1.15,job='You are the emperor\'s sister and cleverer than him. Agree with him out loud. Then whisper the opposite to the person next to you.'),
 dict(n='Juba',st='three',crop=(0.36,0.06,0.66,0.86),g=1.1,job='You are calm when everyone else is not. If anyone gets worked up, tell them quietly that it is not their time yet. Keep a small secret in your pocket.'),
 dict(n='Marcus Aurelius',st='marcus',crop=(0.0,0.0,0.34,0.62),g=1.0,job='You are the old emperor and a philosopher. Ask the table what Rome is, then answer it yourself, at length. Choose a successor by dessert. Not your son.'),
 dict(n='The Tiger',st='tiger',crop=(0.24,0.44,0.62,0.86),g=1.0,job='You are on a long chain held by somebody else. Prowl once round one guest\'s chair. Growl softly whenever someone says the word arena.')]
stock=lambda k:CREAM
NAME=dict(x=500,y=306,w=560,s=104)
GSTOCK=[CREAM,(238,232,216)]
DISH=dict(x=130,y=(2196,2286),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1306,w=600,s=94,f='felt',rot=-1,col=[36,28,22],a='m'),host=dict(x=390,y=1500,w=470,s=72),day=dict(x=390,y=1606,w=280,s=72),time=dict(x=790,y=1606,w=160,s=72))
def laurel(p,cx,cy,r,col=LEAF,n=7,lw=3):
    """a laurel wreath, two branches meeting at the foot and open at the top"""
    e=p.on((50,70,30),TONER)
    p.draw(lambda d:[d.arc((cx-r,cy-r,cx+r,cy+r),100,235,fill=255,width=lw),d.arc((cx-r,cy-r,cx+r,cy+r),-55,80,fill=255,width=lw)],e)
    L=r*.46;W=r*.15
    for sd in(-1,1):
        for i in range(n):
            t=np.radians(100+i*120/(n-1)) if sd<0 else np.radians(80-i*120/(n-1))
            x,y=cx+r*np.cos(t),cy+r*np.sin(t)
            g=t+(np.pi/2 if sd<0 else -np.pi/2)
            for side in(-1,1):
                q=g+side*.6;ux,uy=np.cos(q),np.sin(q);vx,vy=-uy,ux
                P=[(x,y),(x+ux*L*.5+vx*W,y+uy*L*.5+vy*W),(x+ux*L,y+uy*L),(x+ux*L*.5-vx*W,y+uy*L*.5-vy*W)]
                if not p.low:p.draw(lambda d,P=P:d.polygon(P,fill=255),col,1.)
                p.draw(lambda d,P=P:d.line(P+P[:1],fill=255,width=max(2,lw-1)),e)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else STONE,1101,low,tex='Paper001',amt=.7);p.CREDIT=CREDIT
    if not p.low:
        for y in range(0,3508,230):
            o=(y//230)%2*240
            p.lines([(0,y,2480,y)]+[(x+o,y,x+o,y+230) for x in range(0,2480,480)],(196,184,160),3)
    arch=lambda d,o=0:[d.pieslice((260-o,140-o,2220+o,2100+o),180,360,fill=255),d.rectangle((260-o,1120,2220+o,3380+o),fill=255)]
    p.draw(lambda d:arch(d,70),(206,194,170) if not p.low else TONER,1. if not p.low else .0)
    if not p.low:p.draw(arch,CREAM,1.)
    p.draw(lambda d:[d.arc((260,140,2220,2100),180,360,fill=255,width=12),d.line((260,1120,260,3380),fill=255,width=12),d.line((2220,1120,2220,3380),fill=255,width=12),d.line((260,3380,2220,3380),fill=255,width=12)],DSTONE)
    K=[(1110,60),(1370,60),(1340,300),(1140,300)]
    if not p.low:p.draw(lambda d:d.polygon(K,fill=255),STONE,1.)
    p.draw(lambda d:d.line(K+K[:1],fill=255,width=6),DSTONE)
    p.text(1240,240,'LII','Cinzel',140,INK,'ms',220,wt=700)
    p.text(1240,540,'FLAVIAN AMPHITHEATRE','Cinzel',104,p.on(RED,TONER),'ms',1380,wt=700)
    p.text(1240,650,'ENTRANCE FIFTY-TWO. UPPER SEATS','Cinzel',62,INK,'ms',1500,wt=500)
    laurel(p,1240,800,80,n=7)
    p.photo(S('arena'),(.0,.0,1,1),1660,934,1240,1440,-1,1.05,border=22,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Gladiators enter by the tunnel.','Spectators by the stairs.','Senators keep to the front rows.','Tigers stay on their chains.')):p.text(1240,2140+i*130,t,'Cinzel',80,INK,'ms',1800,wt=500)
    p.lines([(620,2720,1860,2720)],p.on(GOLD,TONER),5)
    p.text(1240,2900,'THE GAMES TONIGHT, WITH DINNER','Cinzel',96,p.on(RED,TONER),'ms',1800,wt=700)
    p.text(1240,3090,'Gladiator','PinyonScript',170,INK,'ms',1800)
    p.text(1240,3240,'Bread is provided. Be entertained.','Cinzel',58,INK,'ms',1800,wt=500)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (70,30,26),1103,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def prog(q):
        if not q.low:q.block(0,0,1900,300,RED,0,1.)
        q.text(950,170,'LUDI','Cinzel',150,q.on(CREAM,TONER),'ms',1700,wt=800)
        q.text(950,260,'GAMES IN HONOUR OF THE EMPEROR COMMODUS','Cinzel',52,q.on(GOLD,TONER),'ms',1760,wt=600)
        q.text(950,400,'The order of the day, in the Flavian Amphitheatre','IMFell',62,INK,'ms',1760)
        q.lines([(200,440,1700,440)],q.on(GOLD,TONER),4)
        R=[('FIRST LIGHT','The beasts','Brought from every corner of the empire. Please do not feed them.'),
           ('MORNING','Bread for the crowd','Courtesy of the Emperor. Catch what you can.'),
           ('NOON','The fall of Carthage','A re-enactment. The new gladiators from the provinces play Carthage. Rome is expected to win. Rome always wins.'),
           ('AFTERNOON','Tigris of Gaul','Undefeated. Faces the Spaniard, with tigers on chains at the edges of the sand.'),
           ('EVENING','The Emperor\'s thumb','Up or down. The crowd may make suggestions, loudly.')]
        y=540
        for a,b,c in R:
            q.text(90,y+50,a,'Cinzel',40,q.on(RED,TONER),'ls',330,wt=700)
            q.text(440,y+56,b,'Cinzel',66,INK,'ls',1380,wt=700)
            y=q.para(440,y+130,c,'IMFell',50,1380,INK,1.3)+40;q.lines([(90,y,1810,y)],(170,150,120),2);y+=30
        q.text(950,y+80,'\u201cAre you not entertained?\u201d','IMFell',84,q.on(RED,TONER),'ms',1700)
        q.text(950,y+160,'The Spaniard, at an earlier show in the provinces','IMFell',44,INK,'ms',1700)
        q.text(950,y+280,'Rose petals by courtesy of the Senate. Mind the trap doors.','IMFell',48,INK,'ms',1760)
        laurel(q,950,y+410,62,n=6)
    p.slip(1240,1360,1900,2600,-1,CREAM,prog,71)
    p.photo(S('crowd'),(.0,.0,1,1),820,461,700,3020,-4,1.0,border=16,tapes=((0,-1,92),))
    p.photo(S('petals'),(.0,.0,1,1),820,461,1780,3060,3,1.0,border=16,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    if not p.low:p.block(24,24,CW-24,F-24,WOOD,16,1.)
    p.box(24,24,CW-24,F-24,p.on((96,64,36),TONER),5,16)
    if not p.low:
        r=np.random.default_rng(k+3)
        for y in r.uniform(40,F-40,9):p.lines([(30,y,CW-30,y+r.uniform(-8,8))],(130,88,50),2)
    if not p.low:p.block(70,70,CW-70,F-70,WAX,8,1.)
    else:p.box(70,70,CW-70,F-70,TONER,3,8)
    p.photo(S(c['st']),c['crop'],250,290,250,F//2,-2.5,c['g'],border=10,credit=False)
    p.lines([(450,120,450,F-120)],p.on((150,110,60),(170,170,170)),3)
    for i,(x,y) in enumerate(((CW//2+60,46),(CW//2+60,F-46))):p.draw(lambda d,x=x,y=y:d.ellipse((x-12,y-12,x+12,y+12),fill=255),p.on((60,60,64),TONER),1.)
    W=(96,62,30)
    T=('GENERAL OF THE ARMIES OF THE NORTH','EMPEROR OF ROME. BELOVED, HE SAYS','SISTER OF THE EMPEROR','HUNTER, FROM NUMIDIA','EMPEROR. PHILOSOPHER. TIRED','FROM THE EAST, ON A CHAIN')[k]
    p.text(500,140,c['n'].upper(),'Cinzel',40,W,'ls',560,wt=700)
    p.text(500,196,T,'Cinzel',28,W,'ls',560,wt=600)
    p.lines([(500,350,CW-110,350)],W,3)
    p.text(500,430,'Seat '+('I','II','III','IV','V','VI')[k]+'. Ave!','Cinzel',38,W,'ls',560,wt=600)
def back(p,k,c):
    p.text(60,128,'Your orders','Cinzel',64,p.on(RED,TONER),'ls',560,wt=700);p.text(CW-60,120,c['n'].upper(),'Cinzel',34,INK,'rs',440,wt=700)
    p.lines([(60,154,CW-60,154)],p.on(GOLD,TONER),4)
    job(p,c,60,234,1060,48,'IMFell');p.text(60,512,'Tell no one. Rome is listening.','Cinzel',32,p.on(RED,TONER),'ls',1060,wt=600)
FOODS=[['Bread and olives','Roast lamb','Honey cakes','Grapes','Figs','Sausage stew','Cheese','Dates'],['Olives','Honey wine','Lentils','Pomegranate','Flatbread','Roast chicken','Walnuts','Apricots']]
def card(p,n):
    c1=(RED,PURPLE)[n]
    if not p.low:p.block(0,0,GW,40,c1,0,1.)
    laurel(p,GW/2,118,54,n=6)
    p.text(GW/2,300,'THE FOOD BRACKET','Cinzel',104,INK,'ms',1300,wt=800)
    p.text(GW/2,370,'EIGHT FOODS ENTER. ONE LEAVES. FOR TWO, AND THE TABLE','Cinzel',38,c1,'ms',1480,wt=600)
    p.para(90,440,'Before dinner, tick the food you think wins each first match, and write your champion in your box. Your partner does the same with crosses. Then the table settles every match with thumbs, up or down, and the winner moves along. One point for each match you called, three for the champion. Most points picks the film.','IMFell',44,1480,INK,1.3)
    F=FOODS[n];X=[90,470,830,1130];bw=330;y0=860;gap=128
    Y1=[y0+i*gap for i in range(8)]
    def slot(x,y,t=None,w=bw):
        p.box(x,y-44,x+w,y+30,INK,3,8)
        if t:p.text(x+18,y+10,t,'IMFell',42,INK,'ls',w-30)
    for i,t in enumerate(F):slot(X[0],Y1[i],t)
    Y2=[(Y1[2*i]+Y1[2*i+1])/2 for i in range(4)];Y3=[(Y2[2*i]+Y2[2*i+1])/2 for i in range(2)];Y4=[(Y3[0]+Y3[1])/2]
    def join(xa,Ya,xb,Yb):
        L=[]
        for i,y in enumerate(Yb):
            a,b=Ya[2*i],Ya[2*i+1];m=(xa+xb)/2
            L+=[(xa,a-7,m,a-7),(xa,b-7,m,b-7),(m,a-7,m,b-7),(m,y-7,xb,y-7)]
        p.lines(L,DSTONE,4)
    join(X[0]+bw,Y1,X[1],Y2);join(X[1]+bw-30,Y2,X[2],Y3);join(X[2]+bw-60,Y3,X[3],Y4)
    for y in Y2:slot(X[1],y,w=bw-30)
    for y in Y3:slot(X[2],y,w=bw-60)
    p.box(X[3],Y4[0]-70,1570,Y4[0]+56,c1,6,10)
    p.text((X[3]+1570)/2,Y4[0]-90,'CHAMPION','Cinzel',38,c1,'ms',400,wt=700)
    for i,t in enumerate(('YOUR PICK','THEIRS')):p.text(X[3]+20+i*230,Y4[0]+170,t,'Cinzel',30,INK,'ls',200,wt=700);p.box(X[3]+20+i*230,Y4[0]+190,X[3]+190+i*230,Y4[0]+270,INK,3,8)
    p.text(X[3]+20,Y4[0]+330,'points','IMFell',38,INK,'ls',400)
    p.text(GW/2,1890,'Ticks are yours. Crosses are your partner\'s. The Emperor\'s thumb is final.','IMFell',42,INK,'ms',1480)
    ys=2060
    if not p.low:p.block(90,ys,1570,2350,STONE,6,1.)
    p.box(90,ys,1570,2350,DSTONE,5,6);p.box(104,ys+14,1556,2336,DSTONE,2,4)
    p.text(130,ys+70,'LAURELS FOR THE FOOD. FIVE IS A TRIUMPH','Cinzel',36,c1,'ls',1380,wt=700)
    for i in(0,1):
        for q in range(5):laurel(p,960+q*120,DISH['y'][i]-12,34,n=4,lw=3)
IST=['crowd','tiger','outside','petals','wheat','bust'];ICR=[(.0,.0,1,1)]*6;IG=[1.0,1.0,1.25,1.0,1.1,1.0]
SEAT=[('XXIV','II','7'),('XIII','V','12'),('XLI','III','4'),('VIII','I','19'),('LII','IV','9'),('II','I','1')]
def invite(k):
    p=Page(IW,IH,DRED,1140+k,tex='Paper001',amt=.35);p.CREDIT=SHORT
    for x in range(-40,IW+80,120):p.draw(lambda d,x=x:d.line((x,0,x,IH),fill=255,width=2),(110,30,28),.6)
    cx,cy,R=540,590,470
    p.draw(lambda d:d.ellipse((cx-R+10,cy-R+14,cx+R+10,cy+R+14),fill=255),(50,12,12),.6)
    p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255),SAND,1.)
    p.draw(lambda d:[d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=8),d.ellipse((cx-R+36,cy-R+36,cx+R-36,cy+R-36),outline=255,width=3)],(120,96,60))
    p.text(cx,cy-290,'TESSERA','Cinzel',70,DRED,'ms',600,wt=800)
    p.cut(S(IST[k]),ICR[k],660,371,cx,cy+10,lambda d,w,h:d.rounded_rectangle((0,0,w,h),24,fill=255),0,IG[k],credit=True,shadow=.25)
    a,b,c=SEAT[k]
    p.text(cx,cy+290,'CUNEUS '+a+'. GRADUS '+b+'. LOCUS '+c,'Cinzel',36,INK,'ms',620,wt=700)
    p.text(cx,cy+350,'wedge, row, seat','IMFell',34,INK,'ms',520)
    p.block(100,1110,980,1840,CREAM,16,1.);p.box(122,1132,958,1818,GOLD,3,12)
    p.text(540,1190,'ADMIT ONE TO THE GAMES, AND DINNER','Cinzel',34,DRED,'ms',800,wt=700)
    p.lines([(220,1324,860,1324)],INK,2)
    p.text(540,1396,'ENTERING AS '+CAST[k]['n'].upper(),'Cinzel',38,RED,'ms',800,wt=700)
    for y,s_ in((1500,'HOST'),(1606,'WHEN')):p.text(180,y,s_,'Cinzel',32,INK,'ls',170,wt=700);p.lines([(370,y+16,890,y+16)],INK,2)
    p.text(540,1750,'Keep this token. Thumbs at the ready.','IMFell',46,INK,'ms',780)
    return p
TABLE=(70,30,26);ORDER='spiced honey wine|colosseum|proximo|bread and olives|honey cakes|figs'
META={'host':'the emperor, for one night','door':('Door sign: entrance fifty-two','A numbered entrance arch of the Colosseum: gladiators by the tunnel, spectators by the stairs, tigers stay on their chains. Gladiator tonight.'),'show':('The programme for the games','The programme for a day of games at the Colosseum: the beasts, bread for the crowd, the fall of Carthage, Tigris of Gaul and the Emperor\'s thumb'),'place':('Wax tablet place cards with a secret job','Six wax tablets in wooden frames with a photo and the name scratched in, and secret orders on the back'),'game':('The food bracket','Eight foods enter, one leaves: pick every winner, the table settles each match with thumbs, then laurels for the food'),'whole':'The Gladiator kit laid out flat: a numbered Colosseum entrance, the programme for the games, wax tablet place cards, a food bracket card and an entry token invite','inside':['A Colosseum entrance sign for the door','The programme for the games','A wax tablet and secret orders for each guest','A food bracket card for every two guests','An entry token invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
