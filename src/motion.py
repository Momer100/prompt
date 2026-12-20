from PIL import Image,ImageDraw,ImageFont,ImageFilter
from math import *
import subprocess as sp,sys,functools,random
W,H=1080,1920
lime='#B0FF39';white='#F7F8F2';mut='#a1a6b1';bg='#090a0e'
colors=[lime,'#60C7FF','#C39AFF']
@functools.lru_cache(None)
def font(s,m=False):
 return ImageFont.truetype('fonts/DejaVuSansMono.ttf' if m else ('/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf' if __import__('os').path.isfile('/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf') else 'fonts/LiberationSans-Bold.ttf'),s)
def label(d,x,y,msg,s,c=white,m=False,a='mm',width=920):
 f=font(s,m)
 while f.getlength(msg)>width:s-=1;f=font(s,m)
 d.text((x,y),msg,font=f,anchor=a,fill=c)
def writer(name):
 return sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vcodec','libx264','-threads','3','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',name],stdin=sp.PIPE)
def base(i):
 im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 for x in range(0,1080,60):
  for y in range(0,1920,60):d.ellipse((x-1,y-1,x+1,y+1),fill='#282931')
 for j in range(110,0,-1):
  f=(1-j/110)**2;d.ellipse((540-j*6,936-j*6,540+j*6,936+j*6),fill=tuple(round(b+f*a) for b,a in zip([9,10,14],[(20,48,3),(2,30,54),(36,10,58)][i])))
 return im
def art(im,k,t):
 d=ImageDraw.Draw(im);col=colors[k];x,y=540,931
 if k==0:
  for j in range(56):
   a=t*.73+j*.029+sin(t*1.4)*j*.009;r=282*(1-j/67)
   pts=[(x+r*(cos(a)*u-sin(a)*v),y+r*(sin(a)*u+cos(a)*v)) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]]
   d.line(pts,fill=(int(172-j*2),255-j*2,55+j),width=4,joint='curve')
 elif k==1:
  for j in reversed(range(52)):
   z=(j+t*9)%52/52;r=44+330*z*z;a=t*1.6-4*z
   X=x+(1-z)*sin(a)*170;Y=y+(1-z)*cos(a)*170
   d.ellipse((X-r,Y-r,X+r,Y+r),outline=(int(50+140*z),int(120+125*z),255),width=int(2+5*z))
 else:
  for j in range(76):
   a=j/76*pi;pts=[]
   for l in range(201):
    b=l*pi/100;r=320+70*cos(3*b+a*2+t*2)
    pts.append((x+r*cos(b+t*.28),y+r*sin(b+t*.28)*(.71+.29*sin(a+t)) + 60*cos(2*b+a+t)))
   d.line(pts,(160+j,100+j*2,255),3)
def header(d):
 label(d,100,189,'P',60,white,False,'lm');label(d,138,189,'T',60,lime,False,'lm')
 label(d,196,191,'PROMPT THEORY',29,white,True,'lm')
def clip(k):
 im0=base(k);proc=writer('src%d.mp4'%k)
 for n in range(210):
  t=n/30;im=im0.copy();art(im,k,t);d=ImageDraw.Draw(im);header(d)
  label(d,932,191,'MOTION   /   0%d'%(k+1),26,colors[k],True,'rm')
  label(d,530,415,['Rotate.','Repeat.','Distort.'][k],148)
  label(d,530,1450,['Turn a square into a spiral.','Pull the eye into a tunnel.','Bend a circle into a wave.'][k],55,white)
  for j in range(3):
   x=182+230*j;d.rounded_rectangle((x,1550,x+212,1558),4,fill='#343640')
   w=212*min(1,max(0,k-j+(t-1)/5))
   if w>1:d.rectangle((x,1550,x+w,1558),fill=colors[k])
  proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
if __name__=='__main__':clip(int(sys.argv[1]))
