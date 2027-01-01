"""Scarface (1983). Tony Montana arrives in Miami from Cuba in 1980, starts at a sandwich stand with his friend Manny, and climbs too high, too fast.
Showpiece: the globe over Tony's fountain, all lit up, with his notes to the decorator. Door: the sunset wall. Place: tiger stripe car seats. Game: coat check, a memory game. Invite: the blimp with a message on it."""
import sys;sys.path.insert(0,'.')
from kit import *
SRC="Scarface (1983)";KEY='scarface-1983';PRE='sf'
STILLS={
 'tony':(0,),
 'elvira':(15,),
 'manny':(33,),
 'gina':(45,),
 'frank':(14,),
 'blimp':(31,),
 'pool':(10,),
 'suit':(24,)
}
CREDIT="Scarface (1983), Universal Pictures. Still via TMDB.";SHORT='Scarface (1983). Still via TMDB.'
INK=(20,18,20);GOLD=(212,170,80);DGOLD=(150,110,40);BLK=(18,16,18);PINK=(238,110,150);TEAL=(30,150,150);CREAM=(248,240,222);YEL=(246,214,60);RED=(190,40,36)
S=lambda i:f'sf-{i}'
CAST=[dict(n='Tony Montana',st='tony',f=(.455,.34,.62),g=1.12,job='You want the biggest of everything. Ask for the largest plate, the tallest glass and the best chair, and be gracious when you do not get them.'),
 dict(n='Elvira Hancock',st='elvira',f=(.49,.46,.84),g=1.08,job='You are bored by everything, beautifully. Sigh at the first course, then quietly ask for seconds when nobody is looking.'),
 dict(n='Manny Ribera',st='manny',f=(.735,.34,.62),g=1.1,job='You are the charmer. Pay one compliment to every person at the table before the main course comes out.'),
 dict(n='Gina Montana',st='gina',f=(.235,.46,.84),fi=(.2,.47,.66),g=1.25,job='You have a big brother who worries too much. Every time someone fusses over you, roll your eyes and do it anyway.'),
 dict(n='Frank Lopez',st='frank',f=(.905,.34,.46),g=1.2,job='You are the old boss in the white suit. Give one piece of advice about patience, then refuse to wait for dessert.'),
 dict(n='The Blimp',st='blimp',f=(.47,.44,.88),g=1.05,job='You float over everything with a message. Once tonight, quietly write a kind note on a napkin and leave it at someone\'s place.')]
stock=lambda k:CREAM
NAME=dict(x=810,y=270,w=520,s=126,a='m')
GSTOCK=[CREAM,(244,240,232)]
DISH=dict(x=110,y=(1880,1970),w=790,s=40)
FIELDS=dict(guest=dict(x=540,y=1438,w=760,s=116,f='felt',rot=-1,col=[255,214,236],a='m'),host=dict(x=330,y=1560,w=600,s=84,col=[250,240,220]),day=dict(x=330,y=1676,w=340,s=84,col=[250,240,220]),time=dict(x=720,y=1676,w=210,s=84,col=[250,240,220]))
def palm(p,x,y,s=1.,col=TEAL):
    """a palm tree, for scores"""
    p.draw(lambda d:d.line([(x,y+40*s),(x+6*s,y),(x+2*s,y-30*s)],fill=255,width=int(8*s)),p.on((120,80,40),TONER),1.)
    for a in(-150,-110,-70,-30,10):
        e=np.radians(a);p.draw(lambda d,e=e:d.line([(x+2*s,y-30*s),(x+2*s+44*s*np.cos(e),y-30*s+30*s*np.sin(e)+14*s)],fill=255,width=int(9*s)),p.on(col,TONER),1.)
