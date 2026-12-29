import subprocess,re,os
os.chdir('/home/user/tas2/ses'); G=25.2; SON=35.4
VO=[(1.2,.20,3.40),(5.5,3.64,7.14),(10.2,7.45,10.56),(13.95,10.60,12.34),(16.4,12.5,14.14),(18.5,14.4,16.3),(24.75,16.5,17.24)]
f=["[0:a]aresample=48000,volume=-1dB,volume='1-0.5*clip((t-26.2)/0.8,0,1)':eval=frame,afade=t=in:d=0.4[m0]"]; n=[]
for i,(t,a,b) in enumerate(VO): f.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.03,afade=t=out:st={b-a-.08:.3f}:d=0.08,adelay={int(t*1000)}:all=1[v{i}]"); n.append(f'[v{i}]')
f.append("[2:a]aresample=48000,adelay=22400:all=1[v9]"); n.append('[v9]')
f.append(''.join(n)+f'amix={len(n)}:normalize=0:duration=longest,highpass=70,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160:makeup=1.6,volume=3.5dB,aformat=channel_layouts=stereo,apad=whole_dur=37,asplit[vo][sc]')
f.append('[m0]equalizer=f=2600:t=q:w=1:g=-2.5[m1];[m1][sc]sidechaincompress=threshold=0.025:ratio=3:attack=60:release=420[m]')
K=[9.3,9.65,10.0,10.35,10.7]; O=[12.5,12.95,13.45,13.9,14.8]
S=[('g/ruz',0,-7,16.2,.8,2.6),('g/kanat',5.6,-20,1.6,.05,.5),('g/kanat',19.55,-19,1.6,.05,.6)]+[('g/surt',t-.05,-17-i%2,.9,.08,.35) for i,t in enumerate(K)]+[(('f/toz1','f/toz2')[i%2],t+.2,-12,.4,.01,.1) for i,t in enumerate(K)]+[(('g/o1','g/o3','g/o1','g/o3','g/o2')[i],t-.02,(-11,-11,-12,-11,-7)[i],1.0 if i<4 else 2.2,.004,.35) for i,t in enumerate(O)]+[('g/otus',17.7,-9,3.2,.15,.5),('g/otus',21.0,-15,3.2,.2,.8),('f/parilti',21.1,-15,3.9,1.2,1.6)]
inp=['-i','m1.mp3','-i','v.mp3','-i','en.mp3']; m=['[vo]','[m]']
for j,(k,t,g,d,a,b) in enumerate(S): inp+=['-i',f'{k}.wav']; f.append(f'[{j+3}:a]atrim=0:{d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,afade=t=in:d={a},afade=t=out:st={d-b}:d={b},adelay={int(t*1000)}:all=1[s{j}]'); m.append(f'[s{j}]')
LO='/home/user/logo/ses/'; k0=len(S)+3; inp+=['-i',LO+'en2.mp3','-i',LO+'slogan.mp3','-i',LO+'fil1.mp3','-i',LO+'damla.mp3','-i',LO+'muz2.mp3']
f.append(f'[{k0}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int((G+3.78)*1000)}:all=1[lb];[{k0+1}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0.1:1.85,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=1.55:d=0.2,adelay={int((G+6.4)*1000)}:all=1[ls];[lb][ls]amix=2:normalize=0,highpass=75,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-24dB:ratio=2.6:attack=6:release=120:makeup=6,volume=-1dB,asplit[l1][l2];[l2]aecho=0.8:0.5:90|170|260:0.22|0.14|0.08,highpass=300,volume=0.3[l3]')
f.append(f'[{k0+2}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=180,volume=13dB,afade=t=in:d=0.3,afade=t=out:st=3.4:d=1.2,adelay={int(G*1000)}:all=1[l4];[{k0+3}:a]aresample=48000,aformat=channel_layouts=stereo,volume=6dB,adelay={int((G+4.54)*1000)}:all=1[l5]')
f.append(f'[{k0+4}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=5.45:9.2,asetpts=PTS-STARTPTS,highpass=300,volume=0.5,afade=t=in:d=0.08,afade=t=out:st=2:d=1.6,adelay={int((G+7.95)*1000)}:all=1[l6]'); m+=['[l6]','[l1]','[l3]','[l4]','[l5]']
f.append(''.join(m)+f'amix={len(m)}:normalize=0:duration=longest,atrim=0:{SON},afade=t=out:st={SON-1}:d=1[x]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[x]','-ar','48000','ham.wav'],check=True)
def olc(a):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',a,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+)',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
g=-14-olc('ham.wav')[0]
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','ham.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=4:release=90,aresample=48000','-ar','48000','son.wav'],check=True); i,p=olc('son.wav'); print(round(g,2),i,p); g+=-14-i
