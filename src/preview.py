from PIL import Image
import subprocess as sp,io
from content import sets
im=Image.new('RGB',(6*225,4*282),'#232324')
big=Image.new('RGB',(1080,1350),'#232324')
for j,(name,*_) in enumerate(sets):
 p='pt/'+name+'/'
 a=Image.open(io.BytesIO(sp.check_output(['ffmpeg','-loglevel','error','-ss','2.8','-i',p+'01.mp4','-frames:v','1','-f','image2pipe','-c:v','png','-'])))
 big.paste(a.resize((536,670)),(j%2*544,j//2*680))
 for n in range(6):
  b=a if not n else Image.open(p+'%02d.png'%(n+1))
  im.paste(b.resize((223,279)),(n*225,j*282))
im.save('check.jpg',quality=92);big.save('PromptTheory-Preview.jpg',quality=95)