def palmtree(p,x,y,h,lean=0,col=(20,8,16),seed=1,size=1.):
    """a tall palm, only its shape"""
    r=np.random.default_rng(seed);T=curve([(x,y),(x+lean*.3,y-h*.5),(x+lean,y-h)],12);w=h*.024
    def go(d):
        for i in range(len(T)-1):z=w*(1.3-.6*i/len(T));d.line([T[i],T[i+1]],fill=255,width=max(4,int(z)));d.ellipse((T[i][0]-z/2,T[i][1]-z/2,T[i][0]+z/2,T[i][1]+z/2),fill=255)
        X,Y=T[-1]
        for a in(-172,-148,-120,-92,-62,-34,-8,16,196):
            a=np.radians(a+r.uniform(-7,7));L=h*.3*size*r.uniform(.85,1.1);Q=[(X+L*t*np.cos(a),Y+L*t*np.sin(a)+L*.62*t*t) for t in np.linspace(0,1,30)]
            for i in range(1,30):
                u,v=Q[i];g=np.arctan2(Q[i][1]-Q[i-1][1],Q[i][0]-Q[i-1][0]);l=L*.27*(1-.55*abs(i/29-.4))
                for s in(-1,1):e=g+s*.95;d.line([(u,v),(u+l*np.cos(e),v+l*np.sin(e)+l*.25)],fill=255,width=max(3,int(h*.0042)))
            d.line(Q,fill=255,width=max(4,int(h*.011)))
    p.draw(go,p.on(col,TONER),1. if not p.low else .28,1.2)
def globe(p,cx,cy,R,lon0=-62,lat0=12):
    """the world, turned to Miami, with real coastlines"""
    L=json.load(open(os.path.join(os.path.dirname(os.path.realpath(__file__)),'extra','land.json')));a0,b0=np.radians(lon0),np.radians(lat0)
    def pr(P):
        q=np.radians(np.array(P,np.float32));l,b=q[:,0]-a0,q[:,1];c=np.sin(b0)*np.sin(b)+np.cos(b0)*np.cos(b)*np.cos(l);x=np.cos(b)*np.sin(l);y=np.cos(b0)*np.sin(b)-np.sin(b0)*np.cos(b)*np.cos(l);z=c<0;n=np.hypot(x,y)+1e-6;x=np.where(z,x/n,x);y=np.where(z,y/n,y);return [(cx+R*u,cy-R*v) for u,v in zip(x,y)],z
    if not p.low:
        p.draw(lambda d:d.ellipse((cx-R-30,cy-R-30,cx+R+30,cy+R+30),fill=255),(255,70,170),.55,110);n=2*R+4;yy,xx=(np.mgrid[0:n,0:n].astype(np.float32)-R)/R;d=np.hypot(xx,yy);A=np.clip((1-d)*R/1.5,0,1);S_=np.clip(.34+.8*np.clip(1-np.hypot(xx+.35,yy+.42)/1.5,0,1)**1.2,0,1.2)[...,None];I=S_*np.array((120,64,30),np.float32)+np.clip(d-.8,0,1)[...,None]*3*np.array((120,40,150),np.float32);p.place(np.clip(I,0,255),A,cx,cy,0,0)
    G=[]
    for g in range(-180,180,20):G.append([(g,b) for b in range(-88,89,4)])
    for g in range(-60,61,20):G.append([(a,g) for a in range(-180,181,4)])
    for g in G:
        P,z=pr(g);p.draw(lambda d:[d.line([P[i],P[i+1]],fill=255,width=4) for i in range(len(P)-1) if not z[i] and not z[i+1]],p.on((110,170,210),(150,150,150)),.5)
    im=Image.new('L',(p.W,p.H),0);d=ImageDraw.Draw(im);E=[]
    for s in L:
        P,z=pr(s)
        if z.all():continue
        d.polygon(P,fill=255);E.append((P,z))
    m=np.asarray(im,np.float32)/255;yy,xx=np.mgrid[0:p.H,0:p.W].astype(np.float32);ins=np.clip((R-np.hypot(xx-cx,yy-cy))/2,0,1);m=m*ins
    if not p.low:
        t=np.clip(1.25-np.hypot((xx-cx)/R+.35,(yy-cy)/R+.42)*.62,.35,1.2)[...,None];C=np.array((64,170,226),np.float32)*t*(1+.05*noise(p.H,p.W,7,4))[...,None];k=blur(m,1.3)[...,None];p.C[:]=p.C*(1-k)+C*k
    for P,z in E:p.draw(lambda d:[d.line([P[i],P[i+1]],fill=255,width=6) for i in range(len(P)-1) if not(z[i] and z[i+1])],p.on((255,240,180)),.95)
    p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=10),p.on((255,206,110)))
