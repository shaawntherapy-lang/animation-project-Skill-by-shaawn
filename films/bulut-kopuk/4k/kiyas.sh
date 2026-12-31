# kiyas.sh klasör kare... : eski/yeni aynı kare farkı ve süre
cd $1; shift; for k in "$@"; do a=$(date +%s%N); ./film4k $k 1 1 120 > /tmp/e$k.$$; b=$(date +%s%N); ./film4h $k 1 1 120 > /tmp/y$k.$$; c=$(date +%s%N)
/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python -I - $k $$ $(( (b-a)/1000000 )) $(( (c-b)/1000000 )) <<'P'
import sys,numpy as np
k,p,a,b=sys.argv[1:]; S='/tmp/'
x=np.fromfile(S+'e'+k+'.'+p,np.uint8).astype(np.int16); y=np.fromfile(S+'y'+k+'.'+p,np.uint8).astype(np.int16); d=abs(x-y)
print(k,'ort fark %.3f'%d.mean(),'>12: %.4f%%'%(100*(d>12).mean()),'ms',a,b)
P
rm /tmp/[ey]$k.$$; done
