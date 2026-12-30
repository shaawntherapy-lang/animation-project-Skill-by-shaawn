# yeni açılış (r/, 5,13 sn) + eski filmin 3. saniyesinden sonrası (p/ + q/) + ses
import subprocess,glob,sys
O=sys.argv[1]; BAS=188
n=lambda f:int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
R=sorted(glob.glob('r/*.mkv')); assert sum(map(n,R))==308,[n(f) for f in R]
P=[(f,0,n(f)) for f in R]; c=BAS
for a,f in sorted((int(f[2:6]),f) for f in glob.glob('q/*.mkv')):
    k=n(f)
    if a+k<=BAS: continue
    if a>c: P.append((None,c,a))
    P.append((f,max(0,BAS-a),k)); c=a+k
if c<1500: P.append((None,c,1500))
b=sum(p[0] is None for p in P); i=['-i','log/temel.mkv']; F=[f'[0:v]split={b}'+''.join(f'[t{j}]' for j in range(b))]; t=0;k=1;L=''
for j,(f,x,y) in enumerate(P):
    if f: i+=['-i',f]; s=f'[{k}:v]'; k+=1
    else: s=f'[t{t}]'; t+=1
    F.append(f'{s}trim=start_frame={x}:end_frame={y},setpts=PTS-STARTPTS[v{j}]'); L+=f'[v{j}]'
F.append(L+f'concat=n={len(P)}:v=1,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709,format=yuv420p[v]')
subprocess.run(['ffmpeg','-v','error','-y',*i,'-i','ses/son2.wav','-filter_complex',';'.join(F),'-map','[v]','-map',f'{k}:a','-r','60','-c:v','libx264','-preset','veryfast','-crf','15','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-t','27',O],check=True)
