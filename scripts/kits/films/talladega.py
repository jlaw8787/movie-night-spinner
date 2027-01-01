"""Talladega Nights: The Ballad of Ricky Bobby (2006). A NASCAR driver who only knows how to win loses his nerve after a crash and has to find his way back to the track.
Showpiece: the view from the driver's seat, with a sponsor's sticker right across the windscreen. Door: cougar in the car. Place: a race suit covered in patches. Game: race caller. Invite: the pit board."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Talladega Nights: The Ballad of Ricky Bobby (2006)";KEY='talladega-nights-the-ballad-of-ricky-bobby-2006';PRE='tdn'
STILLS={'ricky':(8,),'cal':(8,),'jean':(7,),'cougar':(15,),'crowd':(13,),'trophy':(10,),'crash':(16,)
}
CREDIT="Talladega Nights (2006), Columbia Pictures. Still via TMDB.";SHORT='Talladega Nights (2006). Still via TMDB.'
INK=(22,24,30);RED=(206,30,40);BLUE=(24,64,150);YEL=(250,200,30);WHITE=(250,250,248)
S=lambda i:f'tdn-{i}'
CAST=[dict(n='Ricky Bobby',st='ricky',f=(.36,.2,.4),job='You only know one speed. Be first to finish each course, then wait very patiently.'),
 dict(n='Cal Naughton Jr.',st='cal',f=(.61,.24,.4),job='You are the loyal teammate. Cheer for whoever finishes first.'),
 dict(n='Jean Girard',st='jean',f=(.645,.36,.62),job='You are very sophisticated. Describe every dish like a fancy food critic.'),
 dict(n='The Cougar',st='cougar',f=(.27,.32,.5),job='You are a wild cat in the passenger seat. Growl softly when someone takes the last bite.'),
 dict(n='The Grandstand',st='crowd',box=(.0,.18,.72,1),job='You are forty thousand fans. Do a wave down the table when the food arrives.'),
 dict(n='Victory Lane',st='trophy',f=(.52,.2,.42),job='You are the winner\'s circle. Hand out a pretend trophy to the cook.')]
SUIT=((196,30,40),(28,60,150),(24,110,70),(214,140,20),(70,74,84),(120,40,130))
stock=lambda k:SUIT[k]
NAME=dict(x=622,y=262,w=430,s=116)
GSTOCK=[WHITE,(246,244,236)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1196,w=720,s=116,f='felt',rot=-1,col=[22,24,30],a='m'),host=dict(x=430,y=1372,w=470,s=92,col=[26,48,142]),day=dict(x=430,y=1512,w=300,s=92,col=[26,48,142]),time=dict(x=760,y=1512,w=150,s=92,col=[26,48,142]))
def flag(p,x,y,s=1.,col=INK):
    p.draw(lambda d:(d.line((x-16*s,y-20*s,x-16*s,y+22*s),fill=255,width=3),d.rectangle((x-16*s,y-20*s,x+18*s,y+2*s),outline=255,width=3),d.rectangle((x-16*s,y-20*s,x+1*s,y-9*s),fill=255),d.rectangle((x+1*s,y-9*s,x+18*s,y+2*s),fill=255)),col,1.)
def checks(p,y,h,n=20):
    w=2480/n
    for i in range(n):
        for j in range(2):
            if (i+j)%2==0:p.block(i*w,y+j*h/2,(i+1)*w,y+(j+1)*h/2,INK,0)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (70,72,78),7801,low,tex='Paper006',amt=1.2);p.CREDIT=CREDIT
    if not low:tone(p,(1+.16*noise(3508,2480,3,4)+.08*noise(3508,2480,240,5)).astype(np.float32));[p.block(x,0,x+44,3508,(236,180,40),0,.9) for x in(1160,1276)]
    cx,cy,R=1240,1290,1235;Y=(252,202,30)
    def dia(r,q=70):
        a=[]
        for i,(u,v) in enumerate(((0,-1),(1,0),(0,1),(-1,0))):
            t=i*np.pi/2-np.pi/2;X,Z=cx+(r-q*1.4)*u,cy+(r-q*1.4)*v;a+=[(X+q*np.cos(w),Z+q*np.sin(w)) for w in np.linspace(t-np.pi/4,t+np.pi/4,10)]
        return a
    if not low:p.draw(lambda d:d.polygon([(a+16,b+30) for a,b in dia(R)],fill=255),(0,0,0),.6,24)
    wipe(p,0,0,2480,2530)
    poly(p,dia(R),Y,1.,12);K=p.on((22,22,24));P=dia(R-44,56);path(p,P+P[:1],K,20)
    p.text(cx,640,'LIVE','BowlbyOne',190,K,'ms',560);p.text(cx,900,'COUGAR','BowlbyOne',270,K,'ms',1150)
    w,h=1480,700
    if not low:p.block(cx-w//2-20,960-20,cx+w//2+20,960+h+20,(22,22,24),40,1.)
    p.cut(S('cougar'),(.08,.02,1,.80),w,h,cx,960+h//2,lambda d,a,b:d.rounded_rectangle((0,0,a,b),50,fill=255),0,1.35);p.text(cx+w//2-30,960+h-16,CREDIT,'CourierPrime-Regular',20,(250,250,240),'rs')
    if low:p.box(cx-w//2,960,cx+w//2,960+h,TONER,8,30)
    p.text(cx,1910,'IN THE CAR','BowlbyOne',230,K,'ms',1000);p.text(cx,2040,'KNOCK SOFTLY','Oswald',110,p.on((180,20,20)),'ms',640,wt=700)
    wipe(p,160,2590,2320,3360);p.block(160,2590,2320,3360,(246,246,242),30,1.,10)
    if not low:p.box(190,2620,2290,3330,RED,12,20)
    for i,t in enumerate(('It can smell fear.','It can also smell the chicken.')):p.text(1240,2780+i*166,t,'BowlbyOne',124,K,'ms',1900)
    p.text(1240,3110,'It is here to help with your nerves.','Oswald',96,K,'ms',1900,wt=500);p.text(1240,3260,'TALLADEGA NIGHTS TONIGHT, WITH DINNER','Oswald',92,p.on(RED),'ms',1940,wt=700)
    return p.out('door-black' if low else 'door')
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (28,28,32),7803,low,tex='Paper006',amt=.7);p.CREDIT=CREDIT
    # the track, past the glass
    W=[(330,300),(2150,300),(2400,1900),(80,1900)];P=[(360+1760*u,290-50*np.sin(np.pi*u)) for u in np.linspace(0,1,30)]+curve([(2120,290),(2172,330),(2186,390)],6)+curve([(2390,1800),(2394,1870),(2330,1906)],6)+[(2330-2180*u,1906+80*np.sin(np.pi*u)) for u in np.linspace(0,1,30)]+curve([(150,1906),(86,1870),(90,1800)],6)+curve([(294,390),(308,330),(360,290)],6);P=P+P[:1]
    p.cut(S('crash'),(0,0,.58,1),2340,1760,1240,1120,lambda d,w,h:d.polygon([((a-70)*w/2340,(b-240)*h/1760) for a,b in P],fill=255),0,1.12)
    if not low:path(p,P,(58,60,66),40);path(p,P,(110,112,120),8)
    else:path(p,P,TONER,12)
    p.text(1240,160,"THE VIEW FROM THE DRIVER'S SEAT",'Bungee',120,p.on(WHITE),'ms',2200)
    # the sticker
    T=[(420,560),(2080,520),(2150,1540),(2010,1700),(360,1690)]
    if not low:p.draw(lambda d:d.polygon([(a+14,b+22) for a,b in T],fill=255),(0,0,0),.5,16)
    clear(p,T);poly(p,T,(250,206,40),1.,10)
    Q=[(450,592),(2052,554),(2118,1524),(1994,1664),(392,1656)];path(p,Q+Q[:1],p.on(RED),22)
    p.text(1240,822,'HOME','BowlbyOne',240,p.on(RED),'ms',1400,rot=1);p.text(1240,1090,'COOKING','BowlbyOne',330,p.on(RED),'ms',1560,rot=1);p.text(1240,1260,'PROUD SPONSOR OF TONIGHT','Oswald',130,p.on(BLUE),'ms',1480,wt=700,rot=1)
    p.text(1240,1420,'NOW IN SECONDS','Oswald',150,p.on((22,24,30)),'ms',1200,wt=700,rot=1);p.text(1200,1570,'Do not remove. It is in the contract','Oswald',84,p.on((22,24,30)),'ms',1400,wt=500,rot=1)
    poly(p,[(2150,1540),(2010,1700),(1972,1528)],(250,246,226),1.,8)
    if not low:puff(p,[(2150,1540),(2010,1700),(1972,1528)],.4,0)
    # the dash
    D=curve([(0,2050),(600,1990),(1240,1966),(1880,1990),(2480,2050)],14)+[(2480,3508),(0,3508)]
    if not low:poly(p,D,(44,46,52),1.);m,a,b=inside(p,D);hh,ww=m.shape;yy,xx=np.mgrid[0:hh,0:ww];tone(p,(1+m*(.26*np.exp(-yy/90.)+.10*noise(hh,ww,4,3))).astype(np.float32),a,b)
    else:wipe(p,0,1990,2480,3508);path(p,D[:60],TONER,10)
    def dial(x,y,r,t,ticks,at):
        if not low:p.draw(lambda d:d.ellipse((x-r-22,y-r-22,x+r+22,y+r+22),fill=255),(170,174,180),1.);puff(p,ring(x,y,r+22),.5,0);p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),fill=255),(18,18,22),1.)
        else:p.draw(lambda d:d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=8),TONER)
        for i in range(21):
            a=np.radians(135+i*13.5);q=r*(.84 if i%5==0 else .9);p.lines([(x+q*np.cos(a),y+q*np.sin(a),x+r*.97*np.cos(a),y+r*.97*np.sin(a))],p.on(WHITE),8 if i%5==0 else 4)
        for i,s in enumerate(ticks):a=np.radians(135+i*270/(len(ticks)-1));p.text(x+r*.62*np.cos(a),y+r*.62*np.sin(a),s,'BarlowCondensed-Bold',int(r*.22),p.on(WHITE),'mm')
        a=np.radians(135+270*at);p.draw(lambda d:d.line([(x-r*.16*np.cos(a),y-r*.16*np.sin(a)),(x+r*.8*np.cos(a),y+r*.8*np.sin(a))],fill=255,width=13),p.on((240,50,40)),1.);p.draw(lambda d:d.ellipse((x-r*.1,y-r*.1,x+r*.1,y+r*.1),fill=255),p.on((210,210,214)),1.);p.text(x,y+r*.86,t,'Oswald',int(r*.17),p.on((250,206,40)),'ms',r*.9,wt=600)
    dial(330,2340,230,'HUNGER',('0','1','2','3','4'),.9);dial(2150,2340,230,'GRAVY',('E','','H','','F'),.88);p.text(2290,1880,CREDIT,'CourierPrime-Regular',20,p.on((250,250,240)),'rs')
    wipe(p,690,2110,1790,2430);p.block(690,2110,1790,2430,(240,238,228),10,1.,8)
    p.text(1240,2230,'"This sticker is dangerous','Oswald',100,(22,24,30),'ms',1040,wt=600);p.text(1240,2350,'and inconvenient"','Oswald',100,(22,24,30),'ms',1040,wt=600);p.text(1740,2412,'Ricky Bobby, lap one','Oswald',44,p.on(RED),'rs',700,wt=500)
    # the wheel
    x,y,R=1240,3330,820
    if not low:
        p.draw(lambda d:d.ellipse((x-R+20,y-R+40,x+R+20,y+R+40),outline=255,width=100),(0,0,0),.6,20);n=2*R+20;yy,xx=np.mgrid[0:n,0:n].astype(np.float32)-n/2;d=np.hypot(xx,yy);a=np.arctan2(yy,xx);I=np.ones((n,n,3),np.float32)*np.array((40,40,180),np.float32)*(1.15-.75*((d-(R-46))/52)**2+.08*np.sign(np.sin(a*70)))[...,None];p.place(np.clip(I,0,255),np.clip(52-np.abs(d-(R-52)),0,1)*1.,x,y,0,0)
    else:p.draw(lambda d:(d.ellipse((x-R,y-R,x+R,y+R),outline=255,width=8),d.ellipse((x-R+104,y-R+104,x+R-104,y+R-104),outline=255,width=8)),TONER)
    def patch(cx,cy,w,h,t,c1,c2,r=0,z=90,rr=40):
        def fn(q):
            q.block(0,0,w,h,c1,0,1.,0);q.box(14,14,w-14,h-14,c2,10,rr)
            L=t.split('|')
            for i,s in enumerate(L):q.text(w/2,h/2+(i-(len(L)-1)/2)*z*1.06+z*.36,s,'Bungee',z,q.on(c2),'ms',w-90)
        p.slip(cx,cy,w,h,r,c1,fn,int(cx))
    patch(1240,2910,760,250,"I WANNA|GO SLOW",WHITE,RED,0,92)
    patch(380,2850,560,210,"BIG|NAPKINS",(30,70,160),WHITE,-5,72);patch(2110,2850,560,210,"SECOND|HELPINGS",(24,110,70),(255,236,150),4,70)
    patch(360,3200,540,200,"AUNTIE'S|PICKLES",(250,206,40),(22,24,30),3,68);patch(2130,3200,540,200,"MILD|SALSA",(200,40,40),WHITE,-3,72)
    p.text(1240,3260,'TALLADEGA','Bungee',150,p.on(WHITE),'ms',1100);p.text(1240,3400,'NIGHTS','Bungee',150,p.on((250,206,40)),'ms',1100);p.text(1240,3478,'WITH DINNER','Oswald',66,p.on(WHITE),'ms',800,wt=600)
    return p.out('show-black' if low else 'show')
def front(p,k,c):
    wipe(p,0,0,CW,F)
    if p.low:p.box(4,4,CW-4,F-4,TONER,5)
    else:
        yy,xx=np.mgrid[0:F,0:CW].astype(np.float32);p.draw(lambda d:d.polygon([(470,0),(560,0),(520,F),(430,F)],fill=255),WHITE,1.);p.draw(lambda d:d.polygon([(560,0),(CW,0),(CW,F),(520,F)],fill=255),tuple(int(v*.72) for v in SUIT[k]),1.)
        tone(p,(1+.05*np.sin((xx+yy)*.8)+.13*noise(F,CW,150,k+4)).astype(np.float32))
        for o in(470,560):p.draw(lambda d:[d.line((o-40*y/F-6+(10 if o==560 else 0),y,o-40*(y+14)/F-6+(10 if o==560 else 0),y+14),fill=255,width=4) for y in range(4,F,24)],(40,40,44),.8)
    x,y,r=236,268,196
    def stitch(P,col,w=9):
        """the thick sewn edge of a patch"""
        Q=np.array(P+P[:1],np.float32);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];t=np.arange(0,d[-1],7.5);X,Z=np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1]);a=np.arctan2(np.gradient(Z),np.gradient(X))+np.pi/2+.35;p.draw(lambda D:[D.line((u-w*np.cos(b),v-w*np.sin(b),u+w*np.cos(b),v+w*np.sin(b)),fill=255,width=5) for u,v,b in zip(X,Z,a)],p.on(col),1.)
    if not p.low:p.draw(lambda d:d.ellipse((x-r-4,y-r+4,x+r+18,y+r+24),fill=255),(0,0,0),.5,9)
    p.cut(S(c['st']),crop(c,1),2*r,2*r,x,y,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c.get('g',1.06));stitch(ring(x,y,r,n=120),(250,206,40),12)
    def sew(x0,y0,x1,y1,col,ed,t=None,tc=WHITE,z=40):
        if not p.low:p.draw(lambda d:d.rounded_rectangle((x0+5,y0+8,x1+9,y1+12),24,fill=255),(0,0,0),.5,6)
        wipe(p,x0,y0,x1,y1);p.block(x0,y0,x1,y1,col,20,1.,5)
        if not p.low:shade(p,x0+6,y0+6,x1-6,y1-6,.06);yy=np.arange(int(y1-y0-16));tone(p,(1+.05*np.sin(yy*1.6))[:,None]*np.ones((1,int(x1-x0-16)),np.float32),x0+8,y0+8)
        stitch([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],ed,8)
        if t:p.text((x0+x1)/2,(y0+y1)/2+z*.37,t,'Bungee',z,p.on(tc),'ms',x1-x0-50)
    sew(596,146,1120,300,(250,250,246),(250,206,40));sew(596,42,1120,112,(24,26,32),(250,206,40),c['n'].upper(),(250,206,40),40)
    sew(596,340,842,420,(250,206,40),(200,30,40),'GRAVY',(200,30,40),40);sew(876,340,1120,420,(250,250,246),(30,70,160),'PICKLES',(30,70,160),36);sew(596,452,1120,512,(200,40,40),(250,250,246),'DRIVEN BY DINNER',WHITE,34)
    p.text(430,F-12,SHORT,'CourierPrime-Regular',12,p.on((250,240,230)),'rs')
def back(p,k,c):
    p.block(0,0,CW,F,WHITE,0,1.,0);p.block(0,0,CW,118,(22,24,30),0,1.,5);p.text(60,82,'Crew chief says','Bungee',56,p.on((250,206,40)),'ls',640);p.text(CW-60,80,c['n'],'Oswald',46,p.on(WHITE),'rs',420,wt=600);job(p,c,60,160,1060,57,'BarlowCondensed-Medium',lead=1.22);p.text(60,504,'Team radio only. Tell nobody.','Bungee',38,p.on(RED),'ls',1060)
def card(p,n):
    c1=(RED,BLUE)[n];c2=(BLUE,RED)[n]
    p.text(90,240,'Race caller','Bungee',130,c1,'ls',1480)
    p.text(90,360,'CALL IT LIKE THE LAST LAP','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'Take turns being the race caller. The person on your left does an ordinary thing from the list, very slowly. You commentate for thirty seconds like it is the last lap of the biggest race of the year. The table votes thumbs up or down. Most of the table says up and you score.','BarlowCondensed-Medium',48,1480,INK,1.28)
    L=['Pours a glass of water','Butters a bread roll','Folds a napkin','Picks the last chip','Finds the remote','Stacks two plates']
    for i,t in enumerate(L):p.text(110,880+i*76,'- '+t,'BarlowCondensed-Medium',46,INK,'ls',1440)
    p.text(90,1450,'POINTS','Oswald',38,c1,'ls',900,wt=600)
    for i in range(6):p.box(90+i*240,1490,300+i*240,1600,INK,3,6)
    p.text(90,1790,'FLAGS FOR THE FOOD, OUT OF FIVE','Oswald',36,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(150,150,150),2)
        for q in range(5):flag(p,960+q*120,DISH['y'][i]-6,1.)
    p.text(90,2130,'Fewest points works the pit stop at the sink.','BarlowCondensed-Medium',44,INK,'ls',1480)
def invite(k):
    p=Page(IW,IH,(150,152,154),7840+k,tex='Paper006',amt=1.1);p.CREDIT=SHORT;c=CAST[k];tone(p,(1+.10*noise(IH,IW,3,k+1)+.08*noise(IH,IW,200,k+2)).astype(np.float32))
    for i in range(12):
        for j in(0,1):
            for y0 in(0,IH-180):p.block(i*90,y0+j*90,i*90+90,y0+j*90+90,((24,24,28),(246,246,242))[(i+j)%2],0,1.)
    p.draw(lambda d:d.rectangle((516,1600,584,IH),fill=255),(0,0,0),.4,12);p.block(510,1600,570,IH,(214,216,220),0,1.);tube(p,510,1600,570,IH,.8)
    p.draw(lambda d:d.rounded_rectangle((52,92,1048,1706),30,fill=255),(0,0,0),.55,18);p.block(40,70,1040,1690,(250,204,30),30,1.);p.block(64,94,1016,1666,(24,24,28),18,1.)
    p.text(540,250,'PIT FOR DINNER','Bungee',120,(250,204,30),'ms',880)
    p.photo(S(c['st']),crop(c,820/660,True),820,660,540,660,0,c.get('g',1.06),border=14)
    def row(y,s,h=132):
        p.block(90,y-h+34,990,y+34,(246,246,240),8,1.);p.text(116,y+4,s,'Oswald',46,(200,30,40),'ls',240,wt=700)
    p.block(90,1068,990,1232,(246,246,240),8,1.);p.text(116,1112,'DRIVER','Oswald',38,(200,30,40),'ls',200,wt=700);row(1372,'CREW');row(1512,'GREEN FLAG')
    p.text(540,1624,'Talladega Nights, with dinner','Oswald',60,(246,246,240),'ms',860,wt=600)
    return p
TABLE=(24,30,48);ORDER="corn dogs|crepes|boiled peanuts|chicken pizza tacos|pulled pork|brownies|caramel coffee"
META={'host':'a racing driver from North Carolina','door':('Door sign: live cougar','A big yellow road sign with the cougar riding shotgun beside Ricky. It can smell fear, and the chicken'),'show':("The view from the driver's seat","A race car dashboard with a giant sponsor sticker across the windscreen, so you can barely see the track"),'place':('Race suit place cards','Six race suits covered in sewn patches, with the photo on the biggest one and crew chief orders on the back'),'game':('Race caller','Commentate on someone doing something ordinary like it is the last lap, the table votes, then flags for the food'),'whole':"The Talladega Nights kit laid out flat: a live cougar door sign, the view from the driver's seat, race suit place cards, a race caller game card and a pit board invite",'inside':['A live cougar warning for the door',"The view from the driver's seat",'A race suit and crew orders for each guest','A race caller card for the table',"A pit board for each guest's phone"]}
if __name__=='__main__':run(sys.modules[__name__])
