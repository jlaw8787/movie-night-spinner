"""Mrs. Doubtfire (1993). After a divorce, an out of work voice actor dresses up as an elderly Scottish nanny so he can see his three children every day.
Showpiece: the housekeeper ad and her application. Door: the nanny's house rules, cross-stitched. Place: an apron. Game: describe it without saying it. Invite: a tea party card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Mrs. Doubtfire (1993)";KEY='mrs-doubtfire-1993';PRE='df'
STILLS={
 'nanny':(14,),
 'daniel':(21,),
 'miranda':(20,),
 'stu':(19,),
 'frank':(22,),
 'natalie':(20,),
 'vacuum':(13,),
 'cake':(25,),
 'fridge':(24,),
 'bike':(10,),
 'hug':(29,),
 'kids':(34,),
 'sofa':(26,),
 'bridges':(32,)
}
CREDIT="Mrs. Doubtfire (1993), 20th Century Fox. Still via TMDB.";SHORT='Mrs. Doubtfire (1993). Still via TMDB.'
INK=(40,32,36);ROSE=(186,84,104);SAGE=(108,140,112);NAVY=(36,48,82);CREAM=(250,244,234);TART=(150,38,46);GOLD=(196,156,70);PINK=(246,224,226);NEWS=(236,232,220)
S=lambda i:f'df-{i}'
CAST=[dict(n='Mrs. Doubtfire',st='nanny',crop=(0.38,0.0,0.74,0.48),g=1.0,job='You are the nanny and you run a tight ship, dear. Tell the table to finish their greens. Say something lovely about everyone\'s mother.'),
 dict(n='Daniel Hillard',st='daniel',crop=(0.26,0.0,0.62,0.5),g=1.0,job='You do voices. Do at least three of them during dinner. Pretend not to know who the nanny is, and change the subject fast if anyone asks.'),
 dict(n='Miranda Hillard',st='miranda',crop=(0.5,0.0,0.92,0.62),g=1.0,job='You work very hard and you want a quiet night. Ask the table who made the food. Look a little suspicious of whoever answers.'),
 dict(n='Stu Dunmeyer',st='stu',crop=(0.3,0.0,0.82,0.7),g=1.0,job='You are very handsome and very polite. Compliment the host twice. Check every dish for pepper before you eat it.'),
 dict(n='Uncle Frank',st='frank',crop=(0.58,0.06,0.96,0.66),g=1.0,job='You do makeup and you can make anyone into anyone. Tell one guest what you would change about their look. Be kind about it, mostly.'),
 dict(n='Natalie Hillard',st='natalie',crop=(0.1,0.0,0.52,0.66),g=1.0,job='You are the youngest and you notice everything. Ask the nanny one very direct question. Do not let go until they answer it.')]
stock=lambda k:CREAM
NAME=dict(x=590,y=430,w=470,s=96,a='m',rot=-1.5)
GSTOCK=[CREAM,(244,240,246)]
DISH=dict(x=330,y=(2125,2215),w=560,s=40)
FIELDS=dict(guest=dict(x=540,y=1210,w=640,s=104,f='felt',rot=-1,col=[40,32,36],a='m'),host=dict(x=330,y=1430,w=560,s=76),day=dict(x=330,y=1540,w=330,s=76),time=dict(x=780,y=1540,w=200,s=76))
def cup(p,x,y,s=1.,col=ROSE,fill=True):
    """a teacup on a saucer, flat"""
    if fill and not p.low:p.draw(lambda d:d.chord((x-30*s,y-34*s,x+30*s,y+20*s),0,180,fill=255),col,1.)
    p.draw(lambda d:[d.chord((x-30*s,y-34*s,x+30*s,y+20*s),0,180,outline=255,width=max(3,int(4*s))),d.line((x-30*s,y-7*s,x+30*s,y-7*s),fill=255,width=max(3,int(4*s))),d.arc((x+20*s,y-6*s,x+44*s,y+12*s),270,90,fill=255,width=max(3,int(4*s))),d.ellipse((x-42*s,y+16*s,x+42*s,y+28*s),outline=255,width=max(3,int(3*s)))],p.on(INK,TONER))
def tartan(p,x0,y0,x1,y1,base,lines):
    if p.low:return
    p.block(x0,y0,x1,y1,base,0)
    for k,(c,w,step,off) in enumerate(lines):
        L=[(x,y0,x,y1) for x in range(x0+off,x1,step)]+[(x0,y,x1,y) for y in range(y0+off,y1,step)]
        p.draw(lambda d,L=L,w=w:[d.line(l,fill=255,width=w) for l in L],c,.6)
def stitches(p,x0,y0,x1,y1,col,step=34):
    """a cross-stitch border"""
    P=[(x,y0) for x in range(x0,x1+1,step)]+[(x,y1) for x in range(x0,x1+1,step)]+[(x0,y) for y in range(y0,y1+1,step)]+[(x1,y) for y in range(y0,y1+1,step)]
    p.draw(lambda d:[d.line((x-9,y-9,x+9,y+9),fill=255,width=5) for x,y in P]+[d.line((x-9,y+9,x+9,y-9),fill=255,width=5) for x,y in P],p.on(col,TONER))
def door(low):
    p=Page(2480,3508,(244,236,222),1101,low,tex='Paper001',amt=.45);p.CREDIT=CREDIT
    stitches(p,120,120,2360,3388,TART);stitches(p,170,170,2310,3338,SAGE,46)
    p.text(1240,560,'House Rules','PinyonScript',300,TART,'ms',1900)
    p.text(1240,720,'BY ORDER OF THE NANNY. NO EXCEPTIONS, DEAR','PlayfairSC-Black',62,NAVY,'ms',1900)
    p.photo(S('vacuum'),(.0,.0,1,1),1700,956,1240,1420,-1.2,1.0,border=26,tapes=((-.9,-1,-28),(.9,-1,28)))
    R=['Homework before dinner. Then dinner.','Wash your hands, dear.','No telly until the plates are clear.','Mind the cayenne. Somebody is allergic.','The nanny is in charge. Do not ask why.']
    for i,t in enumerate(R):
        y=2190+i*165;p.draw(lambda d,y=y:d.ellipse((330,y-50,370,y-10),fill=255),p.on(ROSE,TONER));p.text(420,y,t,'DMSerifDisplay',92,INK,'ls',1720)
    p.text(1240,3110,'MRS. DOUBTFIRE TONIGHT, WITH DINNER','PlayfairSC-Black',96,TART,'ms',2000)
    return p.out('door-black' if low else 'door')
ADS=[('PIANO','Upright, needs tuning, free to a good home. Bring friends to carry.'),('LOST','Grey cat, answers to nothing. Last seen near the Marina.'),('HOUSEKEEPER WANTED','Busy working mother seeks a housekeeper for three children. Light cooking, cleaning, homework help. Afternoons. Must love kids. Apply in person or by phone, evenings.'),('FOR SALE','Two bikes, one tandem. Rarely used together.'),('LESSONS','Voice lessons. Any accent you like. Call Daniel.')]
def show(low):
    p=Page(2480,3508,(230,214,196) if not low else (250,250,250),1103,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    tartan(p,0,0,2480,3508,(150,44,50),[((40,60,40),60,240,30),((30,40,70),24,240,110),((230,200,90),6,120,80)])
    def paper(q):
        q.text(40,80,'THE CHRONICLE. CLASSIFIEDS','IMFell',52,INK,'ls',900);q.lines([(40,100,960,100),(40,108,960,108)],INK,3)
        y=130
        for i,(h,t) in enumerate(ADS):
            big=i==2;hs=56 if big else 40;y+=hs+20;ya=y-hs-20
            q.text(40,y,h,'PlayfairSC-Black',hs,INK,'ls',820);y=q.para(40,y+22,t,'IMFell',42 if big else 36,820,INK,1.25)+14
            if big:yt,yb=ya,y
            q.lines([(40,y,840,y)],(150,150,150),2);y+=8
        q.strike([(30,yt+40),(60,yt),(450,yt-10),(850,yt+10),(870,(yt+yb)/2),(840,yb+10),(420,yb+20),(30,yb),(16,(yt+yb)/2),(40,yt+30)],RED,8)
        q.hand(500,y+110,'this one.',size=90,col=RED,seed=5,w=340,rot=-4)
    p.slip(560,980,900,1480,-3,NEWS,paper,51)
    def head(q):
        q.text(30,90,'POLICE DOUBT','PlayfairSC-Black',92,INK,'ls',820);q.text(30,190,'FIRE WAS ACCIDENTAL','PlayfairSC-Black',70,INK,'ls',820)
        q.strike([(360,30),(740,24),(780,80),(740,118),(350,122),(320,70),(370,28)],BIRO,6)
    p.slip(560,1980,880,240,2,NEWS,head,53)
    def form(q):
        q.text(700,110,'Application','PinyonScript',140,TART,'ms',1300)
        q.text(700,200,'FOR THE POSITION OF HOUSEKEEPER AND NANNY','PlayfairSC-Black',44,NAVY,'ms',1260)
        q.lines([(60,240,1340,240)],INK,3)
        F=[('Name','Mrs. Euphegenia Doubtfire'),('Experience','years and years. little ones are my life'),('Cooking','everything. all homemade, of course'),('Cleaning','spotless. i dance with the hoover'),('Homework','checked before any telly'),('Husband','passed on. very fond of the drink'),('References','excellent. on request, dear'),('Hours','whenever the children need me')]
        for i,(a,b) in enumerate(F):
            y=380+i*150;q.text(60,y,a.upper(),'CourierPrime-Bold',40,INK,'ls',330);q.lines([(400,y+14,1340,y+14)],(150,140,140),2)
            q.hand(420,y,b,size=78,col=BIRO,seed=20+i,w=900,rot=(-1,.5,-.5,1)[i%4])
        q.text(60,1640,'SIGNED','CourierPrime-Bold',40,INK,'ls');q.hand(330,1650,'E. Doubtfire',font='PinyonScript',size=110,col=BIRO,seed=40,w=700,bold=0)
        q.stamp('HIRED',1080,1590,-8,110,SAGE)
    p.slip(1720,1500,1400,1760,2,(250,248,242),form,55)
    p.photo(S('cake'),(.0,.0,1,1),860,483,1700,2810,-3,1.0,border=18,tapes=((0,-1,90),))
    p.photo(S('kids'),(.0,.0,1,1),760,428,700,2780,4,1.0,border=18,tapes=((-.9,-1,-30),))
    def note(q):q.hand(40,100,'face cream. do NOT answer the door.',size=70,col=INK,seed=9,w=900);q.text(40,170,'NOTE TO SELF','CourierPrime-Bold',36,INK,'ls')
    p.slip(1560,3260,980,230,-2,(250,226,120) if not low else (250,250,250),note,57)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.box(30,30,CW-30,F-30,SAGE,4,10)
    p.lines([(150,90,440,90),(1030,90,740,90)],p.on(ROSE,TONER),6)
    p.text(150,70,'NANNY\'S','PlayfairSC-Black',40,NAVY,'ls',300);p.text(CW-150,70,'KITCHEN','PlayfairSC-Black',40,NAVY,'rs',300)
    sk=[(330,250),(850,250),(930,F-45),(250,F-45)];bb=[(450,60),(730,60),(740,250),(440,250)]
    if not p.low:
        p.draw(lambda d:[d.polygon(sk,fill=255),d.polygon(bb,fill=255)],PINK,1.)
        p.draw(lambda d:[d.ellipse((x-7,y-7,x+7,y+7),fill=255) for x in range(270,930,44) for y in range(272,F-50,44) if (x//44+y//44)%2],(230,180,190),1.)
    p.draw(lambda d:[d.line(sk+sk[:1],fill=255,width=5),d.line(bb+bb[:1],fill=255,width=5)],p.on(ROSE,TONER))
    p.lines([(470,60,420,0),(710,60,760,0)],p.on(ROSE,TONER),6)
    p.block(110,232,1070,268,ROSE,6)
    for x,s in((110,-1),(1070,1)):p.lines([(x,250,x+s*50,290),(x,250,x+s*60,215),(x+s*50,290,x+s*40,340)],p.on(ROSE,TONER),8)
    p.photo(S(c['st']),c['crop'],220,160,590,150,0,c['g'],border=7,credit=False,seed=70+k)
    p.text(590,F-60,'AS '+c['n'].upper(),'PlayfairSC-Black',34,TART,'ms',560)
def back(p,k,c):
    p.text(60,135,'Your duties, dear','PinyonScript',76,TART,'ls',700);p.text(CW-60,120,c['n'],'PlayfairSC-Black',36,NAVY,'rs',400)
    p.lines([(60,155,CW-60,155)],INK,4)
    job(p,c,60,235,1060,48,'DMSerifDisplay');p.text(60,508,'A secret between us. Not a word to Mum.','PlayfairSC-Black',30,SAGE,'ls',1060)
WORDS=[[['vacuum cleaner','birthday cake','false teeth','lobster','swimming pool','apron','Golden Gate Bridge','wig'],['teapot','cayenne pepper','dinosaur','bus','salad','shower cap','dance','judge']],
       [['tartan','makeup','sandwich','fire alarm','nanny','dentures','puppet','tea towel'],['face mask','bicycle','restaurant','high heels','pearls','homework','grandmother','jambalaya']]]
def card(p,n):
    c1=(TART,NAVY)[n]
    cup(p,180,250,2.6,ROSE)
    p.text(330,230,'Say it without','PinyonScript',140,c1,'ls',1240);p.text(440,370,'saying it','PinyonScript',140,c1,'ls',1140)
    p.lines([(90,430,1570,430)],p.on(GOLD,TONER),4);p.text(830,490,'A DESCRIBING GAME FOR TWO. ANY ACCENT YOU LIKE, DEAR','PlayfairSC-Black',36,INK,'ms',1480)
    p.para(90,590,'One of you describes, the other guesses. You cannot say the word, any part of it, or what it rhymes with. Sixty seconds for each list. Tick every one they get. Swap and use your partner\'s card. Most ticks after two rounds wins.','DMSerifDisplay',46,1480,INK,1.3)
    for j,(t,L) in enumerate((('ROUND ONE',WORDS[n][0]),('ROUND TWO',WORDS[n][1]))):
        x=90+j*760;p.block(x,900,x+720,980,c1,8);p.text(x+360,958,t,'PlayfairSC-Black',44,p.on(CREAM,TONER),'ms')
        for i,w in enumerate(L):
            y=1080+i*105;p.box(x+10,y-52,x+66,y+4,INK,4,6);p.text(x+100,y,w[0].upper()+w[1:],'DMSerifDisplay',54,INK,'ls',600);p.lines([(x,y+30,x+720,y+30)],(200,190,190),2)
        p.text(x+380,1960,'TICKS','PlayfairSC-Black',36,c1,'ls');p.lines([(x+520,1966,x+720,1966)],INK,3)
    if not p.low:p.draw(lambda d:d.rounded_rectangle((90,2030,1570,2310),140,fill=255),(236,226,214),1.)
    p.draw(lambda d:d.rounded_rectangle((90,2030,1570,2310),140,outline=255,width=5),p.on(GOLD,TONER))
    p.draw(lambda d:d.rounded_rectangle((110,2050,1550,2290),120,outline=255,width=2),p.on(GOLD,TONER))
    p.text(220,2140,'TEA','PlayfairSC-Black',38,c1,'ms');p.text(220,2190,'FOR THE','PlayfairSC-Black',28,INK,'ms');p.text(220,2232,'FOOD','PlayfairSC-Black',28,INK,'ms')
    for i in(0,1):
        for q in range(5):cup(p,1000+q*110,DISH['y'][i]-20,.82,(ROSE,SAGE)[n])
IST=['hug','bike','vacuum','sofa','fridge','bridges'];ICR=[(.0,.0,1,1)]*6;IG=[1.0]*6
INT=['milk in first, or after','pinky out, dear','wipe your feet','cake for afters','no cayenne, promise','best behaviour']
def invite(k):
    p=Page(IW,IH,SAGE,1120+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:p.draw(lambda d:[d.ellipse((x-34,y-34,x+34,y+34),fill=255) for x in range(100,990,56) for y in(100,1820)]+[d.ellipse((x-34,y-34,x+34,y+34),fill=255) for y in range(100,1830,56) for x in(100,980)],CREAM,1.)
    p.block(100,100,980,1820,CREAM,0);p.box(140,140,940,1780,ROSE,3,30)
    p.text(540,290,'You\'re invited to tea','PinyonScript',100,TART,'ms',760)
    p.text(540,360,'WITH MRS. DOUBTFIRE, NANNY','PlayfairSC-Black',36,NAVY,'ms',760)
    p.photo(S(IST[k]),ICR[k],680,382,540,640,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,930,'Dinner, a film, and a proper cuppa after.','DMSerifDisplay',44,INK,'ms',760)
    cup(p,540,1040,1.4,ROSE)
    p.lines([(200,1240,880,1240)],INK,3)
    p.text(540,1310,'COMING AS '+CAST[k]['n'].upper(),'PlayfairSC-Black',36,TART,'ms',760)
    for y,s in((1430,'HOST'),(1540,'WHEN')):p.text(190,y,s,'PlayfairSC-Black',30,INK,'ls',150);p.lines([(330,y+16,880,y+16)],INK,3)
    p.hand(540,1680,INT[k],'WaitingfortheSunrise',54,PENCIL,.5,k,720,'m')
    return p
TABLE=(108,140,112);ORDER='shrimp|cuppa|shepherd|sandwich|steak|cake|sourdough'
META={'host':'the nanny who runs a tight ship','door':('Door sign: the nanny\'s house rules','A cross-stitched sampler of the nanny\'s house rules: homework before dinner, wash your hands, mind the cayenne. Mrs. Doubtfire tonight.'),'show':('The housekeeper ad and her application','The classified ad for a housekeeper, circled in red, the Police Doubt Fire headline, and Euphegenia Doubtfire\'s application, stamped hired'),'place':('Apron place cards with a secret job','Six aprons with a photo on the bib, the guest\'s name on the skirt and their duties on the back'),'game':('Say it without saying it','A describing game for two: two rounds of sixty seconds, no saying the word, any accent you like. Teacups for the food'),'whole':'The Mrs. Doubtfire kit laid out flat: the house rules sampler, the housekeeper ad and application, apron place cards, a say it without saying it card and a tea party invite','inside':['A house rules sampler for the door','The housekeeper ad and her application','An apron and a secret job for each guest','A say it without saying it card for every two guests','A tea party invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
