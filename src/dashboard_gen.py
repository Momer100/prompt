from PIL import Image, ImageDraw, ImageFont, ImageColor
from functools import lru_cache
import csv, subprocess, glob, json, math
a=[3200,5700,4100,6900,8100,9800]; b=[1800,2400,2900,4700,3600,4200]
months='Jan Feb Mar Apr May Jun'.split()
channels=['All','Online','Retail']
series=[[i+j for i,j in zip(a,b)],a,b]
with open('sales.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Month','Channel','Revenue'])
 for i,m in enumerate(months):
  for j in (1,2): w.writerow([m,channels[j],series[j][i]])
json.dump(list(csv.DictReader(open('sales.csv'))),open('dash-data.json','w'))
bg='#090b0e'; box='#11161c'; white='#f7faff'; gray='#a4b3c0'; lime='#beff36'; blue='#64bcff'
@lru_cache(None)
def font(sz,weight):return ImageFont.truetype(glob.glob('fonts/Liberation'+weight+'.ttf')[0],sz*2)
def label(x,y,s,z,c=white,weight='Sans-Bold',anchor='lm'): d.text((2*x,2*y),s,c,font(z,weight),anchor=anchor)
def xy(*args):return tuple(round(i*2) for i in args)
def rect(x,y,X,Y,r,c,out=None):d.rounded_rectangle(xy(x,y,X,Y),r*2,c,out,width=3)
def mix(u,v,p):
 return tuple(round(x*(1-p)+y*p) for x,y in zip(ImageColor.getrgb(u),ImageColor.getrgb(v)))
def smooth(u):
 z=min(1,max(0,u))
 return z*z*(3-2*z)
def draw(t):
 global d
 g=Image.new("RGB",(1800,1240),bg);d=ImageDraw.Draw(g)
 rect(4,4,896,616,37,box,'#35414b')
 for x in range(3):
  for y in range(3): rect(43+x*13,44+y*12,53+x*13,53+y*12,1,lime if y==0 else '#748594')
 label(98,59,'sales.csv',34)
 rect(403,24,864,97,37,'#212832')
 tab=[482,634,786]
 i,j,k=0,0,1
 for start,ori,dest in [(1.1,0,1),(2.85,1,2),(4.58,2,0)]:
  if t>=start:i,j,k=ori,dest,smooth((t-start)/.49)
 vals=[round(u*(1-k)+v*k) for u,v in zip(series[i],series[j])]
 x=tab[i]*(1-k)+tab[j]*k
 rect(x-72,31,x+72,90,30,lime)
 for p,name in enumerate(channels):label(tab[p],61,name,30,'#0e1711' if abs(tab[p]-x)<70 else '#cadae8','Sans-Bold','mm')
 d.line(xy(42,121,859,121),'#343c46',2)
 label(48,163,'REVENUE  /  USD',25,gray,'Mono-Bold')
 best=vals.index(max(vals))
 label(48,227,'${:,}'.format(sum(vals)),85)
 label(556,163,'BEST MONTH',25,gray,'Mono-Bold')
 label(556,228,months[best],57,lime)
 label(849,228,'${:,}'.format(max(vals)),39,white,'Sans-Bold','rm')
 y0=536
 for q in range(5):
  y=y0-q*55
  for x in range(51,856,12):d.line(xy(x,y,x+5,y),'#49525b',2)
 for n,v in enumerate(vals):
  x=114+n*134
  h=224*v/14000
  c=lime if n==best else blue
  label(x,575,months[n],31,c if n==best else white,'Sans-Bold','mm')
  label(x,y0-h-26,'$%gk'%(v/1000),29,c if n==best else white,'Sans-Bold','mm')
  rect(x-49,y0-h,x+49,y0,9,c)
  for yy in range(18,round(h*2)):
   d.line((x*2-98,y0*2-round(h*2)+yy,x*2+98,y0*2-round(h*2)+yy),mix(c,'#182034',.69*(yy-18)/(h*2-18)),1)
  d.line(xy(x-41,y0-h+3,x+41,y0-h+3),mix(c,white,.45),4)
  if n==best:
   for xx in range(-41,44,12):
    d.line(xy(x+xx,y0-9,x+xx+6,y0-15),'#adf65d',3)
 return g.resize((900,620),Image.Resampling.LANCZOS)
draw(0).save('dashboard-check.png')
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 900x620 -r 30 -i - -an -c:v libx264 -threads 2 -preset fast -crf 15 -pix_fmt yuv420p -movflags +faststart dash.mp4'.split(),stdin=subprocess.PIPE)
for n in range(180):
 t=n/30
 if n==0 or any(0<=t-s<=.54 for s in [1.1,2.85,4.58]): frame=draw(t).tobytes()
 p.stdin.write(frame)
p.stdin.close();assert p.wait()==0
