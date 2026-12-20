from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi
import subprocess,functools,sys,bisect
@functools.lru_cache(None)
def font(s,m):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf' if m else '/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf',s)
lime='#B0FF39';blue='#71C9FF';purple='#C4A7FF';gray='#BCC2CD';ink='#090A0E';white='#FAFAF6';card='#161922';soft='#232731';line='#393F4A'
def txt(x,y,s,size=46,c=white,m=False,w=800,a='lm'):
 while font(size,m).getlength(s)>w:size-=1
 d.text((round(x),round(y+offset)),s,fill=c,font=font(size,m),anchor=a)
def block(x,y,r,b,col=card,border=line,z=28):
 d.rounded_rectangle((int(x),int(y+offset),int(r),int(b+offset)),z,fill=col,outline=border,width=2)
def ease(u):return 1-(1-max(0,min(u,1)))**4
def cursor(x,y,hit):
 y+=offset
 if 0<hit<.4:
  r=10+hit*120;d.ellipse((x-r,y-r,x+r,y+r),outline=lime,width=max(1,int(7-hit*15)))
 pts=[(x+i,y+j) for i,j in [(0,0),(15,78),(31,56),(57,88),(72,75),(46,45),(73,39)]]
 d.polygon(pts,white,outline=ink,width=4)
def row(y,text,c,k):
 xx=156+(1-ease((u-k)*3))*80
 block(xx,y-53,887,y+53,soft,line,18)
 block(xx+23,y-22,xx+31,y+22,c,c,3)
 txt(xx+62,y,text,48,white,w=650)
def windows(title,tag):
 block(107,583,938,1323)
 for j,c in enumerate([lime,blue,purple]):d.ellipse((154+j*30,647+offset,169+j*30,662+offset),fill=c)
 txt(262,654,title,32,gray,True,w=400)
 txt(883,654,tag,31,accent,True,w=248,a='rm')
 d.line((143,720+offset,901,720+offset),line,2)
def planet(x,y,r):
 y+=offset
 for j in range(3):
  v=r+j*20;d.ellipse((x-v,y-v*.56,x+v,y+v*.56),outline='#405076',width=2)
  p=t*(1+j*.4)+j*2;b=x+v*cos(p);a=y+v*.56*sin(p);d.ellipse((b-7,a-7,b+7,a+7),fill=[lime,blue,purple][j])
 for i in range(40):
  q=1-i/40;rr=r*.66*q;xx=x-i*.38;yy=y-i*.46
  d.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),fill=(30+i*3,72+i*4,147+i*2))
def quiz():
 answer=1.36 if j==0 else 1.82
 windows('quiz.html','01 / 05' if u<answer else '1 POINT')
 txt(156,819,'Which planet has',54);txt(156,888,'the shortest year?',54);planet(779,854,87)
 for i,s in enumerate(['Venus','Mercury','Mars']):
  y=1000+112*i;on=i==1 and u>=answer
  block(156,y-45,884,y+45,lime if on else soft,lime if on else line,19)
  txt(197,y,chr(65+i),32,ink if on else blue,True);txt(266,y,s,45,ink if on else white)
  if on:txt(850,y,'CORRECT',29,ink,True,a='rm')
 if u<answer+.42:cursor(866-215*ease((u-.15)/(answer-.15)),935+173*ease((u-.15)/(answer-.15)),u-answer)
 if j==4 and u>answer+.42:
  block(156,1171,884,1295,'#203223','#3C602A',18)
  txt(181,1208,'SOURCE  /  01',28,lime,True);txt(181,1260,'Mercury has the shortest year.',41)
def events():
 windows('March 6, 2027','UTC')
 for i,(s,h,c) in enumerate(zip(['Design review','Budget check','Launch call'],['09','11','15'],[blue,purple,lime])):
  y=823+i*177
  txt(155,y,h+':00',35,gray,True)
  k=ease((u+.16-i*.38)*1.6);xx=341+(1-k)*48
  if k>.05:
   block(xx,y-61,xx+499,y+66,c,c,20);txt(xx+25,y-13,s,48,ink);txt(xx+25,y+34,h+':00 – '+h+':30',27,ink,True)
 if u>1.35:
  txt(886,1270,'3 events   /   30 min each',30,lime,True,a='rm')
  if j==4 and u>2.3:cursor(620+106*ease((u-2.3)*.6),830+305*ease((u-2.3)*.45),-1)
