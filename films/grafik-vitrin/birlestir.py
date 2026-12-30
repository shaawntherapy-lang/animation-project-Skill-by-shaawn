# temel film (p/, 4 ara kare) + hızlı geçişler (q/, 10 ara kare) + ses
import subprocess,glob,sys
O=sys.argv[1]; q=sorted((int(f[2:6]),f) for f in glob.glob('q/*.mkv')); n=lambda f:int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i log/l.txt -c copy log/temel.mkv',shell=True,check=True)
P=[];c=0
for a,f in q:
    if a>c:P.append((c,a,None))
    k=n(f);P.append((0,k,f));c=a+k
if c<1500:P.append((c,1500,None))
b=sum(p[2] is None for p in P); i=['-i','log/temel.mkv']; F=[f'[0:v]split={b}'+''.join(f'[t{j}]' for j in range(b))]; t=0;k=1;L=''
for j,(x,y,f) in enumerate(P):
    if f: i+=['-i',f]; F.append(f'[{k}:v]setpts=PTS-STARTPTS[v{j}]'); k+=1
    else: F.append(f'[t{t}]trim=start_frame={x}:end_frame={y},setpts=PTS-STARTPTS[v{j}]'); t+=1
    L+=f'[v{j}]'
F.append(L+f'concat=n={len(P)}:v=1,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709,format=yuv420p[v]')
subprocess.run(['ffmpeg','-v','error','-y',*i,'-i','ses/son.wav','-filter_complex',';'.join(F),'-map','[v]','-map',f'{k}:a','-r','60','-c:v','libx264','-preset','veryfast','-crf','15','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-t','25',O],check=True)
