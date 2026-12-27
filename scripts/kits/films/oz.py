"""The Wizard of Oz (1939). A long walk on a yellow road to see a man who is not taking visitors. Then home for dinner.
Showpiece: a travel brochure for the yellow brick road. Door: bell out of order. Place: signposts at the crossroads. Game: Kansas or Oz. Invite: Professor Marvel's fortune card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC='The Wizard of Oz (1939)';KEY='the-wizard-of-oz-1939';PRE='oz'
STILLS={
 'dorothy':(44,),
 'scare':(40,),
 'four':(49,),
 'witch':(45,),
 'gate':(50,),
 'munchkin':(25,),
 'poppy':(32,),
 'slippers':(43,),
 'kansas':(13,),
 'toto':(31,),
 'cert':(23,)
}
CREDIT='The Wizard of Oz (1939), Metro-Goldwyn-Mayer. Still via TMDB.';SHORT='The Wizard of Oz (1939). Still via TMDB.'
INK=(30,30,28);EM=(30,128,74);YB=(236,194,58);RUBY=(176,24,36);SEP=(150,112,70);SKY=(96,150,206);CREAM=(250,246,232);WOOD=(196,150,96)
S=lambda i:f'oz-{i}'
CAST=[dict(n='Dorothy',st='dorothy',crop=(0.25,0.0,0.75,1),g=1.05,job='You want to go home, but not before pudding. Make friends with the three oddest people at the table.'),
 dict(n='The Scarecrow',st='gate',crop=(0.1,0.0,0.32,0.4),g=1.1,job='You are sure you have no brain. Then solve every problem at the table. Point two ways when asked for directions.'),
 dict(n='The Tin Man',st='gate',crop=(0.32,0.05,0.52,0.45),g=1.1,job='You creak. Ask for oil, or the gravy, whenever you get stuck. Be the most moved by anything sad.'),
 dict(n='The Cowardly Lion',st='gate',crop=(0.58,0.22,0.8,0.6),g=1.1,job='Act very brave about everything, then hide behind somebody when the door goes. Ask for a medal.'),
 dict(n='The Wicked Witch',st='witch',crop=(0.15,0.1,0.5,0.85),g=1.1,job='You want somebody\'s shoes. Compliment them all night. Stay well away from the water jug.'),
 dict(n='Glinda',st='witch',crop=(0.66,0.0,1.0,0.8),g=1.05,job='Arrive in a lovely mood. Answer one question with a much easier answer that was there all along.')]
stock=lambda k:CREAM
NAME=dict(x=440,y=372,w=600,s=118)
GSTOCK=[CREAM,(244,236,214)]
DISH=dict(x=90,y=(2150,2252),w=600,s=44)
FIELDS=dict(guest=dict(x=540,y=1100,w=820,s=118,f='felt',rot=.3,col=[30,30,28],a='m'),host=dict(x=330,y=1560,w=670,s=96),day=dict(x=330,y=1680,w=400,s=96),time=dict(x=790,y=1680,w=220,s=96))
def door(low):
    p=Page(2480,3508,(232,240,226),171,low);p.CREDIT=CREDIT
    p.bleed(S('gate'),(.0,.0,1,1),0,0,2480,1650,1.0)
    p.slip(1240,2030,1900,640,-2.5,(252,248,236),lambda q:[q.box(18,18,q.W-18,q.H-18,INK,8),q.hand(q.W/2,270,'BELL OUT OF ORDER',font='AlfaSlabOne',size=170,col=INK,rot=0,seed=3,a='m',w=1700),q.hand(q.W/2,500,'PLEASE KNOCK',font='AlfaSlabOne',size=190,col=RUBY,rot=0,seed=4,a='m',w=1700)],seed=6)
    p.text(1240,2620,'THE EMERALD CITY','Limelight',180,EM,'ms',2260)
    for i,t in enumerate(('Nobody gets in to see the Wizard. Not nobody, not nohow.','Except for dinner. Wipe your feet, especially if they are ruby.')):p.text(1240,2800+i*120,t,'IMFell',80,INK,'ms',2240)
    p.text(1240,3120,'THE WIZARD OF OZ TONIGHT, WITH DINNER','Limelight',104,p.on(RUBY),'ms',2260)
    p.hand(1240,3350,'pay no attention to the mess in the kitchen',size=130,col=BIRO,rot=-1.5,seed=8,a='m',w=2100);return p.out('door-black' if low else 'door')
def brick_road(p,y0,y1):
    if p.low:return
    for r,y in enumerate(range(int(y0),int(y1),60)):
        o=(r%2)*60
        p.draw(lambda d:[d.rectangle((x+o,y,x+o+112,y+52),fill=255) for x in range(-120,2600,120)],YB,.9,.8)
def show(low):
    p=Page(2480,3508,CREAM,173,low);p.CREDIT=CREDIT
    p.block(0,0,2480,700,EM,low=6);p.text(1240,300,'See Oz!','Limelight',300,p.on((250,240,200)),'ms',2200);p.text(1240,470,'FOLLOW THE YELLOW BRICK ROAD','Limelight',110,p.on(YB),'ms',2200)
    p.text(1240,600,'Four great stops. One wizard. No refunds.','IMFell',70,p.on(WHITE),'ms',2200)
    brick_road(p,700,780)
    stops=[('munchkin','MUNCHKINLAND','A warm welcome from the whole town, with lollipops. Ignore the feet under the house.'),('poppy','THE POPPY FIELD','Lovely views. May cause drowsiness. Snow arrives to help.'),
           ('four','THE FOREST','Lions and tigers and bears, oh my. Mostly one lion, and he is nice.'),('gate','THE EMERALD CITY','Wash and brush up on arrival. Mind the horse, it changes colour.')]
    for i,(st,h,b) in enumerate(stops):
        x=150+i%2*1120;y=900+i//2*1080
        p.photo(S(st),(.0,.0,1,1),920,520,x+460,y+300,(-2,1.8,1.5,-2)[i],1.08,border=26)
        p.text(x,y+680,h,'Limelight',76,EM,'ls',960);p.para(x,y+730,b,'IMFell',54,940)
    p.block(150,3000,2330,3380,(246,236,200),12,low=5)
    p.text(200,3090,'TRAVEL TIPS','Limelight',70,RUBY,'ls')
    for i,t in enumerate(('Bring an oil can. Do not pick the apples. Keep your shoes on at all times.','Getting home: click your heels together three times. You had it all along.')):p.text(200,3190+i*90,t,'IMFell',56,INK,'ls',2080)
    p.text(2320,3460,'Not recommended: the castle. Avoid water if green.','IMFell',38,INK,'rs');return p.out('show-black' if low else 'show')
def front(p,k,c):
    col=WOOD if not p.low else None
    def arrow(d):d.polygon([(30,90),(CW-180,90),(CW-30,F//2),(CW-180,F-90),(30,F-90)],fill=255)
    if col:p.draw(arrow,col,1.,1.2)
    p.draw(lambda d:d.polygon([(30,90),(CW-180,90),(CW-30,F//2),(CW-180,F-90),(30,F-90)],outline=255,width=7),(110,74,40) if not p.low else TONER)
    if not p.low:p.draw(lambda d:[d.line((40,y,CW-200,y+((y*7)%11)-5),fill=255,width=2) for y in range(110,F-90,26)],(160,116,70),.5,1.5)
    p.cut(S(c['st']),c['crop'],290,300,230,F//2,lambda d,w,h:d.ellipse((0,0,w-1,h-1),fill=255),0,c['g']);p.draw(lambda d:d.ellipse((85,F//2-150,375,F//2+150),outline=255,width=6),INK)
    p.text(440,170,'THIS WAY TO','Limelight',50,INK,'ls',560);p.text(440,232,c['n'],'IMFell',50,p.on(RUBY),'ls',600)
    p.lines([(440,392,1000,392)],INK,3);p.text(440,440,'OR THAT WAY. IT DEPENDS','IMFell',30,INK,'ls',560);p.text(230,F//2+176,SHORT,'CourierPrime-Regular',13,INK,'ms',250)
def back(p,k,c):
    p.text(70,120,"Tonight you're",'IMFell',52,INK,'ls');p.text(CW-70,124,c['n'],'Limelight',58,EM,'rs',640);p.lines([(70,150,CW-70,150)],YB if not p.low else TONER,8)
    job(p,c,70,198,1040,52,'IMFell');p.text(70,505,'There is no place like this seat.','Limelight',32,RUBY,'ls')
Q=['Somebody rides past on a bicycle','A farmhand helps out at a pig pen','A fortune is told with a crystal ball','Somebody is handed a lollipop','A horse changes colour','Trees throw apples','Snow falls on a field of flowers','Somebody gets a medal','A balloon leaves without a passenger','Somebody melts']
def card(p,n):
    c1=(EM,RUBY)[n];order=[0,3,1,5,2,6,7,4,9,8] if n%2 else list(range(10))
    p.text(90,210,'Kansas or Oz?','Limelight',140,c1,'ls',1480);p.text(90,290,'BROWN AND WHITE, OR FULL COLOUR. YOU DECIDE','Limelight',38,INK,'ls',1480)
    p.para(90,350,'Before the film, tick where you think each one happens. The film tells you as it goes: Kansas is brown and white, Oz is in colour. A point for each one right.','IMFell',42,1480)
    p.text(1250,610,'KANSAS','Limelight',38,SEP,'ms');p.text(1450,610,'OZ','Limelight',38,EM,'ms')
    for j,i in enumerate(order):
        y=700+j*112;p.text(90,y,Q[i],'IMFell',48,INK,'ls',1060)
        for x in(1250,1450):p.box(x-34,y-44,x+34,y+16,INK,5,6)
        p.lines([(90,y+40,1570,y+40)],(210,200,180),2)
    p.text(90,1880,'Most right picks the next film. Fewest right clicks their heels and clears the table.','IMFell',44,c1,'ls',1480)
    p.lines([(90,2010,1570,2010)],INK,4)
    for i in(0,1):
        for q in range(5):
            x=800+q*124;y=DISH['y'][i]-16;r=30
            p.draw(lambda d:[d.ellipse((x-r,y-r*.8,x,y+r*.2),outline=255,width=5),d.ellipse((x,y-r*.8,x+r,y+r*.2),outline=255,width=5),d.line((x-r+3,y-r*.1,x,y+r),fill=255,width=5),d.line((x+r-3,y-r*.1,x,y+r),fill=255,width=5)],INK)
    p.text(90,2320,'HOW MUCH HEART DID THE FOOD HAVE?','Limelight',46,INK,'ls',1480)
IST=['munchkin','poppy','four','slippers','kansas','toto'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.05,1.05,1.08,1.05,1.0,1.05]
INT=['wear sensible shoes, or ruby ones','bring a pillow','bring an oil can','bring something sparkly','wear gingham','bring the dog']
def invite(k):
    p=Page(IW,IH,(244,232,200),230+k,amt=.8);p.CREDIT=SHORT
    p.box(40,40,IW-40,IH-40,RUBY,10);p.box(70,70,IW-70,IH-70,SEP,3)
    p.text(540,200,'PROFESSOR MARVEL','AlfaSlabOne',76,RUBY,'ms',900);p.text(540,270,'READS YOUR PAST, PRESENT AND FUTURE','IMFell',38,INK,'ms',900)
    p.text(540,320,'IN HIS CRYSTAL. NO CHARGE TONIGHT','IMFell',38,INK,'ms',900)
    p.cut(S(IST[k]),ICR[k],620,620,540,690,lambda d,w,h:d.ellipse((0,0,w-1,h-1),fill=255),0,IG[k],credit=True);p.draw(lambda d:d.ellipse((230,380,850,1000),outline=255,width=10),SEP)
    p.lines([(150,1120,930,1120)],INK,3);p.text(540,1190,'I see you at a dinner. And a film.','IMFell',48,INK,'ms',900)
    p.text(540,1260,'I see you there as','IMFell',44,INK,'ms',900);p.text(540,1360,CAST[k]['n'],'Limelight',78,EM,'ms',880)
    for y,s in((1560,'FROM'),(1680,'WHEN')):p.text(150,y,s,'AlfaSlabOne',40,INK,'ls');p.lines([(320,y+20,930,y+20)],INK,3)
    p.hand(540,1810,INT[k],'WaitingfortheSunrise',60,PENCIL,.5,k,820,'m');return p
TABLE=(40,84,56);ORDER='apple|pie|lollipop|chicken|pork'
META={'host':'the Wizard, from behind a curtain','door':('Door sign: bell out of order','Bell out of order, please knock. The Emerald City. Nobody gets in to see the Wizard, except for dinner. The Wizard of Oz tonight.'),'show':('A travel brochure for the yellow brick road','A brochure for the yellow brick road: Munchkinland, the poppy field, the forest and the Emerald City, with travel tips'),'place':('Crossroads signpost place cards with a secret job','Six wooden signposts to cut and fold, a round photo on the front and a secret job on the back'),'game':('Kansas or Oz?','Ten moments to place in Kansas or Oz, checked as the film turns to colour, then hearts for the food'),'whole':'The Wizard of Oz kit laid out flat: the bell out of order door sign, the yellow brick road brochure, signposts, a Kansas or Oz card and a fortune card invite','inside':['A bell out of order sign for the door','A travel brochure for the yellow brick road','A signpost and a secret job for each guest','A Kansas or Oz card each','A fortune card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