def notes():
 windows('notes.txt' if q else 'message.txt','COPY')
 vals=(['Mercury has the shortest year.','Venus is the hottest planet.','Mars has two moons.','Jupiter is the largest planet.','Neptune is farthest from the Sun.'] if q else ['Mar 6, 2027. Design review','at 9 am, launch call at 3 pm.','Budget check at 11 am.','30 minutes each.','All times in UTC.'])
 for i,s in enumerate(vals):
  y=818+i*96;w=712*ease((u-.22-i*.27)*1.65)
  if w>6:block(163,y-40,163+w,y+40,'#233D50' if q else '#293E22',None,8)
  txt(178,y,s,44,w=687)
 cursor(162+716*ease(u/1.7),791+454*ease(u/2),u-2.02)
def prompt():
 windows('AI chat','PROMPT')
 vals=([['Use only these notes.','Create quiz.html with','5 multiple-choice questions.','Show one at a time.','Keep a running score.'],['After each answer,','show the exact sentence','that proves the answer.','Keep all code in one file.','Make it work offline.']] if q else [['Sort these events by time.','List each title, date,','start time and duration.','Use UTC. Flag gaps.','Wait for my confirmation.'],['Times confirmed.','Create one .ics file.','Use three separate events','with UTC start and end','times. Show a preview.']])[j-2]
 for i,s in enumerate(vals):
  y=823+i*90
  if u>=i*.29:
   txt(154,y,'›',50,accent);txt(195+int(43*(1-ease((u-i*.29)*4))),y,s,49,white,w=656)
 k=ease((u-1.6)*.45)
 block(155,1238,886,1248,soft,None,4)
 if k>.01:block(155,1238,155+k*731,1248,accent,None,4)
def frame(n):
 global t,j,u,offset,im,d
 t=n/30;j=bisect.bisect([0,3,6,10,14],t)-1;u=t-[0,3,6,10,14][j]
 im=back.copy();d=ImageDraw.Draw(im);offset=0
 txt(107,207,'P',62);txt(147,207,'T',62,lime);txt(213,209,'PROMPT THEORY',29,white,True)
 txt(922,209,'STUDY TOOLS' if q else 'PRODUCTIVITY',28,accent,True,a='rm')
 for i,a in enumerate([0,3,6,10,14]):
  x=110+i*165;block(x,277,x+148,283,soft,None,2);p=min(1,max(0,(t-a)/([3,3,4,4,5][i])))
  if p>.01:block(x,277,x+p*148,283,accent,None,2)
 parts=([('Turn notes into','a playable quiz.','Try question one.'),('01   Paste','your notes.','Start a new AI chat.'),('02   Ask for','a quiz file.','Save this prompt.'),('03   Make it','show proof.','Check every answer.'),('Open it in','your browser.','Save this for study day.')] if q else [('One message.','Three events.','Skip the manual entry.'),('01   Paste','the details.','Include the time zone.'),('02   Catch','missing times.','Check the list first.'),('03   Request','one .ics file.','A calendar import file.'),('Check before','you import.','Save this prompt.')])[j]
 offset=round(35*(1-ease(4*u)))
 txt(101,398,parts[0],107,white,w=831);txt(101,505,parts[1],107,lime,w=831)
 offset=round(22*(1-ease(u*3))+6*sin(t*2.5))
 (quiz if q else events)() if j in (0,4) else notes() if j==1 else prompt()
 offset=0
 txt(521,1433,parts[2],54,white,w=815,a='mm')
 txt(521,1535,'@getprompttheory',32,gray,True,a='mm')
 return im
for filename in sys.argv[1:]:
 q=filename=='Quiz';accent=blue if q else lime
 back=Image.new('RGB',(1080,1920),ink);d=ImageDraw.Draw(back)
 for i in range(72,0,-1):
  s=1-i/72;r=i*11;d.ellipse((526-r,950-r,526+r,950+r),fill=(int(9+14*s),int(10+55*s),int(14+s*(89 if q else 6))))
 for x in range(30,1080,48):
  for y in range(10,1920,48):d.point((x,y),'#404856')
 board=Image.new('RGB',(1116,660))
 for i,h in enumerate([0,1.7,3.7,5.8,6.8,9.7,10.3,13.9,14.2,15.8,17,18.8]):board.paste(frame(round(h*30)).resize((186,330)),(186*(i%6),330*(i//6)))
 board.save(filename+'.jpg',quality=90)
 if __import__('os').getenv('STILL'):continue
 p=subprocess.Popen(('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -framerate 30 -i - -threads 2 -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -movflags +faststart '+filename+'.mp4').split(),stdin=subprocess.PIPE)
 for n in range(570):p.stdin.write(frame(n).tobytes())
 p.stdin.close();assert p.wait()==0