def tiger(p,seed=1,base=((250,176,60),(236,120,30))):
    """tiger stripes, for car seats"""
    if p.low:return
    h,w=p.H,p.W;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);b=np.clip(.5+.3*noise(h,w,200,seed),0,1)[...,None];I=np.array(base[0][::-1],np.float32)*(1-b)+np.array(base[1][::-1],np.float32)*b
    v=np.sin((yy+46*noise(h,w,110,seed+1)+18*noise(h,w,46,seed+2)+.14*xx)/22.)+.52*noise(h,w,84,seed+3)-.66;m=blur((v>0).astype(np.float32),1.6)[...,None];I=I*(1-m)+m*np.array((20,16,22),np.float32);I*=(1+.05*streak(h,w,seed,3,14,False)+.03*noise(h,w,2.4,seed))[...,None];p.C[:]=np.clip(I,0,255)
def door(low):
    p=Page(2480,3508,(250,250,250) if low else (240,110,40),901,low,tex='Paper001',amt=.25);p.CREDIT=CREDIT
    grad(p,0,0,2480,3508,((0,(66,16,70)),(.16,(170,30,70)),(.36,(240,90,40)),(.5,(252,170,60)),(.6,(250,120,50)),(.64,(150,34,60)),(1,(34,8,40))))
    cx,cy,R=1240,1560,720
    if not low:
        p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255),(255,210,90),.5,90)
        im=Image.new('L',(2480,3508),0);d=ImageDraw.Draw(im);d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255)
        for i in range(8):y=cy+90+i*84;d.rectangle((0,y,2480,y+14+i*7),fill=0)
        d.rectangle((0,2150,2480,3508),fill=0);p.paint(blur(np.asarray(im,np.float32)/255,1.4),(255,226,120),1.);r=np.random.default_rng(5)
        for i in range(70):y=2170+1200*(i/70)**1.3;w=(620-i*5)*r.uniform(.3,1);x=cx+r.uniform(-120,120);p.draw(lambda d:d.line((x-w,y,x+w,y),fill=255,width=int(4+i*.14)),(255,176,80),.6*(1-i/80),2)
    else:p.draw(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=255,width=7),TONER)
    for a in((70,3060,2060,90,2,.72),(330,3090,1380,-110,5,.8),(2420,3060,1940,-90,7,.76),(2170,3090,1260,110,9,.84)):palmtree(p,a[0],2950 if low else a[1],a[2],a[3],(22,6,20),a[4],a[5])
    wipe(p,470,1020,2010,1900);p.photo(S('pool'),(.0,.0,1.,1.),1420,800,1240,1460,0,1.08,border=40)
    neon(p,1240,600,'SAY HELLO','TiltNeon',430,(255,60,160),'ms',1900);neon(p,1240,850,'TO DINNER','TiltNeon',230,(60,226,230),'ms',1300)
    if not low:p.C[2980:]=p.C[2980:]*.25+np.array((26,6,20),np.float32)*.75
    p.text(1240,2520,'It is bigger than you were told','BarlowCondensed-Bold',150,p.on((255,244,220)),'ms',1400);p.text(1240,2690,'Shoes, shirt and attitude','BarlowCondensed-Medium',130,p.on((255,244,220)),'ms',1500);p.text(1240,2840,'required','BarlowCondensed-Medium',130,p.on((255,244,220)),'ms',1500)
    p.text(1240,3220,'SCARFACE TONIGHT','Limelight',210,p.on((255,214,110)),'ms',2100);p.text(1240,3370,'WITH DINNER','Limelight',130,p.on((255,140,190)),'ms',1700)
    return p.out('door-black' if low else 'door')
