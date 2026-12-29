import json,subprocess
VO=json.load(open('vo.json')); D=26.1
f=["[0:a]atrim=2.0:36,asetpts=PTS-STARTPTS,aresample=48000,volume=-2.5dB,volume='1-0.45*clip((t-28.1)/0.45,0,1)':eval=frame,afade=t=in:d=0.25[m0]"]
n=[]
for i,(t,a,b) in enumerate(VO):
    A=1
    if i==8: A,a,b=2,5.32,7.0   # 'Vücudunla uyum içinde.' yeni kayıt
    f.append(f"[{A}:a]atrim={max(0,a-.05):.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.03,afade=t=out:st={b-a-.03:.3f}:d=0.08,adelay={int(max(0,t-.05)*1000)}:all=1[v{i}]"); n.append(f'[v{i}]')
f.append(''.join(n)+f'amix={len(n)}:normalize=0:duration=longest,highpass=70,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160:makeup=1.6,volume=5.5dB,aformat=channel_layouts=stereo,apad=whole_dur=36,asplit[vo][sc]')
f.append('[m0]equalizer=f=2600:t=q:w=1:g=-2.5[m1];[m1][sc]sidechaincompress=threshold=0.025:ratio=3.2:attack=60:release=420[m]')
S=[('yaprak',3.75,-3),('yaprak',11.1,-8),('yaprak',15.35,-8),('yaprak',18.2,-4),('buhar',6.6,8),('tarla',11.3,-12),('tas',13.5,-9)]
inp=['-i','ses/m1.mp3','-i','ses/v1.mp3','-i','ses/son2.mp3']; m=['[vo]','[m]']
L={'buhar':4.8,'tarla':3.2,'tas':2.6}
for j,(k,t,g) in enumerate(S):
    inp+=['-i',(f'/home/user/bugday/ses/{k}.mp3' if k in('tarla','tas') else f'ses/{k}.mp3')]; d=L.get(k,3.6)
    f.append(f'[{j+3}:a]atrim=0:{d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,afade=t=in:d=0.35,afade=t=out:st={d-.9}:d=0.9,adelay={int(t*1000)}:all=1[s{j}]'); m.append(f'[s{j}]')
LO='/home/user/logo/ses/'; G=24.8; k0=len(S)+3; inp+=['-i',LO+'en2.mp3','-i',LO+'slogan.mp3','-i',LO+'fil1.mp3','-i',LO+'damla.mp3','-i',LO+'muz2.mp3']
f.append(f'[{k0}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int((G+3.78)*1000)}:all=1[lb];[{k0+1}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0.1:1.85,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=1.55:d=0.2,adelay={int((G+6.4)*1000)}:all=1[ls];[lb][ls]amix=2:normalize=0,highpass=75,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-24dB:ratio=2.6:attack=6:release=120:makeup=6,volume=-1dB,asplit[l1][l2];[l2]aecho=0.8:0.5:90|170|260:0.22|0.14|0.08,highpass=300,volume=0.3[l3]')
f.append(f'[{k0+2}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=180,volume=13dB,afade=t=in:d=0.3,afade=t=out:st=3.4:d=1.2,adelay={int(G*1000)}:all=1[l4];[{k0+3}:a]aresample=48000,aformat=channel_layouts=stereo,volume=6dB,adelay={int((G+4.54)*1000)}:all=1[l5]')
f.append(f'[{k0+4}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=5.45:9.2,asetpts=PTS-STARTPTS,highpass=300,volume=0.5,afade=t=in:d=0.08,afade=t=out:st=2:d=1.6,adelay={int((G+7.95)*1000)}:all=1[l6]')
m+=['[l6]','[l1]','[l3]','[l4]','[l5]']
f.append(''.join(m)+f'amix={len(m)}:normalize=0:duration=longest,atrim=0:35,afade=t=out:st=34:d=1[x]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[x]','-ar','48000','ses/ham.wav'],check=True)

def olc(a): 
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',a,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; import re; return float(re.findall(r'I:\s+(-?[\d.]+)',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
g=-14-olc('ses/ham.wav')[0]
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','ses/ham.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=4:release=90,aresample=48000','-ar','48000','ses/son.wav'],check=True); i,p=olc('ses/son.wav'); print(round(g,2),i,p); g+=-14-i
