set -e
"$PT_PYTHON" - <<'PY'
from motion import *
proc=writer('end.mp4')
for n in range(105):
 im=Image.new('RGB',(1080,1920),bg);d=ImageDraw.Draw(im)
 for i in range(13):
  r=160+(i*39+n*1.6)%507
  d.ellipse((540-r,760-r,540+r,760+r),outline='#1b2a10',width=3)
 label(d,460,770,'P',250);label(d,616,770,'T',250,lime)
 d.rectangle((0,1010,1080,1920),bg)
 label(d,540,1100,'Prompt Theory',111)
 label(d,540,1230,'@getprompttheory',48,lime,True)
 label(d,540,1450,'Follow for more AI workflows.',47)
 proc.stdin.write(im.tobytes())
proc.stdin.close();assert proc.wait()==0
PY
ffmpeg -y -loglevel error -i PromptTheory-Michael.wav -i tutorial.wav -i demo.wav -filter_complex "[0:a]atrim=start=0.23:end=10.6,asetpts=PTS-STARTPTS,atempo=1.05[a];[1:a]atrim=start=0.25,asetpts=PTS-STARTPTS,atempo=1.05,adelay=10000:all=1[b];[2:a]asplit=4[c][d][e][f];[c]atrim=end=4.23,asetpts=PTS-STARTPTS,atempo=1.05,adelay=27100:all=1[g];[d]atrim=start=4.36:end=8.65,asetpts=PTS-STARTPTS,atempo=1.05,adelay=32200:all=1[h];[e]atrim=start=8.7:end=12.6,asetpts=PTS-STARTPTS,atempo=1.05,adelay=37200:all=1[i];[f]atrim=start=12.72,asetpts=PTS-STARTPTS,atempo=1.05,adelay=42000:all=1[j];[a][b][g][h][i][j]amix=inputs=6:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=8,apad" -ar 48000 -t 45.5 mix.wav
ffmpeg -y -loglevel error -i intro.mp4 -ss 1 -t 5 -i src0.mp4 -ss 1 -t 5 -i src1.mp4 -ss 1 -t 5 -i src2.mp4 -i end.mp4 -i mix.wav -filter_complex '[0:v][1:v][2:v][3:v][4:v]concat=n=5:v=1:a=0[out]' -map '[out]' -map 5:a -c:v libx264 -threads 6 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart PromptTheory-01.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames -show_entries format=size PromptTheory-01.mp4