BOARD=[('MEDIANOCHE','2.25'),('CUBANO','2.50'),('CROQUETAS','.35'),('TOSTONES','.90'),('PASTELITO','.40'),('BATIDO','1.25'),('CAFE','.30'),('FLAN','.75')]
def show(low):
    p=Page(2480,3508,(250,250,250) if low else (22,14,40),903,low,tex='Paper001',amt=.3);p.CREDIT=CREDIT
    grad(p,0,0,2480,3508,((0,(14,10,34)),(.5,(56,18,74)),(.78,(120,30,90)),(1,(30,10,40))))
    for a in() if low else((120,2700,1900,60,3,1.),(2390,2700,2050,-80,8,1.)):palmtree(p,*a[:4],(14,6,22),a[4],a[5])
    cx,cy,R=1240,1010,800
    # steps and the base, then the world on top
    for w,y0,y1 in((340,1760,2080),(760,2040,2200),(1240,2180,2330)):
        wipe(p,cx-w,y0,cx+w,y1);p.block(cx-w,y0,cx+w,y1,(214,196,206),16,1.,8);shade(p,cx-w,y0,cx+w,y1,.4);tube(p,cx-w,y0,cx+w,y1,.5)
        if not low:p.draw(lambda d:d.rectangle((cx-w,y0,cx+w,y0+14),fill=255),(255,170,214),.8,4)
    globe(p,cx,cy,R)
    # the ring of words
    wd='THE WORLD IS YOURS'
    if low:wipe(p,250,930,2230,1190)
    rb=[(x,1010+110*(1-((x-1240)/1010)**2)) for x in np.linspace(230,2250,60)];band=[(x,y-118) for x,y in rb]+[(x,y+92) for x,y in rb[::-1]];clear(p,band);poly(p,band,(26,8,30),.86 if not low else 1.,7)
    for o in(-118,92):Q=[(x,y+o) for x,y in rb];path(p,Q,p.on((255,206,110)),12)
    sz=196;W=width(wd,'TiltNeon',sz)
    while W>1860:sz-=4;W=width(wd,'TiltNeon',sz)
    x=1240-W/2
    for ch in wd:
        w=width(ch,'TiltNeon',sz);u=x+w/2;t=(u-1240)/1010;y=1010+110*(1-t*t)+sz*.35-12
        if ch!=' ':neon(p,u,y,ch,'TiltNeon',sz,(255,60,160),'ms',rot=np.degrees(np.arctan(2*110*t/1010)),glow=.8)
        x+=w
    # water at the foot of it
    if not low:
        r=np.random.default_rng(3)
        for i in range(60):y=2340+i*3.2;w=r.uniform(60,330);x=r.uniform(100,2380);p.draw(lambda d:d.line((x-w,y,x+w,y),fill=255,width=4),(255,120,200) if i%3 else (120,220,240),.45,2.4)
    p.photo(S('suit'),face((.5,.5,1.),1.2),860,716,590,2890,-2.4,1.06,border=30,tapes=((-.9,-.96,34),(.9,-.96,-34)))
    def dec(q):
        P=(196,30,110);q.text(70,118,'FOR THE DECORATOR. FROM TONY','BarlowCondensed-Bold',78,INK,'ls',1080);q.lines([(70,146,1150,146)],q.on(GOLD),8)
        for i,(a,b) in enumerate((('The globe','bigger'),('The neon','PINK. more pink'),('The bath','middle of the room'),('The tiger','yes, a real one'),('The bill','send it to Frank'))):y=250+i*112;q.text(70,y,a,'BarlowCondensed-Bold',80,INK,'ls',380);q.hand(470,y,b,'GochiHand',104,P if i==1 else BIRO,-.6,4+i,690)
        q.lines([(70,752,1150,752)],q.on(GOLD),5);q.hand(610,850,'"The world, chico,','PermanentMarker',86,INK,0,3,1060,'m');q.hand(610,950,'and everything in it."','PermanentMarker',86,INK,0,4,1060,'m')
    p.slip(1710,2880,1220,1000,1.4,(252,244,226),dec,905)
    p.text(590,3420,'Scarface, with dinner','Limelight',88,p.on((255,214,110)),'ms',900)
    return p.out('show-black' if low else 'show')
def note(q):
    q.hand(60,140,'Tonight:',font='GochiHand',size=96,col=BIRO,seed=1)
    for i,t in enumerate(('two cubanos','extra pickles','one flan, to share','do not burn the bread')):q.hand(80,280+i*110,t,font='GochiHand',size=80,col=BIRO,seed=3+i,w=640)
