from motion import *
p=sp.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 900x620 -r 30 -i - -c:v libx264 -threads 2 -preset veryfast -crf 14 -pix_fmt yuv420p cut.mp4'.split(),stdin=sp.PIPE)
for n in range(180):
 im=Image.new('RGB',(900,620),bg);d=ImageDraw.Draw(im);k=n//60
 for j in range(3):
  a=Image.new('RGB',(1080,1400),bg);art(a,j,n/30);s=280 if k==j else 240;x=154+296*j
  im.paste(a.crop((110,501,970,1361)).resize((s,s)),(x-s//2,225-s//2))
  label(d,x,400,'0%d.MP4'%(j+1),26,colors[j],True)
  d.rounded_rectangle((x-139,456,x+139,510),6,colors[j])
 label(d,450,51,'00:%02d   /   00:15'%int(n/12),32,white,True)
 for i in range(140):
  h=6+abs(int(24*sin(i*.21)*cos(i*2)));d.line((33+6*i,563-h,33+6*i,563+h),'#929ca4',3)
 x=16+n*868//180;d.line((x,438,x,597),white,4);d.polygon([(x-10,434),(x+10,434),(x,449)],white)
 p.stdin.write(im.tobytes())
p.stdin.close();p.wait()
