"""Exploded speaker illustration. Python 3.9+, Pillow 10+, FFmpeg with libx264.
Run python speaker.py to create speaker.mp4 in the current directory.
The thicknesses and air gaps below are projected dimensions in screen pixels.
"""
from math import sin,cos,pi,sqrt,exp
from PIL import Image,ImageDraw,ImageFilter
import subprocess,sys

S=3
W,H=900,620
FPS,SECONDS=30,6
RATIO=.58
ANGLE=20*pi/180
LIME=(187,255,54)
BG=(9,11,14)
parts=[]
def clamp(t):return min(1,max(0,t))
def mix(a,b,t):return tuple(round(u+(v-u)*clamp(t)) for u,v in zip(a,b))
def metal(v):return (min(255,int(v*.94)),min(255,int(v*.99)),min(255,int(v*1.08)))
def begin():
 global tile,p
 tile=Image.new('RGBA',(420*S,400*S));p=ImageDraw.Draw(tile)
def rect(x,y,w,h):
 return tuple(round(a*S) for a in (x+140-w,y+200-h,x+140+w,y+200+h))
def disk(x,r,c):p.ellipse(rect(x,0,r*RATIO,r),fill=c)
def face(x,r,shader):
 for j in range(round(r*S),0,-1):disk(x,j/S,shader(j/(r*S)))
def tube(x,length,r,base=1,glow=False):
 for i in range(-int(r*S),int(r*S)+1):
  t=i/(S*r);left=x-RATIO*r*sqrt(max(0,1-t*t))
  light=35-20*t+84*exp(-((t+.76)/.21)**2)+34*exp(-((t+.47)/.36)**2)+54*exp(-((t-.94)/.056)**2)+64*exp(-((t+.99)/.026)**2)
  c=metal(light*base) if not glow else mix((120,189,16),(231,255,160),light/165)
  p.line((round((left+140)*S),200*S+i,round((left+140+length)*S),200*S+i),fill=c)
 disk(x+length,r,metal(34*base) if not glow else LIME)
def finish(start,gap):
 # Rotate each projected part once so the animation needs only translations.
 rot=tile.rotate(20,Image.Resampling.BICUBIC,center=(140*S,200*S))
 box=rot.getbbox()
 parts.append((rot.crop(box),start,gap,box[0]-140*S,box[1]-200*S))
def build():
 begin()
 tube(0,10,159,.54);tube(8,5,164,1.15);tube(12,6,169,.94)
 tube(18,94,171,.86)
 for i in range(27,51,4):
  for j in range(-170*S,170*S):
   left=i-RATIO*sqrt(171**2-(j/S)**2)
   p.line((round((left+140)*S),200*S+j,round((left+141.65)*S),200*S+j),fill=metal(24))
 tube(111,2,171,1.5);tube(113,3,170,.37)
 tube(116,5,169,.9);tube(121,2,166,1.6)
 disk(123,158,metal(17));disk(123,149,metal(52));disk(123,146,metal(14))
 for a in range(12):
  y=140*sin(a*pi/6);x=123+140*RATIO*cos(a*pi/6)
  p.ellipse(rect(x,y,2.7,4.6),fill=metal(115));p.ellipse(rect(x,y,1.4,2.7),fill=metal(19))
 finish(-127,-205)
 begin()
 tube(0,4,164,.55);tube(4,9,168,glow=True);tube(13,2,167,1.25);tube(15,33,162,.72)
 disk(48,164,LIME);disk(48,150,metal(29));disk(48,147,metal(107));disk(48,144,metal(15))
 # Cut the washer through so the housing stays visible.
 disk(48,142,(0,0,0,0))
 finish(-4,-112)
 begin()
 tube(-12,12,89,.52);tube(0,3,109,1.4);tube(3,24,111,.61)
 tube(27,4,110,1.3);tube(31,4,106,.72)
 disk(35,95,metal(16));tube(35,8,76,1.2);disk(43,62,metal(10))
 for j in range(8):tube(42+2*j,1.9,55,glow=j%2==0,base=.5)
 finish(11,-18)
 begin()
 for j in range(22):tube(j-21,2,100+j*2,.54+j%2*.08)
 tube(0,9,161,.56);tube(9,4,168,1.4);tube(13,16,169,.88);tube(29,2,168,1.7)
 disk(31,163,metal(26));disk(31,159,LIME);disk(31,156,metal(15))
 face(31,153,lambda u:metal(19+48*exp(-((u-.937)/.035)**2)))
 face(31,130,lambda u:metal(29+54*u**2+3*sin(150*u)))
 disk(31,60,metal(13));disk(31,55,metal(98))
 face(31,53,lambda u:metal(30+83*(1-u*u)**3))
 finish(60,86)
 begin()
 tube(0,4,166,.5);tube(4,3,170,1.25);tube(7,16,171,.77);tube(23,2,171,1.8)
 tube(25,4,169,1.3);tube(29,2,166,.84)
 disk(31,163,metal(15));disk(31,160,metal(147));disk(31,158,metal(65))
 for i in range(-155*S,155*S+1):
  t=i/(155*S);d=155*RATIO*sqrt(max(0,1-t*t))
  p.line((round((171-d)*S),200*S+i,round((171+d)*S),200*S+i),fill=metal(65-35*t+13*exp(-((t+.65)/.35)**2)))
 for ring in range(3,21):
  rad=ring*7.45;n=6*ring
  for j in range(n):
   a=2*pi*(j+.5*(ring%2))/n;x=31+rad*RATIO*cos(a);y=rad*sin(a)
   p.ellipse(rect(x,y+.65,1.64,2.85),fill=metal(100-48*y/155))
   p.ellipse(rect(x,y,1.62,2.8),fill=(6,8,11))
 disk(31,18,metal(21));disk(31,14,LIME);disk(31,11,metal(22))
 finish(91,205)
def ease(t):
 t=clamp(t);return t*t*t*(t*(t*6-15)+10)
def frame(t):
 im=Image.new('RGB',(W*S,H*S),BG)
 glow=Image.new('L',(W,H));brush=ImageDraw.Draw(glow)
 poses=[]
 for j,(obj,base,offset,ox,oy) in enumerate(parts):
  f=ease((t-.17-.066*j)/1.75)*ease((5.88-t-.055*(4-j))/1.85)
  u=base+f*offset
  x=W/2+u*cos(ANGLE);y=H/2-u*sin(ANGLE)-7*sin(t*pi/3)
  poses.append((obj,round(S*x+ox),round(S*y+oy)))
  if j==1:brush.ellipse((x-96,y-159,x+96,y+159),fill=121)
  if j==3:brush.ellipse((x-88,y-135,x+88,y+135),fill=55)
 glow=glow.filter(ImageFilter.GaussianBlur(36))
 im.paste((75,108,26),(0,0,W*S,H*S),glow.resize(im.size))
 for obj,x,y in poses:im.paste(obj,(x,y),obj)
 return im.resize((W,H),Image.Resampling.LANCZOS)
if __name__=='__main__':
 build()
 if '--preview' in sys.argv:
  for i in (0,1,3):frame(i).save('speaker-%i.png'%i)
 else:
  with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','speaker.mp4'],stdin=subprocess.PIPE) as proc:
   for i in range(FPS*SECONDS):proc.stdin.write(frame(i/FPS).tobytes())
  if proc.returncode:raise RuntimeError('Encoding failed')