def front(p,k,c):
    tiger(p,80+k*5)
    for y in(20,F-20):p.lines([(x,y,x+20,y) for x in range(20,CW-20,36)],p.on((255,236,190)),5)
    cx,cy=262,F//2;wipe(p,cx-206,cy-206,cx+206,cy+206)
    if not p.low:p.draw(lambda d:d.ellipse((cx-210,cy-198,cx+222,cy+226),fill=255),(20,6,0),.6,12)
    for r,q in((208,(150,106,34)),(200,(250,214,120)),(186,(190,140,54))):
        if p.low:p.draw(lambda d,r=r:d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=255,width=5),TONER)
        else:p.draw(lambda d,r=r:d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255),q,1.)
    p.cut(S(c['st']),crop(c,1.),350,350,cx,cy,lambda d,w,h:d.ellipse((0,0,w,h),fill=255),0,c['g'])
    if not p.low:p.draw(lambda d:d.rounded_rectangle((522,116,1120,460),34,fill=255),(20,6,0),.6,12)
    wipe(p,510,100,1110,446);p.block(510,100,1110,446,(250,246,238),34,1.,7);puff(p,[(510,100),(1110,100),(1110,446),(510,446)],.12,.02,k+4)
    p.lines([(x,122,x+16,122) for x in range(540,1080,28)]+[(x,424,x+16,424) for x in range(540,1080,28)],p.on((200,40,110)),5)
    p.text(810,392,c['n'].upper(),'Limelight',64,p.on((200,30,100)),'ms',530);p.lines([(600,316,1020,316)],p.on((196,150,70)),4)
    p.text(CW-50,F-26,SHORT,'CourierPrime-Regular',13,p.on((20,14,16)),'rs') if p.low else p.text(1100,440,SHORT,'CourierPrime-Regular',12,(120,110,110),'rs')
def back(p,k,c):
    if not p.low:p.block(0,0,CW,120,(200,30,100),0)
    p.text(60,84,'Between you and the boss','Limelight',54,p.on((255,230,170),TONER),'ls',760);p.text(CW-60,86,c['n'],'BarlowCondensed-Bold',42,p.on((255,240,230),TONER),'rs',340)
    job(p,c,60,215,1060,50,'BarlowCondensed-Medium',INK);p.text(60,505,'Keep it quiet. Keep it classy','BarlowCondensed-Bold',38,p.on((200,30,100),TONER),'ls',1060)
