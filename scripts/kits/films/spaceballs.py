"""Spaceballs (1987). Planet Spaceball has used up its air, so its leaders plan to steal the air of Druidia, and a space hero for hire and his half-dog sidekick end up rescuing its princess.
Showpiece: a can of Perri-Air, the president's private stash of fresh air, with its label laid out flat. Door: the speed dial, past ludicrous to plaid. Place: Dark Helmet's helmet with the photo in the opening. Game: guess the five digit combination. Invite: a merchandise price tag."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Spaceballs (1987)";KEY='spaceballs-1987';PRE='sb'
STILLS={
 'lone':(24,),
 'barf':(38,),
 'vespa':(6,),
 'helmet':(45,),
 'yogurt':(11,),
 'skroob':(31,),
 'crew':(34,),
 'eagle':(10,),
 'castle':(17,),
 'duel':(27,),
 'luggage':(36,)
}
CREDIT="Spaceballs (1987), Metro-Goldwyn-Mayer. Still via TMDB.";SHORT='Spaceballs (1987). Still via TMDB.'
INK=(26,26,34);NAVY=(22,26,52);SKY=(150,200,232);DSKY=(60,120,170);GOLD=(222,176,60);RED=(196,48,44);GREY=(150,152,160);CREAM=(246,242,230);PAPER=(244,240,232)
S=lambda i:f'sb-{i}'
CAST=[dict(n='Lone Starr',st='lone',crop=(0.56,0.02,0.94,0.72),g=1.15,role='HERO FOR HIRE',job='You fly a beaten up space camper and you owe Pizza the Hutt a lot of money. Offer to help anyone who looks stuck. Then ask if there is a reward.'),
 dict(n='Barf',st='barf',crop=(0.36,0.0,0.82,0.78),g=1.1,role='HALF MAN, HALF DOG',job='You are a Mawg, half man and half dog. Sniff each dish before you eat it. If anyone says your name, look up very quickly.'),
 dict(n='Princess Vespa',st='vespa',crop=(0.62,0.0,1.0,0.72),g=1.05,role='A DRUISH PRINCESS',job='You are a Druish princess and you never travel light. Complain politely about your chair. Fix your hair whenever someone looks your way.'),
 dict(n='Dark Helmet',st='helmet',crop=(0.36,0.0,0.9,0.96),g=1.15,role='IN CHARGE, APPARENTLY',job='You are in charge and the helmet makes sure everyone knows it. Tell one guest you are their father\'s brother\'s nephew\'s cousin\'s former roommate.'),
 dict(n='Yogurt',st='yogurt',crop=(0.34,0.0,0.74,0.58),g=1.05,role='THE WISE ONE',job='You are small, wise and very good at selling things. Offer each guest something from the table, for a price. Bargain hard over the bread.'),
 dict(n='President Skroob',st='skroob',crop=(0.64,0.24,0.92,0.78),g=1.1,role='PRESIDENT OF SPACEBALL',job='Your planet has run out of air. Take one long, happy sniff from an empty glass. Tell someone your luggage has the same combination as theirs.')]
stock=lambda k:PAPER
NAME=dict(x=560,y=250,w=560,s=112)
GSTOCK=[PAPER,(236,238,244)]
DISH=dict(x=130,y=(990,1090),w=560,s=38)
FIELDS=dict(guest=dict(x=540,y=1250,w=600,s=100,f='felt',rot=-1,col=[22,26,52],a='m'),host=dict(x=330,y=1450,w=530,s=70),day=dict(x=330,y=1560,w=300,s=70),time=dict(x=760,y=1560,w=150,s=70))
def can(p,x,y,s=1.,fill=SKY,col=INK):
    """a can of air. x,y the middle of its foot. s=1 is about 60 wide"""
    w,h=30*s,80*s
    if not p.low:p.draw(lambda d:d.rounded_rectangle((x-w,y-h,x+w,y),6*s,fill=255),fill,1.)
    p.draw(lambda d:d.rounded_rectangle((x-w,y-h,x+w,y),6*s,outline=255,width=max(3,int(4*s))),col)
    p.lines([(x-w,y-h+14*s,x+w,y-h+14*s),(x-w,y-14*s,x+w,y-14*s)],col,max(2,int(3*s)))
    if not p.low:p.draw(lambda d:d.rectangle((x-w+4*s,y-h*.62,x+w-4*s,y-h*.36),fill=255),WHITE,1.)
def plaid(d,x0,y0,x1,y1,s=36):
    for x in range(int(x0),int(x1),s):d.rectangle((x,y0,x+s//3,y1),fill=255)
    for y in range(int(y0),int(y1),s):d.rectangle((x0,y,x1,y+s//3),fill=255)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else NAVY,4101,low,tex='Paper001',amt=.35);p.CREDIT=CREDIT
    if not p.low:
        r=np.random.default_rng(4);P=[(r.uniform(0,2480),r.uniform(0,3508),r.uniform(2,6)) for _ in range(260)]
        p.draw(lambda d:[d.ellipse((x-s,y-s,x+s,y+s),fill=255) for x,y,s in P],(230,230,240),.8)
    cx,cy,R=1240,1300,960
    if not p.low:p.draw(lambda d:d.pieslice((cx-R-40,cy-R-40,cx+R+40,cy+R+40),180,360,fill=255),CREAM,1.)
    p.draw(lambda d:d.arc((cx-R-40,cy-R-40,cx+R+40,cy+R+40),180,360,fill=255,width=12),p.on(INK,TONER))
    seg=[('LIGHT',SKY),('RIDICULOUS',GOLD),('LUDICROUS',RED),('PLAID',None)]
    for i,(t,c) in enumerate(seg):
        a0,a1=180+i*45,180+(i+1)*45
        if c and p.low:p.draw(lambda d,a0=a0,a1=a1:[d.arc((cx-R,cy-R,cx+R,cy+R),a0,a1,fill=255,width=6),d.arc((cx-R+260,cy-R+260,cx+R-260,cy+R-260),a0,a1,fill=255,width=6)],TONER)
        elif c:p.draw(lambda d,a0=a0,a1=a1:[d.pieslice((cx-R,cy-R,cx+R,cy+R),a0,a1,fill=255),d.ellipse((cx-R+260,cy-R+260,cx+R-260,cy+R-260),fill=0)],c,1.)
        else:
            im=Image.new('L',(2480,3508),0);dd=ImageDraw.Draw(im);plaid(dd,cx,cy-R,cx+R,cy,60);m2=Image.new('L',(2480,3508),0);q=ImageDraw.Draw(m2);q.pieslice((cx-R,cy-R,cx+R,cy+R),a0,a1,fill=255);q.ellipse((cx-R+260,cy-R+260,cx+R-260,cy+R-260),fill=0)
            m=np.asarray(im,np.float32)/255*np.asarray(m2,np.float32)/255;p.paint(blur(m,.8),p.c(RED),.55,0,0,False)
            p.paint(blur(np.roll(np.asarray(im,np.float32)/255,30,1)*np.asarray(m2,np.float32)/255,.8),p.c((40,90,60)),.35,0,0,False)
        am=np.radians(a0+22.5);tx,ty=cx+(R-130)*np.cos(am),cy+(R-130)*np.sin(am)
        p.text(int(tx),int(ty)+30,t,'Michroma',70 if len(t)<8 else 56,p.on(INK,TONER),'ms',420,rot=-(np.degrees(am)+90))
    for i in range(5):
        a=np.radians(180+i*45);p.lines([(cx+(R-260)*np.cos(a),cy+(R-260)*np.sin(a),cx+R*np.cos(a),cy+R*np.sin(a))],INK,8)
    a=np.radians(180+168);p.draw(lambda d:d.polygon([(cx+20*np.cos(a+1.57),cy+20*np.sin(a+1.57)),(cx+(R-60)*np.cos(a),cy+(R-60)*np.sin(a)),(cx-20*np.cos(a+1.57),cy-20*np.sin(a+1.57))],fill=255),p.on(INK,TONER),1.)
    if not p.low:p.draw(lambda d:d.ellipse((cx-70,cy-70,cx+70,cy+70),fill=255),INK,1.)
    p.draw(lambda d:d.ellipse((cx-70,cy-70,cx+70,cy+70),outline=255,width=8),p.on(GREY,TONER))
    p.lines([(cx-R-40,cy,cx+R+40,cy)],p.on(INK,TONER),12)
    p.text(1240,1500,'DINNER AT LUDICROUS SPEED','Michroma',96,p.on(GOLD,TONER),'ms',2100)
    p.photo(S('crew'),(.0,.0,1,1),1800,1012,1240,2200,-1.2,1.08,border=26,tapes=((-.92,-1,-30),(.92,-1,30)))
    p.text(1240,2900,'"They\'ve gone to plaid!"','Righteous',130,p.on(WHITE,TONER),'ms',2100)
    p.text(1240,3020,'BARF','Michroma',50,p.on(SKY,TONER),'ms',sp=12)
    for i,t in enumerate(('Fasten your seatbelt. Pass the salt.',)):p.text(1240,3200+i*120,t,'Righteous',90,p.on(CREAM,TONER),'ms',2100)
    p.text(1240,3410,'SPACEBALLS TONIGHT, WITH DINNER','Michroma',62,p.on(RED,TONER),'ms',2200)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (214,222,232),4103,low,tex='Paper006',amt=.5);p.CREDIT=CREDIT
    x0,x1,y0,y1=420,2060,180,2560
    # the can, flat
    if not p.low:p.block(x0,y0,x1,y1,(196,206,216),40,1.)
    p.box(x0,y0,x1,y1,INK,10,40)
    for y in(y0+90,y1-90):p.lines([(x0,y,x1,y)],INK,6)
    if not p.low:p.draw(lambda d:d.rounded_rectangle((1120,y0-80,1360,y0+10),30,fill=255),GREY,1.)
    p.draw(lambda d:d.rounded_rectangle((1120,y0-80,1360,y0+10),30,outline=255,width=8),INK)
    if not p.low:p.block(x0+60,y0+200,x1-60,y1-200,SKY,20,1.)
    p.box(x0+60,y0+200,x1-60,y1-200,INK,6,20)
    if not p.low:p.draw(lambda d:[d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=6) for x,y,r in((700,520,40),(1760,640,30),(820,1700,26),(1700,1500,46),(1600,820,20),(640,1300,22))],WHITE,.9)
    p.text(1240,600,'PERRI-AIR','Righteous',250,p.on(NAVY,TONER),'ms',1400)
    p.text(1240,720,'SPARKLING FRESH AIR','Michroma',60,p.on(NAVY,TONER),'ms',1400)
    p.lines([(640,800,1840,800)],p.on(NAVY,TONER),5)
    p.para(1240,880,['Canned for the very important.','Keep in your desk drawer.','Open slowly. Breathe deeply.','Do not share with the whole planet.'],'Righteous',74,1400,p.on(INK,TONER),1.3,'m')
    if not p.low:p.block(620,1340,1860,2240,WHITE,12,1.)
    p.box(620,1340,1860,2240,INK,6,12)
    p.text(660,1440,'Air facts','Righteous',96,INK,'ls',800)
    p.lines([(660,1470,1820,1470)],INK,12)
    R=[('Serving size','one big sniff'),('Servings per can','about one'),('Fresh air','100%'),('Planets used up','one'),('Best before','ludicrous speed'),('Combination','please change it')]
    for i,(a,b) in enumerate(R):
        y=1570+i*108;p.text(660,y,a,'Michroma',44,INK,'ls',560);p.text(1820,y,b,'Righteous',60,INK,'rs',560)
        p.lines([(660,y+30,1820,y+30)],INK,3)
    p.text(1240,y1+150,'A CAN OF FRESH AIR FROM THE PRESIDENT\'S DESK DRAWER','Michroma',50,p.on(NAVY,TONER),'ms',2200)
    p.photo(S('skroob'),(.0,.0,1,1),900,506,690,3150,-3,1.08,border=16,tapes=((0,-1,90),))
    p.photo(S('luggage'),(.0,.0,1,1),900,506,1790,3170,3,1.0,border=16,tapes=((0,-1,86),))
    return p.out('show-black' if low else 'show')
def helmet(d,x,y,s):
    """Dark Helmet's helmet, front on: a tall dome with a wide brim. x,y the top middle"""
    P=[(-210,330),(-220,220),(-200,110),(-150,30),(-80,0),(0,-8),(80,0),(150,30),(200,110),(220,220),(210,330),(250,420),(-250,420)]
    d.polygon([(x+a*s,y+b*s) for a,b in P],fill=255)
