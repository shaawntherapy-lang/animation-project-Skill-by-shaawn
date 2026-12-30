import subprocess,re
F='/home/user/tas2/ses/f/'
# dosya, an (tepe), dB, tepe konumu, filtre
S=[('w2.wav',.10,-13,.05,'lowpass=5000'),('sw.wav',.16,-13,.29,''),('sw.wav',.22,-15,.29,'asetrate=52000'),('sw.wav',.28,-15,.29,'asetrate=44000'),
('ris.wav',1.98,-11,1.34,'lowpass=7000'),('w1.wav',2.0,-6,.20,''),('puf.wav',2.04,-9,.07,''),
('cam.wav',2.50,-3,.0,''),(F+'tas1.wav',2.50,-14,0,'highpass=120'),('ham_164596_2104797.mp3',2.52,-13,.05,'atrim=0:1.1,afade=t=out:st=0.5:d=0.6,highpass=250'),('sw.wav',2.62,-17,.29,''),('sw.wav',2.74,-18,.29,'asetrate=53000'),
('ris.wav',3.98,-12,1.34,'asetrate=54000'),('w1.wav',4.0,-7,.20,'asetrate=44000'),('par.wav',4.06,-20,.34,''),
('sw.wav',4.36,-15,.29,''),('sw.wav',4.5,-16,.29,'asetrate=45000'),('cim.wav',4.35,-22,.37,'lowpass=6000'),
('w1.wav',5.97,-5,.20,'asetrate=52000'),('cim.wav',5.95,-9,.37,'lowpass=8000'),('w2.wav',6.02,-9,.05,''),
('cuval.wav',6.50,-3,.02,''),('bum.wav',6.51,-6,.13,''),(F+'agir1.wav',6.50,-12,0,'atrim=0:0.6,lowpass=900,afade=t=out:st=0.3:d=0.3'),('puf.wav',6.56,-5,.07,''),('puf.wav',6.66,-10,.07,'asetrate=38000'),('sw.wav',6.62,-16,.29,''),
('ris.wav',8.0,-10,1.34,'lowpass=6000'),('w1.wav',8.0,-9,.20,'asetrate=40000,lowpass=5000'),('par.wav',8.45,-17,.34,''),('par.wav',8.75,-20,.34,'asetrate=42000')]
inp=['-i','m.mp3','-i','/home/user/logo/ses/muz2.mp3']; f=['[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=-2dB,asplit[a][b];[b]atrim=7.9:8.6,asetpts=PTS-STARTPTS,aecho=0.8:0.8:110|230|370|540:0.5|0.38|0.26|0.18,volume=-5dB,adelay=7900:all=1[r];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=5.45:9.2,asetpts=PTS-STARTPTS,highpass=200,volume=-8dB,afade=t=in:d=0.05,adelay=8020:all=1[l]']; m=['[a]','[r]','[l]']
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
for j,(p,t,g,pk,x) in enumerate(S):
    sr=re.search(r'asetrate=(\d+)',x); k=48000/int(sr[1]) if sr else 1; bas=t-pk*k; kes=max(0,-bas); inp+=['-i',p]; x2=x+',' if x else ''
    f.append(f'[{j+2}:a]aresample=48000,{x2}aresample=48000,aformat=channel_layouts=stereo,atrim={kes},asetpts=PTS-STARTPTS,volume={g}dB,adelay={int(max(0,bas)*1000)}:all=1[s{j}]'); m.append(f'[s{j}]')
f.append(''.join(m)+f'amix={len(m)}:normalize=0:duration=longest,atrim=0:10,afade=t=out:st=9.3:d=0.7[x]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[x]','-ar','48000','ham.wav'],check=True)
def olc(a):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',a,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+)',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
g=-14-olc('ham.wav')[0]
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','ham.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=4:release=90,aresample=48000','-ar','48000','son.wav'],check=True); i,p=olc('son.wav'); print(round(g,2),i,p); g+=-14-i
