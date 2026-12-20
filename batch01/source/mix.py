import sys,subprocess as sp
from pathlib import Path
PARENT=Path(__file__).resolve().parents[1]
Path('exports').mkdir(exist_ok=True)
def mix(i,n,marks,starts=None):
 a=PARENT/'voice'/(n+'.wav')
 starts=starts or [0,3,6,9,12,15,18,21]
 parts=[]
 for j,(x,y) in enumerate(zip(marks,marks[1:])):
  parts.append(f'[1:a]atrim=start={x}:end={y},asetpts=PTS-STARTPTS,atempo=1.05,adelay={round(starts[j]*1000)}:all=1[a{j}]')
 filters=';'.join(parts)+';'+''.join('[a%d]'%j for j in range(len(parts)))+f'amix=inputs={len(parts)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=8,apad[out]'
 sp.run(['ffmpeg','-y','-loglevel','error','-i',f'{n}.mp4','-i',a,'-filter_complex',filters,'-map','0:v','-map','[out]','-c:v','copy','-ar','48000','-c:a','aac','-b:a','160k','-t',str(starts[-1]),'-movflags','+faststart','exports/'+n+'.mp4'],check=True)
if __name__=='__main__':
 mix(0,'Gears',[.27,2.65,5.85,8.05,9.87,12.94,15.42,18.5])
 mix(1,'Dashboard',[.24,2.9,5.45,7.62,10.76,14.06,18.27,20.95],[0,2.9,5.8,8.48,11.62,14.95,18.87,21])
 mix(2,'Quiz',[.22,1.77,3.71,8.1,12.1,16.85],[0,2.73,5.82,10,14,19])
 mix(3,'Speaker',[.25,2.77,5.68,8.7,11.25,13.25,15.83,18.825])
 mix(4,'Duplicates',[.21,2.85,6.57,8.78,11.45,16.65,19.1,21.65],[0,2.55,6.32,8.57,11.22,16.25,18.72,21])
 mix(5,'Calendar',[.24,3.42,6.51,9.89,13.48,17.95],[0,3.2,6.28,10,14,19])