def front(p,k,c):
    hx,hy=280,40
    if not p.low:p.draw(lambda d:helmet(d,hx,hy,1.1),(30,30,36),1.)
    else:
        im=Image.new('L',(CW,F),0);helmet(ImageDraw.Draw(im),hx,hy,1.1);m=np.asarray(im,np.float32)/255;kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));p.paint(blur(np.clip(m-cv2.erode(m,kk),0,1),.7),TONER)
    p.cut(S(c['st']),c['crop'],290,300,hx,hy+300,lambda d,w,h:d.rounded_rectangle((0,0,w,h),int(w*.18),fill=255),0,c['g'])
    p.draw(lambda d:d.rounded_rectangle((hx-145,hy+150,hx+145,hy+450),52,outline=255,width=6),p.on(GREY,TONER))
    p.text(560,96,c['role'],'Michroma',30,p.on(RED,TONER),'ls',560)
    p.lines([(560,272,CW-60,272)],INK,3)
    p.text(560,340,c['n'].upper(),'Michroma',34,INK,'ls',560)
    for i in range(3):can(p,900+i*90,480,.8,SKY if i!=1 else GOLD)
def back(p,k,c):
    p.text(60,140,'Your secret orders','Righteous',72,p.on(NAVY,TONER),'ls',700);p.text(CW-60,126,c['n'].upper(),'Michroma',26,INK,'rs',360)
    p.lines([(60,170,CW-60,170)],INK,4)
    job(p,c,60,245,1060,50,'PatrickHand',rows=3)
    p.text(60,505,'Keep it secret. The radar is not jammed.','Michroma',30,p.on(RED,TONER),'ls',1060)
