from motion import *
from bisect import bisect
from content import sets
scripts=[
[(0,'3 clips.','One prompt.','Give AI your footage','and a voiceover.'),(3.5,'The target','15 seconds.','Ask for a vertical edit.','Keep the source files.'),(6.2,'Step 01','One folder.','01.mp4   02.mp4   03.mp4','voice.wav'),(8.9,'Step 02','Open the folder.','Use a coding assistant','with terminal access.'),(12.5,'Step 03','Use FFmpeg.','Check that FFmpeg','is installed first.'),(15.02,'5 + 5 + 5','15 seconds.','Trim each clip.','Join them in order.'),(17.3,'Add narration.','Export in 9:16.','1080 × 1920','H.264   /   AAC'),(20.15,'Keep the','originals.','Save this editing brief.','@getprompttheory')],
[(0,'One square.','A spiral.','Rotate each copy','a little further.'),(4.9,'One circle.','A tunnel.','Repeat the ring.','Grow the radius.'),(9.9,'One curve.','A wave.','Shift the radius','as the angle changes.'),(14.82,'Try it with','Python.','Save these three ideas.','@getprompttheory')]]
for k in map(int,sys.argv[1:]):
 seq=scripts[k];size=[675,555][k];name=['Edit','Motion'][k]
 audio=''+name+'.wav'
 if not k:
  sp.run(['ffmpeg','-y','-loglevel','error','-ss','3.65','-i','mix.wav','-t','21.8',audio])
 else:sp.run(['ffmpeg','-y','-loglevel','error','-ss','27','-i','mix.wav','-t','18.5',audio])
 p=sp.Popen(('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i '+audio+' -c:v libx264 -crf 17 -preset veryfast -threads 3 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart pt/Reels/'+name+'.mp4').split(),stdin=sp.PIPE)
 for n in range(size):
  t=n/30;j=bisect([a[0] for a in seq],t)-1;start,a,b,c,e=seq[j]
  im=Image.new('RGB',(1080,1920),bg);d=ImageDraw.Draw(im);header(d)
  label(d,930,191,['AI EDITING','MOTION DESIGN'][k],30,mut,True,'rm')
  y=int(37*max(0,1-(t-start)*4)**3)
  label(d,523,369+y,a,108);label(d,523,489+y,b,114,lime)
  h=min(2,n//150) if k else (n//45)%3
  if not k and 2<=j<=6:
   if n==int(6.2*30):reader=sp.Popen('ffmpeg -loglevel error -stream_loop 2 -i cut.mp4 -frames:v 419 -f rawvideo -pix_fmt rgb24 -'.split(),stdout=sp.PIPE)
   im.paste(Image.frombytes('RGB',(900,620),reader.stdout.read(900*620*3)),(74,624))
  else:
   z=Image.new('RGB',(1080,1400),bg);art(z,h,t);im.paste(z.crop((100,491,980,1371)).resize((740,740)),(155,564))
  label(d,522,1370,c,54);label(d,522,1440,e,53,colors[h])
  d.rounded_rectangle((114,1530,924,1540),4,'#30343d');d.rectangle((114,1530,114+810*n/size,1540),lime)
  p.stdin.write(im.tobytes())
 if not k:reader.stdout.close();reader.wait()
 p.stdin.close();assert p.wait()==0
