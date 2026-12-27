"""Anchorman: The Legend of Ron Burgundy (2004). In 1970s San Diego, top anchorman Ron Burgundy and his Channel 4 news team meet their match when Veronica Corningstone joins the station.
Showpiece: the evening news running order. Door: the studio's on air light. Place: a teleprompter screen. Game: fill in the blank headlines. Invite: a weather report card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Anchorman: The Legend of Ron Burgundy (2004)";KEY='anchorman-the-legend-of-ron-burgundy-2004';PRE='an'
STILLS={
 'ron':(15,),
 'veronica':(5,),
 'brian':(20,),
 'brick':(24,),
 'champ':(12,),
 'baxter':(10,),
 'heli':(9,),
 'meet':(11,),
 'flute':(3,),
 'bed':(16,),
 'beer':(19,)
}
CREDIT="Anchorman: The Legend of Ron Burgundy (2004), DreamWorks Pictures. Still via TMDB.";SHORT='Anchorman (2004). Still via TMDB.'
INK=(30,24,28);BURG=(128,28,44);DBURG=(84,18,30);SKY=(92,150,206);TEAL=(36,108,126);GOLD=(222,168,58);ORNG=(214,104,40);CREAM=(248,240,224);WOOD=(176,124,74)
S=lambda i:f'an-{i}'
CAST=[dict(n='Ron Burgundy',st='ron',crop=(0.4,0.32,0.62,0.74),g=1.0,job='You are kind of a big deal. Sign off from every story with your best anchor voice. Read anything put in front of you, word for word.'),
 dict(n='Veronica Corningstone',st='veronica',crop=(0.2,0.12,0.42,0.6),g=1.0,job='You are the best journalist at this table and you know it. Ask one hard question during dinner. Do not let anyone talk over you.'),
 dict(n='Brian Fantana',st='brian',crop=(0.52,0.0,0.82,0.62),g=1.0,job='You are the field reporter and a ladies\' man. Talk about your cologne at least once. Check your hair in a spoon before you speak.'),
 dict(n='Brick Tamland',st='brick',crop=(0.5,0.02,0.74,0.52),g=1.0,job='You do the weather. Give a forecast for the table halfway through dinner. Look at a lamp and say how you feel about it.'),
 dict(n='Champ Kind',st='champ',crop=(0.27,0.0,0.43,0.36),g=1.0,job='You cover sports and you are loud about it. Give the meal a score out of ten, out loud, like a play by play. Shout when someone scores.'),
 dict(n='Baxter',st='baxter',crop=(0.38,0.08,0.6,0.56),g=1.0,job='You are a small dog who once ate a whole wheel of cheese. Watch the cheese board closely. Be very proud of yourself.')]
stock=lambda k:(232,226,214)
NAME=dict(x=560,y=300,w=530,s=104)
GSTOCK=[CREAM,(236,242,246)]
DISH=dict(x=380,y=(2150,2250),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1240,w=640,s=104,f='felt',rot=-1,col=[30,24,28],a='m'),host=dict(x=340,y=1450,w=540,s=74),day=dict(x=340,y=1560,w=320,s=74),time=dict(x=780,y=1560,w=180,s=74))
def mic(p,x,y,s,col):
    """a hand held microphone, flat"""
    if not p.low:p.draw(lambda d:d.ellipse((x-s*.32,y-s*.5,x+s*.32,y+s*.14),fill=255),(150,150,156),1.)
    p.draw(lambda d:[d.ellipse((x-s*.32,y-s*.5,x+s*.32,y+s*.14),outline=255,width=4),d.line((x-s*.28,y-s*.18,x+s*.28,y-s*.18),fill=255,width=3),d.polygon([(x-s*.14,y+s*.12),(x+s*.14,y+s*.12),(x+s*.08,y+s*.7),(x-s*.08,y+s*.7)],fill=255)],p.on(col,TONER))
def door(low):
    p=Page(2480,3508,(40,30,36) if not low else (250,250,250),811,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    p.block(330,170,2150,760,(46,40,42),40);p.box(330,170,2150,760,p.on((120,110,110),TONER),10,40)
    p.block(400,240,2080,690,(206,40,40),26)
    p.text(1240,580,'ON AIR','ArchivoBlack',330,p.on(CREAM,TONER),'ms',1580)
    p.text(1240,930,'KVWN CHANNEL 4 NEWS TEAM','ArchivoBlack',110,p.on(GOLD,TONER),'ms',2000)
    p.text(1240,1060,'SAN DIEGO. WE GO LIVE AT SIX, DINNER AT SEVEN','Righteous',72,p.on(CREAM,TONER),'ms',2000)
    p.photo(S('champ'),(.0,.0,1,1),1900,1069,1240,1760,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    for i,t in enumerate(('Quiet in the studio, please.','Mind the camera cables.','No dogs on the news desk. Except Baxter.')):p.text(1240,2560+i*140,t,'Righteous',96,p.on(CREAM,TONER),'ms',2100)
    p.text(1240,3150,'ANCHORMAN TONIGHT, WITH DINNER','ArchivoBlack',104,p.on(GOLD,TONER),'ms',2100)
    p.text(1240,3290,'Stay classy.','Righteous',80,p.on((230,120,120),TONER),'ms',2100)
    return p.out('door-black' if low else 'door')
RUN=[('6:00:00','OPEN. HEADLINES','RON','0:30',''),
 ('6:00:30','PANDA WATCH AT THE ZOO','FANTANA','2:30','every station will be there'),
 ('6:03:00','CAT FASHION SHOW','CORNINGSTONE','1:45','ron\'s idea of a big story'),
 ('6:04:45','LOCAL NEWS ROUNDUP','RON / CORNINGSTONE','3:00','two chairs. one desk. good luck.'),
 ('6:07:45','WEATHER','TAMLAND','2:00','check he is pointing at the map'),
 ('6:09:45','SPORTS','KIND','2:30','turn champ down a bit'),
 ('6:12:15','KICKER. DOG OF THE WEEK','RON','1:15','baxter. obviously'),
 ('6:13:30','SIGN OFF','RON','0:30','')]
def show(low):
    p=Page(2480,3508,(54,80,96) if not low else (250,250,250),813,low,tex='Paper006',amt=.6);p.CREDIT=CREDIT
    def sheet(q):
        q.block(0,0,2060,250,BURG,0)
        q.text(60,140,'KVWN CHANNEL 4','ArchivoBlack',96,q.on(CREAM,TONER),'ls',1200);q.text(60,215,'EVENING NEWS. RUNNING ORDER','Righteous',56,q.on(GOLD,TONER),'ls',1200)
        q.text(2000,140,'ON AIR 6:00','ArchivoBlack',64,q.on(CREAM,TONER),'rs',700);q.text(2000,215,'PRODUCER: COPY 1 OF 6','CourierPrime-Bold',40,q.on(GOLD,TONER),'rs',700)
        X=[60,320,1150,1620,1840];H=['TIME','STORY','TALENT','RUNS','']
        for i,h in enumerate(H):q.text(X[i],350,h,'ArchivoBlack',40,BURG,'ls')
        q.lines([(60,375,2000,375)],INK,5)
        for r,(t,s,a,l,n) in enumerate(RUN):
            y=470+r*215
            q.text(X[0],y,t,'CourierPrime-Bold',50,INK,'ls');q.text(X[1],y,s,'CourierPrime-Bold',50,INK,'ls',800);q.text(X[2],y,a,'CourierPrime-Regular',46,INK,'ls',460);q.text(X[3],y,l,'CourierPrime-Bold',50,INK,'ls')
            if n:q.hand(X[1],y+95,n,'ReenieBeanie',78,BIRO if r!=4 else RED,(-1,.5,-.5,1,-1,.5,-1,1)[r],r,1000)
            q.lines([(60,y+140,2000,y+140)],(180,170,160),2)
        y=470+8*215
        q.text(X[0],y,'6:14:00','CourierPrime-Bold',50,INK,'ls');q.text(X[1],y,'ROLL CREDITS. RON SIGNS OFF WITH:','CourierPrime-Bold',50,INK,'ls',1500)
        q.text(X[1],y+90,'"You stay classy, San Diego."','CourierPrime-Bold',58,BURG,'ls',1500)
        q.text(60,y+250,'TELEPROMPTER NOTE','ArchivoBlack',44,BURG,'ls')
        q.hand(60,y+350,'ron will read ANYTHING you put on the prompter.','ReenieBeanie',84,RED,-1,40,1900)
        q.hand(60,y+450,'check it. then check it again.','ReenieBeanie',84,RED,-1,41,1900)
        q.stamp('APPROVED. ED HARKEN',1580,y+250,-6,64,TEAL)
    p.slip(1210,1560,2060,2900,-1,(250,248,240),sheet,37)
    p.photo(S('flute'),(.0,.0,1,1),760,428,520,3230,-4,1.0,border=14,tapes=((0,-1,90),))
    p.photo(S('meet'),(.0,.0,1,1),760,428,1960,3230,3.5,1.0,border=14,tapes=((0,-1,80),))
    def lamp(q):
        q.hand(40,100,'I love lamp.','ReenieBeanie',110,INK,-2,50,560);q.text(40,180,'BRICK. WEATHER','CourierPrime-Bold',34,INK,'ls')
    p.slip(1240,3300,640,230,-2,(250,226,120) if not low else (250,250,250),lamp,39)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.block(30,30,CW-30,F-30,(50,46,50),18);p.box(30,30,CW-30,F-30,p.on((120,116,120),TONER),6,18)
    p.block(70,70,470,430,(20,20,22),10)
    p.cut(S(c['st']),c['crop'],372,332,270,250,lambda d,w,h:d.rounded_rectangle((0,0,w,h),40,fill=255))
    if not p.low:p.draw(lambda d:d.ellipse((90,440,130,480),fill=255),(220,40,40),1.)
    p.text(150,474,'CAM '+str(k+1),'ArchivoBlack',34,p.on(CREAM,TONER),'ls')
    p.block(510,70,CW-70,F-70,(238,236,226),8)
    p.text(540,140,'GOOD EVENING. I\'M','CourierPrime-Bold',38,(90,90,96),'ls',560)
    p.draw(lambda d:d.polygon([(512,255),(512,305),(536,280)],fill=255),p.on(BURG,TONER))
    p.lines([(540,345,CW-100,345)],INK,3)
    p.text(540,400,'AS '+c['n'].upper()+'.','CourierPrime-Bold',34,BURG,'ls',560)
    p.text(540,448,'AND THIS IS DINNER.','CourierPrime-Bold',34,(90,90,96),'ls',560)
def back(p,k,c):
    p.text(60,118,'Your news brief','Righteous',62,BURG,'ls',620);p.text(CW-60,114,c['n'],'ArchivoBlack',34,TEAL,'rs',440)
    p.lines([(60,148,CW-60,148)],INK,4)
    job(p,c,60,222,1060,46,'CourierPrime-Regular');p.text(60,505,'Off the record. Keep it that way.','CourierPrime-Bold',34,TEAL,'ls',1060)
HL=[[['Panda at the zoo gives birth to ',('a number',),' baby ',('an animal',),'.'],
     ['Weatherman predicts ',('a kind of weather',),' with a chance of ',('a household object',),'.'],
     ['Sports desk calls the big game ',('a describing word',),' and ',('a noise',),'.'],
     ['Small dog eats an entire wheel of ',('a food',),'. Owner not even mad.'],
     ['Cologne made with bits of real ',('an animal',),' sells out in ',('a number',),' seconds.'],
     ['Jazz flute solo goes on for ',('a length of time',),'. Crowd ',('a doing word, past',),'.'],
     ['Cat fashion show won by a cat in a tiny ',('a piece of clothing',),'.'],
     ['Anchorman reads ',('a rude-ish word',),' off the teleprompter. Viewers stay ',('a describing word',),'.']],
    [['News van crashes into a ',('a place',),'. Only the ',('a thing',),' is hurt.'],
     ['Bear at the zoo refuses to eat ',('a plural thing',),'.'],
     ['Local man says he loves ',('a household object',),' ',('a number',),' times on air.'],
     ['Anchorman\'s moustache insured for ',('an amount of money',),'.'],
     ['Station hires its first ',('a job',),' and the whole newsroom ',('a doing word, past',),'.'],
     ['Missing dog found alive, holding a ',('a food',),'.'],
     ['Fight breaks out between ',('a number',),' news teams over a ',('a thing',),'.'],
     ['San Diego named the world\'s most ',('a describing word',),' city.']]]
def headline(p,x,y,w,parts,size=40,font='DMSerifDisplay',bw=250):
    """text with blanks. a blank is a line with what to ask for under it"""
    cx,cy=x,y
    for s in parts:
        if isinstance(s,tuple):
            if cx+bw>x+w:cx,cy=x+40,cy+92
            p.lines([(cx+4,cy+8,cx+bw-8,cy+8)],INK,3);p.text(cx+bw/2,cy+42,s[0],'CourierPrime-Regular',28,(110,100,100),'ms',bw-10);cx+=bw
        else:
            for wd in s.split(' '):
                if not wd:cx+=width(' ',font,size);continue
                ww=width(wd,font,size)
                if cx+ww>x+w:cx,cy=x+40,cy+92
                p.text(cx,cy,wd,font,size,INK,'ls');cx+=ww+width(' ',font,size)
    return cy
def card(p,n):
    c1=(BURG,TEAL)[n]
    p.block(70,90,GW-70,330,c1,0);p.block(70,330,GW-70,410,GOLD,0)
    p.block(1330,120,1560,200,(206,40,40),6);p.text(1445,182,'LIVE','ArchivoBlack',54,p.on(CREAM,TONER),'ms')
    p.text(110,260,'Breaking news','Righteous',130,p.on(CREAM,TONER),'ls',1200)
    p.text(110,385,'FILL IN THE BLANK HEADLINES. FOR TWO','ArchivoBlack',40,p.on(INK,TONER),'ls',1440)
    p.para(90,490,'Hold the card so your partner cannot see it. Ask them for each word in grey, in order, and write it on the line. Then read the whole bulletin to the table in your best anchor voice. The table votes on whose bulletin wins.','DMSerifDisplay',42,1480,INK,1.28)
    y=820
    for i,h in enumerate(HL[n]):
        p.text(90,y,str(i+1)+'.','ArchivoBlack',40,c1,'ls');yy=headline(p,150,y,1420,h);y=yy+(138,158)[n]
    p.box(90,2060,1570,2320,INK,4,6);p.block(90,2060,330,2320,c1,6)
    for j,t in enumerate(('THE','SCORES','ON YOUR','FOOD')):p.text(210,2120+j*58,t,'ArchivoBlack',36,p.on(CREAM,TONER),'ms',220)
    for i in(0,1):
        for q in range(5):mic(p,1050+q*104,DISH['y'][i]-28,62,(c1,INK,c1,INK,c1)[q])
IST=['ron','heli','flute','bed','beer','champ'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
FC=[('SUNNY','72'),('PARTLY CLASSY','70'),('HOT JAZZ','78'),('CLEAR, COSY','65'),('SCOTCH AND MILD','68'),('NEWS TEAM SQUALLS','74')]
def sun(p,x,y,r,col):
    p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),fill=255)]+[d.line((x+np.cos(a)*r*1.3,y+np.sin(a)*r*1.3,x+np.cos(a)*r*1.75,y+np.sin(a)*r*1.75),fill=255,width=10) for a in np.linspace(0,2*np.pi,13)[:-1]],p.on(col,TONER))
def invite(k):
    p=Page(IW,IH,SKY,880+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    p.block(70,70,1010,1850,CREAM,20);p.box(100,100,980,1820,TEAL,5,14)
    p.block(100,100,980,330,TEAL,14)
    p.text(540,230,'WEATHER','ArchivoBlack',110,CREAM,'ms',800);p.text(540,300,'TONIGHT IN SAN DIEGO. BY BRICK','Righteous',40,GOLD,'ms',800)
    p.photo(S(IST[k]),ICR[k],680,383,540,590,(1.2,-1,1,-1.2,1.1,-1)[k],IG[k],border=12)
    sun(p,250,920,60,ORNG)
    p.text(380,900,FC[k][0],'ArchivoBlack',52,INK,'ls',580);p.text(380,965,'HIGH OF '+FC[k][1]+'. 100% CHANCE OF DINNER','Righteous',36,TEAL,'ls',580)
    p.text(540,1090,'You are invited to dinner and a film','DMSerifDisplay',44,INK,'ms',800)
    p.lines([(220,1260,860,1260)],INK,3)
    p.text(540,1330,'REPORTING AS '+CAST[k]['n'].upper(),'ArchivoBlack',36,BURG,'ms',780)
    for y,s in((1450,'HOST'),(1560,'ON AIR')):p.text(180,y,s,'ArchivoBlack',30,INK,'ls',150);p.lines([(330,y+16,880,y+16)],INK,3)
    p.text(540,1720,'Wear something burgundy.','Righteous',48,BURG,'ms',780)
    return p
TABLE=(40,32,40);ORDER='wheel of cheese|butterscotch|lemonade|taco|sirloin|carne|onion'
META={'host':'the one who is kind of a big deal','door':('Door sign: on air','A studio on air light for the door: KVWN Channel 4 News Team, live at six, dinner at seven, no dogs on the news desk except Baxter'),'show':('The evening news running order','The Channel 4 running order for six o\'clock: panda watch, the cat fashion show, weather, sports, dog of the week and the sign off, with a warning about the teleprompter'),'place':('Teleprompter place cards with a secret job','Six teleprompter screens with a camera monitor photo, the guest\'s name on the prompter and a secret job on the back'),'game':('Fill in the blank headlines','Eight news headlines with words missing: ask your partner for the words, read the bulletin out, then microphones for the food'),'whole':'The Anchorman kit laid out flat: the on air door sign, the evening news running order, teleprompter place cards, a breaking news card and a weather report invite','inside':['An on air sign for the door','The evening news running order','A teleprompter screen and a secret job for each guest','A fill in the blank headlines card for every two guests','A weather report card for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