def card(p,n):
    c1=(RED,DSKY)[n];c2=(DSKY,RED)[n]
    p.text(90,200,'GUESS THE','Michroma',70,c1,'ls',1000)
    p.text(80,360,'Combination','Righteous',170,INK,'ls',1060)
    # a keypad, top right
    x0,y0=1230,90
    if not p.low:p.block(x0,y0,x0+340,y0+420,(206,208,214),16,1.)
    p.box(x0,y0,x0+340,y0+420,INK,5,16)
    for i in range(6):
        bx,by=x0+40+i%2*140,y0+50+i//2*120
        p.box(bx,by,bx+120,by+90,INK,4,12)
        p.text(bx+60,by+45,('1','2','3','4','5','AB'[n])[i],'Michroma',44,c1 if i==5 else INK,'mm')
    p.para(90,470,'For two. At the foot of this card, write a secret five digit combination using 1, 2, 3, 4 and 5, each once. Never 1 2 3 4 5. Fold it under. Take turns guessing your partner\'s combination. After each guess they tell you how many digits are in the right place. Fewest guesses wins.','PatrickHand',50,1100,INK,1.22)
    p.box(90,830,1570,1140,INK,4,14)
    p.text(130,895,'CANS OF AIR FOR THE FOOD, OUT OF FIVE','Michroma',30,c1,'ls',900)
    for i in(0,1):
        for q in range(5):can(p,860+q*150,DISH['y'][i]+20,.95,SKY if q%2==0 else GOLD)
    y=1260
    p.text(90,y,'YOUR GUESSES','Michroma',36,c2,'ls',700);p.text(1570,y,'RIGHT PLACE','Michroma',30,c2,'rs',500)
    p.lines([(90,y+22,1570,y+22)],INK,3)
    for r in range(7):
        yy=y+60+r*100
        p.text(110,yy+62,str(r+1),'Michroma',40,c1,'ls')
        for j in range(5):x=220+j*130;p.box(x,yy,x+104,yy+80,INK,4,10)
        p.box(1420,yy,1570,yy+80,INK,4,10)
    yy=y+60+7*100+20
    p.text(830,yy+40,'"That\'s amazing! I\'ve got the same combination on my luggage!"','Righteous',46,c1,'ms',1480)
    p.text(830,yy+100,'PRESIDENT SKROOB','Michroma',28,INK,'ms')
    f=2200;p.lines([(x,f,x+18,f) for x in range(60,1600,32)],(120,120,120),3)
    p.text(90,f+80,'FOLD UNDER. MY SECRET COMBINATION:','Michroma',30,INK,'ls',800)
    for j in range(5):x=960+j*120;p.box(x,f+30,x+96,f+120,INK,5,10)
