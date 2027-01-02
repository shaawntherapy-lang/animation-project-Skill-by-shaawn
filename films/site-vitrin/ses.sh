#!/bin/bash
# ses.sh: müzik (ElevenLabs, $W/muzik.mp3) + earshot efektleri, her ses ekrandaki bir olaya ait. Çıktı: $W/ses.wav (31,2 sn)
W=${W:-/home/user/sitefilm}; S=$W/s; mkdir -p $S
e(){ [ -f $S/$1.wav ] || earshot make --sound $2 --seed $3 -o $S/$1.wav >/dev/null; }
e su splash/plunge 3; e tik click/mouse 2; e dok tap/fingertip 5; e ruz whoosh/airy 4; e kay swipe/hand 2; e say next/page 3; e cam tick/glass 2; e aga tick/wood 4
python3 - "$W" <<'P'
import subprocess,sys,json,re
W=sys.argv[1];S=W+'/s/'
def ilk(f):
    import wave,struct
    r=subprocess.run(['ffmpeg','-v','error','-i',S+f+'.wav','-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout
    a=struct.unpack('<%dh'%(len(r)//2),r);m=max(map(abs,a));return m/32768,next(i for i,x in enumerate(a) if abs(x)>m*.35)/48000
# (ses, an, tepe dBFS, sol-sağ)
O=[('su',.53,-9,0)]
for t in(2.4,4.8,7.2,9.6,13.2,25.2,27):O+=[('tik',t,-15,.1),('dok',t+.02,-17,-.1)]
O+=[('ruz',t,-22,0)for t in(2.95,5.3,7.85)]+[('say',9.72,-20,0),('say',13.3,-24,0)]+[('kay',t,-26,0)for t in(14.15,19.2,24)]
O+=[('cam',15.03,-21,-.3),('cam',16.23,-21,0),('cam',17.43,-21,.3)]+[('aga',19.95+i*.6,-27,-.5+.2*i)for i in range(6)]
g={f:ilk(f)for f in{o[0]for o in O}};inp=['-i',W+'/muzik.mp3'];fl=['[0:a]aresample=48000,adelay=30:all=1,volume=-3dB,afade=t=out:st=29.6:d=1.6[m]'];ad='[m]'
for i,(f,t,db,p)in enumerate(O,1):
    pk,a=g[f];v=10**(db/20)/pk;d=max(0,int((t-a)*1000));inp+=['-i',S+f+'.wav'];fl.append(f"[{i}:a]aresample=48000,pan=stereo|c0={min(1,1-p):.2f}*c0|c1={min(1,1+p):.2f}*c0,volume={v:.4f},adelay={d}:all=1[e{i}]");ad+=f'[e{i}]'
fl.append(f"{ad}amix={len(O)+1}:normalize=0:duration=longest,apad,atrim=0:31.2,alimiter=limit=0.82:level=0[o]")
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fl),'-map','[o]','-ar','48000',W+'/ses.wav'],check=True)
P
