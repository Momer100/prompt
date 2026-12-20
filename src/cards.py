from motion import *
from content import sets
import os,pathlib
root=pathlib.Path('pt')
blue='#77caff';gray='#bcc1cb'
def txt(x,y,s,z=36,c=white,m=False,w=920,a='lm'):label(d,x,y,s,z,c,m,a,w)
def lines(y,s,z,w=900,x=78,m=False,c=white):
 l='';f=font(z,m)
 for word in s.split()+['']:
  if not word or f.getlength(l+' '+word)>w:
   txt(x,y,l,z,c,m,w);y+=round(z*1.26);l=''
  l=(l+' '+word).strip()
 return y
def start(j):
 global im,d
 im=Image.new('RGB',(1080,1350),bg);d=ImageDraw.Draw(im)
 for x in range(30,1080,45):
  for y in range(15,1350,45):d.point((x,y),'#41454a')
 txt(74,91,'P',64);txt(115,91,'T',64,lime);txt(179,92,'PROMPT THEORY',29,white,True)
 txt(1001,92,topic,28,blue,True,480,'rm')
 d.line((76,151,1004,151),'#353840',2)
 for a in range(6):
  d.rounded_rectangle((76+155*a,1198,215+155*a,1204),3,lime if a<j else '#333640')
 txt(76,1264,'@getprompttheory',31,gray,True)
 txt(1002,1264,'0%d / 06'%(j),30,white,True,240,'rm')
def box(y,h):d.rounded_rectangle((76,y,1004,y+h),30,'#15181e','#373b41',2)
def draw(k):
 global topic
 name,topic,one,two,cta,cap,tags,steps=sets[k]
 path=root/name;path.mkdir(exist_ok=True)
 start(1);txt(74,255,one,107);txt(74,370,two,109,lime);box(452,648)
 txt(79,1152,cta,39);txt(1002,1150,'SWIPE  →',34,lime,True,260,'rm')
 im.save('bg%d.png'%k)
 data=[]
 for idx,(h,sub,p,note) in enumerate(steps):
  start(idx+2);txt(78,221,'STEP  0%d    /    04'%(idx+1),32,lime,True)
  txt(73,335,h,99);lines(453,sub,44,c=gray)
  box(578,457);txt(116,642,'>_  ASK YOUR AI',30,blue,True)
  end=lines(730,p,38,837,116,True);assert end-48<1010,(p,end)
  txt(80,1114,note,39,lime)
  im.save(path/('%02d.png'%(idx+2)))
  data.append(h+'\n'+p)
 start(6);txt(75,254,'Save this',110);txt(75,371,'workflow.',112,lime)
 for j,(h,*_) in enumerate(steps):
  y=540+123*j;txt(82,y,'0%d'%(j+1),39,blue,True);txt(202,y,h,54);d.line((78,y+61,996,y+61),'#373a42',2)
 txt(76,1108,'Follow @getprompttheory for more AI workflows.',42)
 im.save(path/'06.png')
 (root/'Extras'/(name+'.txt')).write_text('INSTAGRAM CAPTION\n\n'+cap+'\n\nSave the four prompts for your next project.\n\n'+tags+'\n\nWORKFLOW\n\n'+'\n\n'.join(data))
 if not os.path.exists(''+['cut','dash','speaker','shapes'][k]+'.mp4'):return
 sp.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i','bg%d.png'%k,'-i',''+['cut','dash','speaker','shapes'][k]+'.mp4','-filter_complex','[0:v][1:v]overlay=90:466:shortest=0','-r','30','-t','6','-pix_fmt','yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','15','-movflags','+faststart',str(path/'01.mp4')],check=True)
for k in map(int,sys.argv[1:]):draw(k)
