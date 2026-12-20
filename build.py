"""Run from the extracted project. Generated files stay under build/."""
from pathlib import Path
import sys,os,shutil,subprocess as sp,json,hashlib
root=Path(__file__).resolve().parent
cmd=sys.argv[1] if len(sys.argv)>1 else 'check'
if cmd=='verify':
 for entry in (root/'SHA256SUMS').read_text().splitlines():
  h,p=entry.split('  ',1)
  if hashlib.sha256((root/p).read_bytes()).hexdigest()!=h: raise SystemExit('Changed file '+p)
 print('All original package checksums match.')
 sys.exit()
from PIL import Image,ImageFont
out=root/'build'
for d in ['pt/Extras','pt/Reels','fonts']:(out/d).mkdir(parents=True,exist_ok=True)
os.chdir(out)
for f in (root/'assets').rglob('*'):
 if f.is_file():
  dest=Path('fonts')/f.name if f.parent.name=='fonts' else Path(f.name)
  if not dest.exists() or f.stat().st_mtime>dest.stat().st_mtime:shutil.copy2(f,dest)
def run(*args):sp.run(list(map(str,args)),check=True)
def py(name,*args):run(sys.executable,root/'src'/(name+'.py'),*args)
def probe(f,w,h):
 streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
 v=next(x for x in streams if x['codec_type']=='video')
 assert (v['width'],v['height'])==(w,h) and v['codec_name']=='h264',f
 if h==1920: assert any(x['codec_type']=='audio' for x in streams),f
 else: assert int(v['nb_frames'])==180,f
def validate(folder):
 for name in ['Edit','Dashboard','Speaker','Motion']:
  probe(folder/name/'01.mp4',1080,1350)
  for i in range(2,7):
   with Image.open(folder/name/f'{i:02}.png') as im:
    assert im.size==(1080,1350)
    im.verify()
if cmd=='check':
 for name in ['ffmpeg','ffprobe']:
  if not shutil.which(name):raise SystemExit('Missing '+name)
 assert 'libx264' in sp.check_output(['ffmpeg','-hide_banner','-encoders'],text=True)
 sys.path.insert(0,str(root/'src'))
 import motion
 for mono in [True,False]:print(motion.font(40,mono).path)
 validate(root/'archive/carousels')
 for f in (root/'archive').rglob('*.mp4'):
  if 'carousels' not in f.parts:probe(f,1080,1920)
 print('Checked 24 carousel panels and 3 video exports. Two exports are derivatives.')
elif cmd=='cards':
 py('cards',0,1,2,3)
 validate(Path('pt'))
 py('preview')
elif cmd=='art':
 for name in ['dashboard_gen','speaker','cut']:py(name)
 for k in range(3):
  py('motion',k)
  run('ffmpeg','-y','-loglevel','error','-i',f'src{k}.mp4','-t','2','-vf','crop=960:920:60:470,scale=646:620,pad=900:620:127:0:0x090a0e','-preset','veryfast','-crf','15',f'a{k}.mp4')
 Path('concat.txt').write_text("file 'a0.mp4'\nfile 'a1.mp4'\nfile 'a2.mp4'\n")
 run('ffmpeg','-y','-loglevel','error','-f','concat','-i','concat.txt','-vf','drawbox=x=0:y=0:w=900:h=26:color=0x090a0e:t=fill','-crf','14','shapes.mp4')
elif cmd=='original':
 if not shutil.which('bash'):raise SystemExit('Use Linux or WSL with Bash.')
 for k in range(3):
  if not Path(f'src{k}.mp4').exists():py('motion',k)
 py('intro')
 os.environ['PYTHONPATH']=str(root/'src')
 os.environ['PT_PYTHON']=sys.executable
 run('bash',root/'src/finish.sh')
elif cmd=='derivatives':py('reels',0,1)
else:raise SystemExit('Use verify, check, cards, art, original or derivatives')