COATS=['a white suit jacket','a pink feather boa','a gold watch','a tiger print scarf','a straw hat','sunglasses with gold arms','a red silk shirt','a satin handbag','a pair of loafers','a cigar case','a fur stole','a palm tree umbrella']
def card(p,n):
    c1=(RED,TEAL)[n];c2=(TEAL,RED)[n]
    p.text(90,250,'Coat check','PlayfairSC-Black',170,c1,'ls',1300)
    p.text(90,370,'A MEMORY GAME. FOR TWO, OR FOR TEAMS','Oswald',42,INK,'ls',1480,wt=600)
    p.para(90,440,'You get one minute to learn the tickets. Then fold the card back along the line. Your partner reads out ticket numbers in any order and you name what was checked. A point for each. Swap over. Most points picks the film.','BarlowCondensed-Medium',46,1480,INK,1.28)
    for i,t in enumerate(COATS):
        x=110+(i%2)*740;y=760+(i//2)*150
        if not p.low:p.block(x,y,x+180,y+110,c1,8)
        p.box(x,y,x+180,y+110,INK,3,8);p.text(x+90,y+82,str((7,23,41,12,88,35,64,19,50,9,77,30)[i]),'Bungee',64,p.on(CREAM,TONER),'ms')
        p.text(x+210,y+75,t,'BarlowCondensed-Medium',44,INK,'ls',500)
    p.lines([(x,1700,x+20,1700) for x in range(90,1570,40)],(140,140,140),3);p.text(1570,1680,'FOLD BACK HERE','Oswald',30,(140,140,140),'rs',600,wt=600)
    p.text(90,1800,'PALM TREES FOR THE FOOD, OUT OF FIVE','Oswald',38,c2,'ls',1480,wt=600)
    for i in(0,1):
        p.lines([(110,DISH['y'][i]+14,905,DISH['y'][i]+14)],(160,160,150),2)
        for q in range(5):palm(p,960+q*130,DISH['y'][i]-6,1.,c2)
    p.text(90,2120,'Score:  YOU _____   THEM _____','Oswald',56,INK,'ls',1480,wt=500)
IST=['tony','elvira','manny','gina','frank','blimp'];ICR=[(0.1,0,0.9,0.8),(0.1,0,1,0.9),(0.45,0.05,1,0.6),(0,0.1,0.6,0.7),(0.5,0.15,1,0.65),(0,0,1,1)];IG=[1.1,1.05,1.1,1.1,1.15,1.0]
def invite(k):
    p=Page(IW,IH,(24,50,170),940+k,tex='Paper001',amt=.25);p.CREDIT=SHORT;st=CAST[k]
    grad(p,0,0,IW,IH,((0,(20,40,190)),(.4,(70,40,170)),(.68,(220,60,140)),(.8,(250,130,90)),(1,(40,10,60))))
    # the blimp
    cx,cy=520,250;B=ring(cx,cy,450,190);T=[[(890,210),(1040,90),(1050,170),(960,240)],[(890,290),(1040,410),(1050,330),(960,260)],[(900,238),(1060,232),(1060,268),(900,262)]];p.draw(lambda d:[d.polygon([(x+10,y+22) for x,y in B],fill=255)]+[d.polygon([(x+10,y+22) for x,y in t],fill=255) for t in T],(10,10,50),.5,16)
    for t in T:poly(p,t,(22,20,40),1.,0)
    poly(p,B,(16,14,30),1.,0);shade(p,70,60,970,440,.0);p.draw(lambda d:d.arc((cx-430,cy-176,cx+430,cy+176),200,330,fill=255,width=10),(90,90,170),.8,6);p.block(420,432,620,484,(22,20,40),20,1.)
    for y,t,s in((232,'DINNER',104),(346,'IS YOURS...',80)):
        q=shrink(t,'PressStart',s,720);im=Image.new('L',(IW,IH),0);ImageDraw.Draw(im).text((cx,y),t,font=ft('PressStart',q),fill=255,anchor='ms');m=np.asarray(im,np.float32)/255;p.paint(blur(m,12)*.8,(255,90,190),1.,0,0,False);p.paint(m,(255,206,236),1.,0,0,False)
    palmtree(p,30,1800,1230,-10,(20,6,26),k+3,.8);palmtree(p,1052,1800,1130,14,(20,6,26),k+9,.8)
    p.draw(lambda d:d.rounded_rectangle((110,540,990,1208),16,fill=255),(20,0,40),.5,18);p.block(100,520,980,1190,(250,246,238),16,1.);p.bleed(S(st['st']),crop(st,836/626,True),122,542,836,626,st['g'])
    p.block(90,1222,990,1860,(24,8,34),24,1.);p.box(90,1222,990,1860,(255,206,110),6,24)
    p.text(540,1304,'SCARFACE, WITH DINNER','Limelight',58,(255,214,110),'ms',820);p.lines([(160,1466,920,1466)],(255,120,190),4)
    for y,s in((1560,'HOST'),(1676,'WHEN')):p.text(140,y,s,'BarlowCondensed-Bold',54,(120,230,234),'ls',180);p.lines([(320,y+18,940,y+18)],(255,120,190),4)
    p.text(540,1786,'The good chair is for '+the(st['n']),'BarlowCondensed-Bold',56,(255,240,230),'ms',820)
    return p
TABLE=(30,26,30);ORDER="medianoche|croquetas|ropa|surf|tostones|pastelitos|mojito"
META={'host':'the one with the biggest chair','door':('Door sign: say hello to dinner','The sunset wall with black palm trees and pink neon: say hello to dinner, it is bigger than you were told. Scarface tonight.'),'show':("The globe over Tony's fountain","A lit up globe with The World Is Yours in pink neon, and Tony's notes for the decorator: bigger, more pink, and a real tiger"),'place':('Tiger stripe place cards','Six scraps of tiger stripe car seat with the photo in a gold ring, a white leather name tag and a word from the boss on the back'),'game':('Coat check','A memory game: learn twelve coat check tickets in a minute, fold the card, then remember them, then palm trees for the food'),'whole':"The Scarface kit laid out flat: a sunset door sign, the globe over Tony's fountain, tiger stripe place cards, a coat check game card and a blimp invite",'inside':['A say hello to dinner sign for the door',"The globe over Tony's fountain",'A tiger stripe card and a secret job for each guest','A coat check card for every two guests','A blimp with a message for each guest\'s phone']}
if __name__=='__main__':run(sys.modules[__name__])
