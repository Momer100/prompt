import math, subprocess,functools,sys
from PIL import Image, ImageDraw, ImageFont
from math import sin,cos,pi
L='#b5ff37';A='#72caff';M='#aeb5c2';W='#fafbfa';B='#0a0b0e';D='#191d23';E='#333943';R='#ff916c'
@functools.lru_cache(None)
def font(s,m):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf' if m else '/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf',s)
def tx(x,y,txt,s,c=W,m=False,a='lm',w=870):
 f=font(s,m)
 while f.getlength(txt)>w:s-=1;f=font(s,m)
 d.text((round(x),round(y)),txt,font=f,anchor=a,fill=c)
def box(x,y,w,h,c=D,b=None,r=22):
 d.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=c,outline=b,width=2)
def ease(z):
 z=max(0,min(1,z));return z*z*(3-2*z)
def money(p):return '${:,}'.format(int(p))
def tab(x,y,txt,size=160,c=L):
 box(x,y,size,60,c,None,30);tx(x+size/2,y+30,txt,30,B,True,'mm')
def chart(t,k):
 # interpolating between filters
 if k==0:f=ease((t-1.05)*2)
 elif k==1:f=1-ease((t-3.8)*2)
 elif k==4:f=ease((t-13.4)*2)
 else:f=1
 a=[5000,8100,7000,11600,11700,14000];b=[1800,2400,2900,4700,3600,4200]
 vals=[x*(1-f)+y*f for x,y in zip(a,b)];peak=max(vals)
 box(95,628,855,684,'#13161c',E,36)
 box(138,674,422,74,'#222831',None,37)
 box(144+207*f,679,202,64,L,None,33)
 tx(245,712,'All',39,B if f<.5 else M,False,'mm');tx(448,712,'Retail',39,B if f>=.5 else M,False,'mm')
 tx(904,710,'USD',31,M,True,'rm')
 tx(140,835,'Best month',34,M,True)
 tx(906,832,['Jan','Feb','Mar','April','May','June'][vals.index(peak)]+'   '+money(round(peak)),55,L,False,'rm')
 for j in range(4):d.line((142,1188-79*j,906,1188-79*j),E,2)
 for j,v in enumerate(vals):
  x=190+133*j;h=248*v/peak
  if k==0:h*=.39+.61*ease((t-.048*j)*1.9)
  if k==4:h*=.4+.6*ease((t-12-.045*j)*1.9)
  c=L if v==peak else A
  if v==peak:
   y=1188-h-78-9*sin(t*8);d.polygon([(x-13,y-9),(x+13,y-9),(x,y+4)],L)
  box(x-44,1188-h,88,h,c,None,12)
  tx(x,1153-h,'$%gk'%(round(v/100)/10),28,W,True,'mm')
  tx(x,1240,['Jan','Feb','Mar','Apr','May','Jun'][j],32,c if v==peak else M,True,'mm')
def table(isD,t,k,p):
 box(96,624,855,688,'#13161c',E,33)
 tx(143,696,'sales.csv' if isD else 'invoices.csv',45);tab(724,665,'SAMPLE',177,A)
 cols=['Month','Channel','Sales'] if isD else ['Vendor','Invoice','Amount']
 for i,txt in enumerate(cols):tx([148,407,902][i],813,txt,34,M,True,'rm' if i==2 else 'lm')
 rows=[['Jan','Online','$3,200'],['Jan','Retail','$1,800'],['Feb','Online','$5,700'],['Feb','Retail','$2,400']] if isD else [['Orbit','A-108','$900'],['Bolt','B-210','$500'],['Orbit','A-109','$900'],['Orbit','A-108','$900']]
 for j,row in enumerate(rows):
  y=909+106*j;accent=j in (0,3) and not isD and k!=2
  rev=ease((p-j*.09+.14)*2.6)
  strong=accent and ((k==0 and p>1.73) or k>2 or p>1.35)
  off=100*(1-rev)
  if strong:box(124+off,y-42,797,84,'#32241f',R if j==3 else '#7a4b39',15)
  elif j==int(p*2)%4:box(124+off,y-42,797,84,'#1d2b37',None,15)
  if strong and rev>.99:
   size=7+4*sin(p*7);d.ellipse((110-size,y-size,110+size,y+size),R)
  if rev<.15:continue
  for i,txt in enumerate(row):
   c=R if strong else W
   if k==3 and i==min(int(p),2):c=L
   if k==1 and j==2:c=L
   tx([148,407,902][i]+min(off,45),y,txt,43,c,True,'rm' if i==2 else 'lm')
  if k==5 and j==3:d.line((144,y,895,y),R,5)
