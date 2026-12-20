from PIL import Image,ImageDraw,ImageFont,ImageFilter
import sys,subprocess as sp,math,functools
from math import *
import speaker
from functools import lru_cache
BG='#090A0E'; L='#B0FF39'; W='#F9FAF9'; B='#61C9FF'; G='#AFB6C1'
def cl(t):return max(0,min(1,t))
def ease(t):return (1-cos(pi*cl(t)))*.5
def rect(d,x,y,r):return (x-r,y-r,x+r,y+r)
@lru_cache(None)
def f(sz,m):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf' if m else '/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf',sz)
@lru_cache(None)
def stamp(txt,z,c,mon,maxw):
 while f(z,mon).getlength(txt)>maxw:z-=1
 F=f(z,mon); w=ceil(F.getlength(txt))+14
 s=Image.new('RGBA',(w,2*z));d=ImageDraw.Draw(s);d.text((w/2,z),txt,c,F,anchor='mm')
 return s
def text(x,y,t,z,c=W,mon=False,lim=902,align=0):
 st=stamp(t,z,c,mon,lim)
 im.paste(st,(round(x-st.width*align),round(y-st.height/2)),st)
def bgbase():
 a=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(a)
 for r in range(560,0,-2):
  q=(1-r/560)**1.4;d.ellipse(rect(d,510,878,r),fill=(9+int(17*q),10+int(32*q),14+int(37*q)))
 for x in range(20,1090,42):
  for y in range(190,1620,42):d.ellipse(rect(d,x,y,1),'#293139')
 for j in range(4):
  x=78 if j%2==0 else 960;y=573 if j<2 else 1179;d.line([(x,y+(16 if j<2 else -16)),(x,y),(x+(16 if j%2==0 else -16),y)],'#4B5560',3)
 return a
S=[('Watch it','come apart.','Five layers. One axis.','Built with code.'),
('Ask AI for','five layers.','Use Python and Pillow.','Draw one part per layer.'),
('Isolate','each part.','Keep the background','of each layer transparent.'),
('One diagonal.','Five offsets.','Move each layer along','the same axis at 20°.'),
('Soften','the stops.','Use a cosine curve to','ease in and out.'),
('Play it','in reverse.','Return every layer to','its starting position.'),
('Save this','speaker trick.','Ask AI to render a loop.','6 seconds at 30 fps.')]
T=[('Which gear','spins 2× faster?','Track the colored dots.','Watch one full turn.'),
('Ask AI for','two gears.','Draw two meshing gears','in Python with Pillow.'),
('The big one','has 24 teeth.','Set the pitch radius','to 240 pixels.'),
('The small one','has 12 teeth.','Halve the pitch radius.','Keep the tooth spacing.'),
('Half the teeth.','Twice the speed.','For each degree the big gear','turns, move the small one −2°.'),
('One turn.','Two turns.','Animate a 3-second loop.','Keep the centers fixed.'),
('Save this','gear trick.','Tell AI to mark one tooth','on each gear with a dot.')]
def header(t,words):
 j=int(t/3); u=t-3*j
 a,b,c,e=words[j];text(79,197,'P',65);text(120,197,'T',65,L);text(182,198,'PROMPT THEORY',29,W,True)
 text(946,198,'MOTION LAB    /    '+('01' if words is S else '02'),27,B,True,400,1)
 dy=round(34*(1-ease(u*4)))
 text(77,347+dy,a,111,W);text(77,464+dy,b,115,L)
 d.rounded_rectangle((76,1241,966,1470),29,'#14191F','#333C45',2)
 text(112,1287,('OBSERVE' if j==0 else 'PROMPT   /   0'+str(j))+'   +',27,B,True)
 text(112,1355,c,53,W,False,820);text(112,1414,e,53,W,False,820)
 for i in range(7):
  x=78+i*128;d.rounded_rectangle((x,1518,x+117,1526),4,'#293139')
  length=int(117*cl(t/3-i))
  if length>0:d.rounded_rectangle((x,1518,x+length,1526),4,L)
 text(78,1586,'@getprompttheory',28,G,True)
 text(946,1586,'0%d / 07'%(j+1),28,G,True,330,1)
def builds():
 speaker.build()
 global layers
 layers=[]
 for z,b,off,x,y in speaker.parts:
  p=z.resize((round(z.width/3),round(z.height/3)),Image.Resampling.LANCZOS)
  layers.append((p,b,off,x/3,y/3))
