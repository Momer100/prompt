from motion import *
from bisect import bisect
frames=[Image.open('c%d.png'%i).convert('RGB').crop((26,125,244,342)) for i in range(3)]
chap=[(0,'Can AI edit','your video?'),(1.86,'Without touching','the timeline?'),(3.89,'Three clips.', 'One folder.'),(5.16,'Add a','voiceover.'),(6.32,'Give it one','instruction.'),(7.65,'Cut this down','to 15 seconds.'),(10,'Here’s how.',''),(11,'Put the clips','in one folder.'),(12.85,'Open it in a','coding assistant.'),(14.65,'It needs to run','commands.'),(16.25,'Ask it to use','FFmpeg.'),(18.8,'Take 5 seconds','from each clip.'),(20.8,'Add narration.',''),(21.86,'Export a','vertical video.'),(24.05,'Keep the','originals.'),(25.48,'Here’s the','actual render.')]
def box(a,b,c,e,fill='#15171D',outline='#35383f',r=30):
 d.rounded_rectangle((a,b,c,e),r,fill=fill,outline=outline,width=2)
def lbl(x,y,s,z,c=white,m=False):label(d,x,y,s,z,c,m,'lm',810)
def ease(x):return 1-(1-max(0,min(x,1)))**4
def wave(x,y,t):
 for i in range(104):
  h=int(7+32*abs(sin(i*.37)*cos(i*.16))*abs(cos(i*4+t*3)))
  d.line((x+7*i,y-h,x+7*i,y+h),lime,4)
def plate(i,x,y,size):
 f=frames[i].resize((size,size),Image.Resampling.BILINEAR);im.paste(f,(int(x),int(y)))
def timeline(t,start):
 box(82,627,966,1360);lbl(126,688,'ROUGH CUT    /    9:16',27,mut,True)
 for i in range(3):
  x=126+i*268;offset=int((1-ease((t-start-i*.06)*3))*100)
  plate(i,x,770+offset,248);lbl(x+5,1057+offset,'0%d.MP4'%(i+1),27,colors[i],True)
 for i in range(3):
  x=128+i*266;box(x,1135,x+251,1200,colors[i],None,10)
 wave(150,1279,t)
 x=int(124+793*((t-start)/3.95%1));d.line((x,1115,x,1334),white,4);d.polygon([(x-12,1115),(x+12,1115),(x,1130)],white)
def folder(t):
 box(85,630,968,1350);lbl(140,702,'/  PROJECT',36,lime,True)
 for i in range(4):
  y=829+138*i
  if t<10 and t<3.89+[0,.11,.22,1.27][i]:continue
  box(119,y-55,930,y+56,'#202229',None,16)
  if i<3:plate(i,130,y-45,90)
  else:
   for j in range(13):
    h=int(8+22*abs(sin(j*2+t*4)));d.line((135+j*6,y-h,135+j*6,y+h),lime,3)
  lbl(250,y,['Spiral.mp4','Tunnel.mp4','Wave.mp4','Michael.wav'][i],42)
  lbl(782,y,'0:07' if i<3 else 'WAV',29,mut,True)
def prompt(t):
 box(85,625,968,1350);lbl(131,705,'>_   EDIT REQUEST',32,lime,True)
 d.line((130,775,920,775),'#383941',2)
 for i,(s,a) in enumerate([('Use FFmpeg.',16.25),('Trim each clip to 5s.',18.8),('Add Michael.wav.',20.8),('Export 1080 × 1920.',21.86),('Keep all originals.',24.05)]):
  y=856+i*104
  if t>=a:lbl(144,y,s[:int((t-a)*29)+1],57,lime if t<a+1.3 else white)
  else:box(146,y-8,400+60*i,y+8,'#252830',None,8)
def render():
 global d,im
 proc=writer('intro.mp4');back=Image.new('RGB',(W,H),bg);m=ImageDraw.Draw(back)
 for x in range(0,1080,54):
  for y in range(0,1920,54):m.ellipse((x-1,y-1,x+1,y+1),fill='#303139')
 header(m)
 for n in range(810):
  t=n/30;im=back.copy();d=ImageDraw.Draw(im);j=bisect([a[0] for a in chap],t)-1;a,u,l=chap[j];dy=round(42*(1-ease((t-a)*4)))
  label(d,930,191,'AI EDITING   /   01',26,mut,True,'rm')
  label(d,527,378+dy+(50 if not l else 0),u,107,white,width=892);label(d,527,495+dy,l,109,lime,width=895)
  if t<3.89:timeline(t,0)
  elif t<6.32 or 10<=t<12.85:folder(t)
  elif t<10:
   box(85,642,968,1320);lbl(140,738,'TARGET LENGTH',32,mut,True)
   sec=round(21-6*ease((t-7.58)/1.1));label(d,523,984,'00:%02d'%sec,242,lime)
   for i in range(3):
    x=140+i*258;box(x,1174,x+int(245*sec/21),1218,colors[i],None,6)
  elif t<16.25:
   box(85,660,968,1320);lbl(140,755,'>_   CLAUDE CODE',37,lime,True)
   for i,s in enumerate(['Open project folder','Read the clip lengths','Check FFmpeg is installed','Review commands first']):
    y=880+105*i
    if t>12.85+i*.63:
     lbl(139,y,'›',55,lime);lbl(199,y,s,43)
  elif t<25.48:prompt(t)
  else:timeline(t,25.48)
  for i,s in enumerate(['FILES','PROMPT','RENDER']):
   x=112+280*i;active=0 if t<6.32 or 10<=t<12.85 else 1 if t<25.48 else 2
   label(d,x+127,1490,s,31,lime if i==active else mut,True)
   box(x,1540,x+253,1547,lime if i==active else '#373942',None,2)
  proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
render()