def prompt(isD,k,p):
 phrases=([
 'Sum sales by month','and channel. Build a','single HTML chart','with All and Retail','filters. Update the','best month on click.'] if isD else ['Flag rows with the','same vendor, invoice','number and amount.','List matching rows','side by side. Keep','the source intact.'])
 box(97,612,854,712,'#14171d',E,35)
 tx(148,691,'>_  COPY THIS PROMPT',34,A,True)
 d.line((143,750,894,750),E,2)
 for j,txt in enumerate(phrases):
  y=820+80*j
  if j==int(p*2):box(121,y-38,792,77,'#283322',None,14)
  tx(147,y,txt,54,L if j==int(p*2) else W,True)
def receipts(t):
 box(105,638,825,649,'#171b21',E,30)
 tx(153,715,'INVOICE TOTAL',33,M,True)
 tx(150,886,money(round(3200-900*ease((t-15.27)*1.17))),147,L)
 d.line((154,997,870,997),E,3)
 for j,txt in enumerate(['Original total','Repeated row','Verified total']):
  y=1055+j*82;tx(154,y,txt,41,M if j<2 else L)
  tx(884,y,['$3,200','− $900','$2,300'][j],44,[W,R,L][j],True,'rm')
def make(isD):
 global im,d
 name='Dashboard' if isD else 'Duplicates'
 titles=[('June won.','Or did it?'),('Change the filter.','Change the winner.'),('Give AI a','sample CSV.'),('Ask for a','sales dashboard.'),('Add one filter.','Watch April.'),('Retail peaks','in April.'),('Save this','dashboard prompt.')] if isD else [('Can you spot','the extra $900?'),('Same price.','Different invoice?'),('Give AI a','sample invoice list.'),('Match all','three fields.'),('Flag the repeat.','Keep the source.'),('Verify first.','Then count once.'),('Save this','invoice check.')]
 foot=['All sales vs. retail','Same six months. Same file.','Use a copy without private data.','Group by month and channel.','Update the chart and the label.','April beats June by $500.','Try it with your own categories.'] if isD else ['Same vendor. Same invoice. Same total.','A-109 is a separate invoice.','Remove sensitive details first.','Vendor + invoice ID + amount','Check A-108 against the original.','In this example, A-108 was billed once.','Keep the original file untouched.']
 back=Image.new('RGB',(1080,1920),B);d=ImageDraw.Draw(back)
 for i in range(18):
  for j in range(32):d.ellipse((60*i,60*j,60*i+2,60*j+2),'#252934')
 tx(97,206,'P',65);tx(139,206,'T',65,L);tx(199,207,'PROMPT THEORY',30,W,True)
 tx(935,207,'DATA   /   01' if isD else 'DATA   /   02',28,A,True,'rm')
 tx(105,1535,'@getprompttheory',29,M,True)
 proc=subprocess.Popen(('ffmpeg -loglevel error -y -f rawvideo -s 1080x1920 -pix_fmt rgb24 -r 30 -i - -c:v libx264 -crf 17 -preset veryfast -threads 2 -pix_fmt yuv420p -movflags +faststart '+name+'.mp4').split(),stdin=subprocess.PIPE)
 for n in range(630):
  t=n/30;k=int(t//3);p=t%3
  im=back.copy();d=ImageDraw.Draw(im)
  u,v=titles[k]
  dy=round(43*(1-ease(p*3.25)))
  tx(94,395+dy,u,110)
  tx(94,516+dy,v,111,L)
  if k==6 or (isD and k==3):prompt(isD,k,p)
  elif isD and k!=2:chart(t,k)
  elif not isD and k==5: receipts(t)
  else:table(isD,t,k,p)
  if k==0 and not isD:
   if p<1.73:
    y=875+385*(p/1.73)
    d.line((125,y,916,y),A,5)
   else:
    w=int(170*ease((p-1.73)*2))
    for y in (909,1227):d.line((405,y+31,405+w,y+31),L,5)
  tx(102,1418,foot[k],49,W,False,'lm',844)
  tx(934,1535,'0%d / 07'%(k+1),29,L,True,'rm')
  for j in range(7):
   x=104+j*120;box(x,1485,110,7,E,None,3)
   if j<=k:d.rectangle((x,1485,x+110*(p/3 if k==j else 1),1492),L)
  if p<.2 and k>0:
   pos=100+800*ease(p*5);d.line((pos,565,pos+70,565),L,5)
  if n in [0,16,51,137,210,310,407,485,585]:im.resize((216,384)).save(name+str(n)+'.png')
  proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
make(int(sys.argv[1]))