def showS(t):
 j=int(t//3);u=t%3
 q=(1-cos(2*pi*t/3))/2
 if j==0:q=.25+.75*ease(u/1.35)-.3*ease((u-1.5)/1.5)
 if j==1:q=.70+.30*sin(u*pi/3)
 if j==2:q=.7+.25*sin(u*pi/3)
 if j==3:q=.7-.7*ease(u/1.4)+ease((u-1.4)/1.6)
 if j==4:q=1-q
 if j==5:q=1-ease(u/3)
 if j==6:q=ease(u/1.4)-.75*ease((u-1.4)/1.6)
 if j in (3,4):d.line((82,1036,950,720),B,3)
 points=[]
 for i,(o,b,off,x,y) in enumerate(layers):
  v=b+off*q;cx=515+v*cos(radians(20));cy=874-v*sin(radians(20))+9*sin(2*pi*t/3)
  lift=0
  if j in (1,2):
   per=(u*5/3)-i
   lift=58*sin(pi*cl(per))**2
   if 0<per<1:
    tx=['HOUSING','LIGHT RING','MAGNET','DRIVER','GRILLE'][i]
    text(118,613,'0%d    %s'%(i+1,tx),29,L,True)
  im.paste(o,(round(cx+x),round(cy+y-lift)),o)
 if j in (3,4,5):
  text(112,615,['AXIS   +20°','EASE   IN / OUT','REVERSE'][j-3],26,B,True)
  d.line((431,1142,879,1142),'#444D5D',3);d.ellipse(rect(d,431+448*q,1142,10),L)
def render(kind):
 global im,d
 if kind=='Speaker':builds()
 else:buildg()
 b=bgbase()
 p=sp.Popen(('ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -threads 2 -pix_fmt yuv420p -c:v libx264 -crf 17 -preset ultrafast -movflags +faststart '+kind+'.mp4').split(),stdin=sp.PIPE)
 for n in range(630):
  im=b.copy();d=ImageDraw.Draw(im);t=n/30
  if kind=='Speaker':showS(t);header(t,S)
  else:showG(t);header(t,T)
  if n%45==10:im.resize((189,336)).save('%s%03d.png'%(kind,n))
  p.stdin.write(im.tobytes())
 p.stdin.close();assert p.wait()==0
if sys.argv[1]=='Speaker':render('Speaker')
def buildg():
 global bases
 bases=[]
 for n,r,col in [(24,240,L),(12,120,B)]:
  s=r+32; z=Image.new('RGBA',(2*s,2*s));g=ImageDraw.Draw(z)
  def point(a,R):return s+R*cos(a),s+R*sin(a)
  def tooth(off,c):
   points=[]
   for k in range(n):
    for da,dr in [(-.4,-20),(-.30,-14),(-.26,0),(-.15,17),(-.11,19),(.11,19),(.15,17),(.26,0),(.30,-14),(.4,-20)]:points.append(point((k+da)*2*pi/n,r+dr+off))
   g.polygon(points,c)
  tooth(0,'#E2E3E6');tooth(-2,'#8795A1');tooth(-7,'#4E5B69')
  for rad,c in [(r-23,'#121820'),(r-26,'#818D9D'),(r-28,'#333E49'),(r-38,'#1D2530'),(r-41,'#495663'),(r-43,'#121821')]:
   g.ellipse(rect(g,s,s,rad),c)
  for k in range(6):
   a=pi*k/3
   g.line((s,s,*point(a,r-41)),'#384453',int(r*.21))
   g.line((s,s,*point(a,r-41)),'#515D69',int(r*.17))
   g.line((s,s,*point(a,r-41)),'#26313D',int(r*.095))
  for ratio,c in [(.32,'#131B24'),(.30,'#85929F'),(.28,'#27333F'),(.23,col),(.21,'#0A0C10'),(.17,'#394654')]:g.ellipse(rect(g,s,s,r*ratio),c)
  for k in range(n):
   g.ellipse(rect(g,*point((k+.5)*pi*2/n,r-32),3),'#A5B3BB')
  g.ellipse(rect(g,*point(0,r-5),17),'#101C23');g.ellipse(rect(g,*point(0,r-5),13),col)
  bases.append(z)
@lru_cache(135)
def gear(k,n):return bases[k].rotate(30-4*n if k==0 else -165+8*n,Image.Resampling.BILINEAR)
def showG(t):
 j=int(t/3);n=round(t*30)%90;u=t%3
 for k,(x,y,r,col) in enumerate([(338,925,240,L),(650,745,120,B)]):
  v=gear(k,n if k==0 else n%45)
  im.paste(v,(x-v.width//2,y-v.height//2),v)
  if j==k+2:d.arc(rect(d,x,y,r+29),-90,-90+360*ease(u/2.6),col,5)
  for radius,c in [(r*.21,'#181C22'),(r*.17,'#080D14')]:d.ellipse(rect(d,x,y,radius),c)
  txt=['A','B'][k] if j<2 or j==2 and k==1 else (['24','12'][k] if j<4 else ['1×','2×'][k])
  text(x,y,txt,round(r*.20),col,False,140,.5)
 text(105,619,['A    OR    B?','CENTERS   360 px','TEETH     24','TEETH     12','RATIO     2 / 1','COUNT THE TURNS','LOOP     03s'][j],26,W,True)
 for k in range(2):
  y=1005+k*86;col=[L,B][k];speed=(k+1)*u/3;fraction=speed%1
  text(685,y,'AB'[k],32,col,True)
  d.line((732,y,917,y),'#394653',6)
  d.line((732,y,732+fraction*185,y),col,6)
  d.ellipse(rect(d,732+fraction*185,y,7),col)
if sys.argv[1]=='Gears':render('Gears')