IST=['crew','helmet','castle','duel','luggage','lone'];ICR=[(.0,.0,1,1)]*6;IG=[1.08,1.15,1.0,1.08,1.0,1.15]
PRICE=['1,000,000','999,999','12,345','54,321','1,234,500','3']
def invite(k):
    p=Page(IW,IH,NAVY,4140+k,tex='Paper001',amt=.3);p.CREDIT=SHORT
    if not p.low:
        r=np.random.default_rng(10+k);P=[(r.uniform(0,IW),r.uniform(0,IH),r.uniform(1.5,4)) for _ in range(120)]
        p.draw(lambda d:[d.ellipse((x-s,y-s,x+s,y+s),fill=255) for x,y,s in P],(230,230,240),.8)
    T=[(260,140),(820,140),(980,300),(980,1800),(100,1800),(100,300)]
    im=Image.new('L',(IW,IH),0);d=ImageDraw.Draw(im);d.polygon(T,fill=255);d.ellipse((490,170,590,270),fill=0);m=np.asarray(im,np.float32)/255;p.paint(blur(m,.8),(250,232,120),1.,wear=False)
    p.draw(lambda d:d.ellipse((490,170,590,270),outline=255,width=8),INK)
    p.draw(lambda d:d.line([(540,175),(520,80),(600,0)],fill=255,width=8,joint='curve'),(240,240,240))
    p.text(540,380,'SPACEBALLS','Michroma',80,INK,'ms',760)
    p.text(540,470,'THE DINNER','Righteous',96,RED,'ms',760)
    p.photo(S(IST[k]),ICR[k],620,349,540,720,(1.2,-1.4,1,-1.2,1.4,-1)[k],IG[k],border=12)
    p.text(540,980,'Dinner and a film. Ask about the merchandise.','PatrickHand',46,INK,'ms',760)
    p.text(540,1070,'ADMIT ONE EARTHLING','Michroma',36,NAVY,'ms',760)
    p.lines([(230,1270,850,1270)],INK,3)
    p.text(540,1340,'COMING AS '+CAST[k]['n'].upper(),'Michroma',30,RED,'ms',760)
    for y,s in((1450,'HOST'),(1560,'WHEN')):p.text(180,y,s,'Michroma',28,INK,'ls',140);p.lines([(320,y+16,880,y+16)],INK,3)
    p.text(540,1650,'PRICE','Michroma',30,INK,'ms',sp=8)
    z=p.text(540,1720,PRICE[k]+' SPACEBUCKS','Michroma',46,INK,'ms',760);w=width(PRICE[k]+' SPACEBUCKS','Michroma',z)
    p.strike([(540-w/2-10,1712),(540+w/2+10,1698)],RED,8)
    p.hand(700,1790,'free tonight','ReenieBeanie',84,RED,-4,k,500,'m')
    return p
TABLE=(22,26,52);ORDER='pizza the hutt|perri-air|corned beef|yog|pretzel|snack mix|goug'
META={'host':'the president with the luggage','door':('Door sign: ludicrous speed','The speed dial from light to ridiculous to ludicrous and on into plaid, over a photo of the crew at the controls. Dinner at ludicrous speed.'),'show':('A can of Perri-Air','A can of Perri-Air, the president\'s private fresh air, laid out flat: sparkling fresh air, open slowly, and air facts on the side, from serving size to please change the combination'),'place':('Helmet place cards with a secret job','Six of Dark Helmet\'s helmets with the photo in the opening, the guest\'s name beside it, and secret orders on the back'),'game':('Guess the combination','Crack your partner\'s five digit combination in the fewest guesses, never 1 2 3 4 5, with cans of air for the food'),'whole':'The Spaceballs kit laid out flat: the ludicrous speed door sign, a can of Perri-Air, helmet place cards, a guess the combination card and a merchandise price tag invite','inside':['A ludicrous speed sign for the door','A can of Perri-Air, flat','A helmet and secret orders for each guest','A guess the combination card for every two guests','A merchandise price tag invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
