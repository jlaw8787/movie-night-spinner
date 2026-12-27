"""Run sheet: a typed office memo for the host. What to make early, when to open each envelope, and the game card answers.
python3 runsheet.py writes out/runsheet.png and out/runsheet-black.png. The food and drink lines must become live text."""
import sheet,place,math
from envelopes import *
from skydive import cprint
W0,H0=2480,3508;L,Rr=190,2290;SZ=44
FOOD=dict(first='Shrimp and tacos out. Margaritas poured.',subs='Subs out, two at a time.',sweet='Banana split out.')
EARLY=['Cut everything out. It takes a while. Put something on.','Make up the parachutes, one each. Punch, tape, tie, knot.','Drop one. Better to find out now.','Photos into envelopes A to D. Tape them shut.','Beer mats glued to a cereal box.']
GET=['Scissors, hole punch, glue, sticky tape, cotton, string, skewers,','wrapped lollies, a cereal box, pens, a timer.']
SET=['Surf flyer on the front door.','Window card on the toilet door, green side out.','Name card, beer mat, game card and pen at every seat.','Dockets in the food. Labels on the bottles.','Folder on the table, stills inside. Dares in a pile, face down.','Clear some floor for the parachutes. Waivers handy.','Everyone signs the folder on the way in.']
def cues(f):return[('The masks are on','A','Swap seats. Last one down washes up.'),('Johnny learns to surf','',f['first']),('Pappas wants lunch','B',f['subs']),('Johnny shoots the sky','C','Everyone yells. Warn the neighbours.'),('The crew goes skydiving','','Pause it. Sign waivers. Three jumps each.'),('Johnny, no parachute','D','Arms out. First to drop pours.'),('The big storm','',f['sweet']+' Game cards in.')]
ANS=[('4','Pappas puts in a lunch order'),('6','Johnny jumps with no parachute'),('1','Johnny meets Pappas at the pool'),('3','The raid on the wrong house'),('5','The whole crew goes skydiving'),('2','Tyler drags Johnny out of the surf')]
def memo(colour=True,food=FOOD,live=True):
    """live=False leaves the page under the masthead empty: the site types that part itself, from what is ticked and what is cooking"""
    canvas(W0,H0);yy,xx=np.mgrid[0:H0,0:W0].astype(np.float32)
    if colour:
        P=rd(T+'Paper001/Paper001_2K-JPG_Color.jpg').astype(np.float32);P=1+(P/P.mean()-1)*.5;P=np.tile(P,(4,2,1))[40:40+H0,90:90+W0];C=P*np.array((214,234,241),np.float32)*(1+.010*noise(H0,W0,800,601)+.004*noise(H0,W0,200,602))[...,None]
    else:C=np.full((H0,W0,3),255,np.float32)
    TY=np.zeros((H0,W0),np.float32);im=Image.new('L',(W0,H0),0);d=ImageDraw.Draw(im);n=[0]
    def ty(s,x,y,z=SZ,k=1.12):
        n[0]+=1;w=int(len(s)*z*.61+80);h=int(z*1.7);a=np.clip(typed(w,h,[s],z,610+n[0],x0=30,y0=4)*k,0,1);x=int(x)-30;y=int(y)-4;s_=TY[y:y+h,x:x+w];np.maximum(s_,a[:s_.shape[0],:s_.shape[1]],out=s_)
    def head(k,s,y,note=''):
        d.rectangle((L,y,L+62,y+62),fill=255);d.text((L+31,y+30),str(k),font=osw(46,700),fill=0,anchor='mm');d.text((L+86,y+31),s,font=osw(52,650),fill=255,anchor='lm');d.rectangle((L,y+72,Rr,y+77),fill=255)
        if note:ty(note,Rr-fnt('CourierPrime-Regular',38).getlength(note),y+14,38)
    def ticks(rows,y,st=70):
        for i,s in enumerate(rows):d.rectangle((L+6,y+i*st+8,L+42,y+i*st+44),outline=255,width=4);ty(s,L+76,y+i*st)
        return y+len(rows)*st
    d.text((L-6,330),'RUN SHEET',font=fnt('LeagueGothic',290),fill=255,anchor='ls')
    for i,(a,b) in enumerate((('TO','The host. Nobody else.'),('FROM','The desk near the kettle.'),('RE','Dinner with the Ex-Presidents.'))):
        y=378+i*66;d.text((L,y+2),a,font=osw(36,600),fill=255,anchor='la');ty(b,L+130,y-2)
    if not live:d=ImageDraw.Draw(Image.new('L',(W0,H0)));ty=lambda *a,**k:None
    y=636;head(1,'DO THIS EARLY',y,'The day before, if you can.');y=ticks(EARLY,y+98)+8
    d.text((L+4,y+2),'GET',font=osw(38,650),fill=255,anchor='la')
    for i,s in enumerate(GET):ty(s,L+76+30,y+i*56)
    y+=166;head(2,'BEFORE THEY KNOCK',y);yset=y+98;y=ticks(SET,yset)+44
    head(3,"ONCE THE FILM'S ON",y,'A letter means open that envelope.');y0=y+77;hh=92
    for i,(a,b,c) in enumerate(cues(food)):
        q=y0+i*hh;ty(a,L+6,q+24);ty(c,L+960,q+24);d.rectangle((L,q+hh,Rr,q+hh+2),fill=255)
        if b:d.rectangle((L+740,q+9,L+880,q+hh-7),outline=255,width=4)
    ycue=y0;y=y0+7*hh+26;ty('Any quiet bit: somebody pulls a dare and starts the timer.',L+6,y);y+=112
    head(4,'GAME CARD ANSWERS',y);yans=y+98
    d.text((L+4,yans),'THE SUSPECTS, LEFT TO RIGHT',font=osw(36,600),fill=255,anchor='la');d.text((L+960,yans),'WHAT HAPPENED FIRST, DOWN THE PAGE',font=osw(36,600),fill=255,anchor='la')
    for i,s in enumerate(('Nixon','Carter','Reagan','Johnson')):ty(f'{i+1}. {s}',L+6,yans+64+i*66)
    for i,(a,b) in enumerate(ANS):ty(a,L+966,yans+64+i*66,k=1.5);ty(b,L+1040,yans+64+i*66)
    ty('Most right picks',L+6,yans+350);ty('the next film.',L+6,yans+406)
    print('foot',yans+64+360)
    m=blur(np.asarray(im,np.float32)/255,.9)
    if colour:m*=np.clip(.95+.10*noise(H0,W0,3,603)+.06*noise(H0,W0,170,604),.4,1)
    ink(C,m,(36,34,40) if colour else (30,30,30),.92 if colour else 1.);ink(C,TY,(34,32,40) if colour else (20,20,20),.95 if colour else 1.)
    # which envelope, big enough to read in the dark
    for i,(a,b,c) in enumerate(cues(food)):
        if b and live:place.marker(C,b,L+786,ycue+i*hh+21,300,640+i,rot=(2,0,-2,1,0,-1,0)[i],size=84)
    # a print for company
    I=cprint(71,(.03,.0,1.,.97),740,416,651);I=np.clip(255*(I/255)**.80,0,255);A=np.ones(I.shape[:2],np.float32);cx,cy=1880,328
    if not colour:I=np.repeat(np.clip((I.mean(2,keepdims=True)-46)*1.38,0,255),3,2)
    put(C,I,A,cx,cy,-2.,.38 if colour else 0,5)
    if colour:tape(C,4,cx-10,cy-216,92,210,100);label(C,['Planning.'],cx-345,cy+232,1.4,653,40)
    else:
        a=np.zeros((105,320),np.float32);cv2.rectangle(a,(2,2),(317,102),1.,3);lay(C,np.ones((105,320),np.float32),cx-345,cy+232,1.4,(255,255,255),1.);lay(C,np.maximum(a,typed(320,105,['Planning.'],40,653,x0=42,y0=18)),cx-345,cy+232,1.4,(30,30,30),1.)
    # and three people who had to have a say
    if not live:write_=lambda *a,**k:None
    else:write_=write
    write_(C,'JU','mine was fine. mostly',L+990,98+636+2*70+50,661,.98,rot=.3)
    write_(C,'AP','TWO. EACH.',L+1640,ycue+2*hh+76,662,1.0,rot=1)
    write_(C,'BH','Who approved this.',Rr-620,yset+70,663,1.3,rot=1)
    if colour:
        for f in(1/3,2/3):q=yy-H0*f-2*noise(H0,W0,140,int(670+f*10));C*=(1-.055*np.exp(-((q-6)/7)**2)+.035*np.exp(-((q+6)/7)**2))[...,None]
        q=np.minimum.reduce([xx,yy,W0-xx,H0-yy]);C*=(1-.07*np.exp(-q/70)*np.clip(.7+.4*noise(H0,W0,260,675),.2,1.4))[...,None]
        C+=1.3*np.random.default_rng(9).normal(0,1,(H0,W0,1)).astype(np.float32)
    else:C=np.repeat(C.mean(2,keepdims=True),3,2)
    return Image.fromarray(np.clip(C,0,255).astype(np.uint8)[...,::-1])
if __name__=='__main__':
    for c,n in((True,'runsheet'),(False,'runsheet-black')):memo(c).save(f'out/{n}.png',dpi=(300,300))
