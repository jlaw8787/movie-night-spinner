"""Clueless (1995). Beverly Hills, a computer that picks your outfit, a makeover, and grades that can be talked up.
Showpiece: Cher's wardrobe planner for the week. Door: as if. Place: a teen magazine cover. Game: whatever, as if, totally, played with hands. Invite: a report card."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Clueless (1995)";KEY='clueless-1995';PRE='clueless'
STILLS={
 'cher':(18,),
 'dionne':(12,),
 'tai':(28,),
 'josh':(21,),
 'christian':(23,),
 'closet':(29,),
 'camera':(24,),
 'wedding':(37,),
 'grades':(32,),
 'mall':(8,),
 'pc':(22,)
}
CREDIT="Clueless (1995), Paramount Pictures. Still via TMDB.";SHORT='Clueless (1995). Still via TMDB.'
INK=(36,30,40);YEL=(240,206,60);PINK=(232,92,150);BLK=(30,28,32);WHITE=(250,248,246);LIL=(214,196,232)
S=lambda i:f'clueless-{i}'
CAST=[dict(n='Cher Horowitz',st='cher',crop=(0.24,0.0,0.7,1),g=1.0,job='You are a good person and you would like that noted. Give one guest a makeover tip they did not ask for. Negotiate for a bigger slice of pudding.'),
 dict(n='Dionne',st='dionne',crop=(0.56,0.0,0.94,1),g=1.0,job='You are named after a great singer and you mention it. Wear a hat at the table. Have a small argument on the phone with someone.'),
 dict(n='Tai',st='tai',crop=(0.18,0.08,0.5,0.86),g=1.05,job='You are new here and everything is a lot. Ask what three words mean. Accept a makeover, then do your own thing anyway.'),
 dict(n='Josh',st='josh',crop=(0.08,0.0,0.5,1),g=1.0,job='You are only here for the food and the conversation. Bring up a book nobody has read. Roll your eyes, kindly, at the host.'),
 dict(n='Christian',st='christian',crop=(0.6,0.0,0.94,1),g=1.0,job='You dress like it is the fifties. Recommend an old film to everyone. Compliment the host\'s taste, in detail.'),
 dict(n='The Closet',st='closet',crop=(0.12,0.0,0.9,1),g=1.0,job='You decide what everyone wears. Rate every outfit at the table out of ten. Reject one, politely.')]
stock=lambda k:WHITE
NAME=dict(x=620,y=330,w=500,s=96)
GSTOCK=[WHITE,(250,244,248)]
DISH=dict(x=90,y=(2180,2280),w=560,s=44)
FIELDS=dict(guest=dict(x=200,y=640,w=700,s=96,f='felt',rot=-1,col=[36,30,40]),host=dict(x=330,y=1630,w=560,s=80),day=dict(x=330,y=1740,w=330,s=80),time=dict(x=780,y=1740,w=200,s=80))
def plaid(p,x0,y0,x1,y1,base=YEL,s=120):
    if p.low:return
    p.block(x0,y0,x1,y1,base,0)
    p.draw(lambda d:[d.rectangle((x,y0,x+22,y1),fill=255) for x in range(int(x0)+40,int(x1),s)]+[d.rectangle((x0,y,x1,y+22),fill=255) for y in range(int(y0)+40,int(y1),s)],BLK,.55)
    p.draw(lambda d:[d.rectangle((x,y0,x+6,y1),fill=255) for x in range(int(x0)+90,int(x1),s)]+[d.rectangle((x0,y,x1,y+6),fill=255) for y in range(int(y0)+90,int(y1),s)],(250,250,250),.6)
def door(low):
    p=Page(2480,3508,WHITE,341,low,tex='Paper001',amt=.4);p.CREDIT=CREDIT
    plaid(p,0,0,2480,900)
    p.block(240,220,2240,700,WHITE,20,low=0);p.box(240,220,2240,700,INK,6,20)
    p.text(1240,500,'AS IF','Righteous',300,PINK,'ms',1900)
    p.text(1240,640,'YOU WOULD SHOW UP WITHOUT PUDDING','JosefinSans',70,INK,'ms',1900,700)
    p.photo(S('closet'),(.0,.0,1,1),1700,950,1240,1600,-1.5,1.05,border=28,tapes=((-.9,-1,-30),(.9,-1,30)))
    for i,t in enumerate(('Outfits will be judged at the door. Kindly.','Phones on, obviously. We are not animals.','Shoes off on the white rug. It is a Persian.')):p.text(1240,2350+i*120,t,'JosefinSans',76,INK,'ms',2200,500)
    p.text(1240,2840,'CLUELESS TONIGHT, WITH DINNER','Righteous',120,INK,'ms',2200)
    p.hand(1240,3180,'dress code: whatever. but make it cute',size=104,col=p.on(PINK,BIRO),rot=-1.5,seed=4,a='m',w=2000);return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,246,248),343,low,tex='Paper001',amt=.5);p.CREDIT=CREDIT
    if not p.low:p.block(0,0,2480,360,PINK,0)
    p.text(200,220,'My Week, Outfits','Yellowtail',190,p.on(WHITE,TONER),'ls',1800)
    p.text(2280,300,'PROPERTY OF C. HOROWITZ','JosefinSans',44,p.on(WHITE,TONER),'rs',900,700)
    D=[('MON','Debate class. Yellow plaid set, white knee socks.','the full look. no notes.'),('TUE','Driving test. Something that says calm.','did not pass. that car was parked badly.'),('WED','Valley party. White dress, Calvin Klein.','daddy asked who said it was a dress.'),('THU','Makeover day for Tai. Pastels, sweater sets.','she looks amazing. i made her.'),('FRI','Pismo Beach disaster relief. Something giving.','donated my skis. kept the good dress.')]
    y=470
    for i,(d,t,h) in enumerate(D):
        p.box(200,y,2280,y+380,INK,4,16)
        if not p.low:p.block(200,y,520,y+380,(LIL,YEL,(196,232,220),(250,214,226),(214,226,250))[i],16)
        p.text(360,y+230,d,'Righteous',110,INK,'ms',300)
        p.text(580,y+110,t,'JosefinSans',62,INK,'ls',1640,600)
        p.lines([(580,y+170,2220,y+170),(580,y+270,2220,y+270)],(200,190,200),2)
        p.hand(600,y+250,h,size=84,col=p.on((150,40,110),BIRO),rot=-.6,seed=i,w=1500)
        y+=420
    p.photo(S('camera'),(.0,.0,1,1),640,400,820,2820,-3,1.05,border=16,tapes=((0,-1,90),))
    p.photo(S('wedding'),(.0,.0,1,1),640,400,1660,2840,3,1.05,border=16,tapes=((0,-1,80),))
    p.text(1240,3180,'WEEKEND: wear something you will want in the wedding photos.','JosefinSans',56,INK,'ms',2100,600)
    p.stamp('TOTALLY BUGGIN',1240,3370,-3,90,PINK,font='Righteous',wt=None);return p.out('show-black' if low else 'show')
def front(p,k,c):
    p.photo(S(c['st']),c['crop'],420,F-90,270,F//2,0,c['g'],border=0,credit=False)
    p.text(520,140,'BEVERLY','Righteous',96,PINK,'ls',600);p.text(526,186,'THE TEEN ISSUE','JosefinSans',30,INK,'ls',600,700)
    if not p.low:p.block(520,210,CW-60,250,YEL,4)
    p.text(530,240,'COVER STAR, TONIGHT ONLY','JosefinSans',26,INK,'ls',560,700)
    p.lines([(520,350,CW-60,350)],INK,3)
    p.text(520,410,'As '+c['n']+'. Plus:','JosefinSans',30,INK,'ls',600,600);p.text(520,454,'twelve ways to wear a cardigan','JosefinSans',28,PINK,'ls',600,500)
def back(p,k,c):
    plaid(p,0,0,CW,90,YEL,90)
    p.text(60,170,'Your look tonight','Yellowtail',72,PINK,'ls',600);p.text(CW-60,170,c['n'],'Righteous',44,INK,'rs',460)
    job(p,c,60,250,1060,46,'JosefinSans');p.text(60,510,'Whatever happens, keep it cute.','JosefinSans',30,PINK,'ls',1060,600)
def card(p,n):
    c1=(PINK,INK)[n]
    plaid(p,0,0,GW,120,(YEL,LIL)[n],100)
    p.text(90,300,'Whatever, As If, Totally','Righteous',96,c1,'ls',1480);p.text(90,370,'FOR TWO. LIKE SCISSORS, PAPER, ROCK, BUT BETTER DRESSED','JosefinSans',38,INK,'ls',1480,700)
    H=[('WHATEVER','thumbs and first fingers make a W'),('AS IF','one hand up, palm out, eyes rolled'),('TOTALLY','two thumbs up')]
    for i,(a,b) in enumerate(H):
        y=500+i*130;p.text(90,y,a,'Righteous',64,c1,'ls',500);p.text(560,y,b,'JosefinSans',44,INK,'ls',960,500)
    p.para(90,930,'Count to three, then both of you make a sign. Whatever beats Totally, because nobody cares. Totally beats As If, because agreeing is nicer. As If beats Whatever, because it is ruder. Same sign, go again. First to five wins the round.','JosefinSans',46,1480,INK,1.32,wt=400)
    p.text(90,1300,'ROUNDS','Righteous',50,c1,'ls',400);p.text(700,1300,'YOU','Righteous',40,INK,'ms');p.text(1100,1300,'THEM','Righteous',40,INK,'ms')
    for i in range(4):
        y=1360+i*140;p.text(90,y+80,f'Round {i+1}','JosefinSans',48,INK,'ls',400,600)
        for x in(600,1000):p.box(x,y,x+200,y+110,INK,3,10)
    p.text(90,1980,'Most rounds won picks the film. Loser says way harsh, sincerely.','JosefinSans',44,INK,'ls',1480,500)
    p.lines([(90,2040,1570,2040)],INK,4)
    p.text(90,2110,'SHOPPING BAGS FOR THE FOOD, OUT OF FIVE','JosefinSans',38,c1,'ls',700,700)
    for i in(0,1):
        for q in range(5):
            x=880+q*130;y=DISH['y'][i]-20
            if p.low:p.draw(lambda d,x=x,y=y:[d.rectangle((x-34,y-24,x+34,y+40),outline=255,width=5),d.arc((x-18,y-50,x+18,y-6),180,360,fill=255,width=5)],TONER)
            else:p.draw(lambda d,x=x,y=y:[d.rectangle((x-34,y-24,x+34,y+40),fill=255),d.arc((x-18,y-50,x+18,y-6),180,360,fill=255,width=6)],(PINK,(90,170,200),YEL,LIL,(240,140,100))[q])
IST=['grades','mall','pc','wedding','camera','closet'];ICR=[(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1),(.0,.0,1,1)];IG=[1.0,1.0,1.0,1.0,1.0,1.0]
INT=['grades can be negotiated','we might go to the mall after','dress to the computer','pink is a neutral','smile for the photo','wear the yellow plaid']
def invite(k):
    p=Page(IW,IH,(230,226,232),400+k,tex='Paper001',amt=.4);p.CREDIT=SHORT
    p.block(80,80,1000,1840,WHITE,10);p.box(80,80,1000,1840,INK,4,10)
    p.text(540,200,'BRONSON ALCOTT HIGH SCHOOL','Righteous',44,INK,'ms',860);p.text(540,260,'PROGRESS REPORT. DINNER TERM','JosefinSans',32,PINK,'ms',860,700)
    p.text(140,370,'STUDENT','JosefinSans',26,INK,'ls',200,700);p.lines([(140,660,940,660)],INK,3)
    p.photo(S(IST[k]),ICR[k],520,300,700,440,(1.2,-1.4,1,-1.2,1.4,-1)[k],1.0,border=10)
    G=[('Showing up on time','A'),('Dinner','A'),('The film','A'),('Dressing for the occasion','A+'),('Leaving early','F')]
    y=760
    for a,g in G:p.text(140,y,a,'JosefinSans',40,INK,'ls',600,500);p.text(900,y,g,'Righteous',52,PINK,'rs');p.lines([(140,y+20,940,y+20)],(210,200,210),2);y+=90
    p.text(540,1260,'ATTENDING AS '+CAST[k]['n'].upper(),'Righteous',36,INK,'ms',860)
    p.hand(540,1400,INT[k],'WaitingfortheSunrise',52,PENCIL,.5,k,760,'m')
    for y,s in((1630,'TEACHER'),(1740,'WHEN')):p.text(140,y,s,'JosefinSans',26,INK,'ls',200,700);p.lines([(320,y+16,940,y+16)],INK,3)
    return p
TABLE=(70,56,70);ORDER='roll|snapper|tomato|pretzel|corn chip|cupcake'
META={'host':'the teacher','door':('Door sign: as if','As if you would show up without pudding. Outfits judged at the door, kindly. Clueless tonight.'),'show':("Cher's outfit planner for the week","Cher's outfit planner: yellow plaid for debate class, a Calvin Klein for the Valley party, and Pismo Beach disaster relief"),'place':('Teen magazine cover place cards with a secret job','Six teen magazine covers with a photo on the front and a secret job on the back'),'game':('Whatever, as if, totally','A hand game for two, like scissors, paper, rock, then shopping bags for the food'),'whole':'The Clueless kit laid out flat: the as if door sign, the outfit planner, magazine cover place cards, a whatever, as if, totally card and a report card invite','inside':['An as if sign for the door',"Cher's outfit planner for the week",'A magazine cover and a secret job for each guest','A whatever, as if, totally card for every two guests','A report card invite for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
