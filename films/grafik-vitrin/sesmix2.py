import subprocess,re
F='/home/user/tas2/ses/f/'
# dosya, an (tepe), dB, tepe konumu, filtre
O='/home/user/on/ses/'; W1,W2,SW,BUM,PAR,RIS,PUF,CUV=[O+x+'.wav' for x in 'w1 w2 sw bum par ris puf cuval'.split()]
S=[]; KAY=0
A=lambda f,t,g,pk=0,x='':S.append((f,t+KAY,g,pk,x))
A(BUM,.12,-15,.13); A(SW,.1,-15,.29)
for i in range(11): A('pop1.mp3',.32+i*.035,-15,.004,f'asetrate={42000+i*1500}')
for i in range(9): A('tik.wav',.68+i*.035,-15,.01,f'asetrate={44000+i*1200}')
for i in range(5): A('pop1.mp3',.95+i*.035,-15,.004,f'asetrate={48000+i*2000}')
for i in range(6): A(SW,1.25+i*.5+.02,-15-(i%2),.29,f'asetrate={50000 if i%2 else 45000}')
A(W1,4.82,-5,.2); A(SW,4.72,-8,.29)
KAY=2
# 2 renk kartları
for t in (3,4,5): A(PAR if 0 else 'kagit.wav',t+.02,-9,.11); A('kagit.wav',t+.12,-12,.11,'asetrate=42000'); A('kart.wav',t+.2,-9,.01)
for t in (4,5): A(SW,t-.02,-12,.29,'asetrate=44000')
# 3 sohbet
A('pop1.mp3',5.92,-9,.004,'asetrate=38000'); A(W1,6.25,-11,.2,'asetrate=52000')
for t in (6.35,7.1): A('tik.wav',t,-8,.01)
for t in (6.52,7.5): A('pop1.mp3',t,-10,.004)
A(PAR,6.5,-22,.34); A(PAR,7.4,-22,.34); A(SW,6.95,-12,.29)
# 4 şipşak
for i in range(4): A('dekl.mp3',8+i*.5,-5,.02); A('kart.wav',8.12+i*.5,-10,.01)
A(BUM,8.0,-11,.13); A(W2,9.95,-9,.05)
# 5 telefon
for t in (10.75,11.5,12.25): A(SW,t+.02,-10,.29,'asetrate=50000'); A('tik.wav',t-.1,-6,.01)
A(W1,12.97,-9,.2)
# 6 makine
for t in (13,14,15): A('tik.wav',t+.04,-5,.01,'asetrate=30000'); A('cark.wav',t+.05,-11,0,'atrim=0.9:1.42,asetpts=PTS-STARTPTS,atempo=1.0'); A('zil.wav',t+.5,-15,0,'afade=t=out:st=0.35:d=0.4,atrim=0:0.75'); A('para.wav',t+.52,-17,.05,'atrim=0:0.6,afade=t=out:st=0.3:d=0.3')
A(CUV,15.52,-9,.02)
# 7 düz renk
A(BUM,16.0,-8,.13); A(W1,16.0,-7,.2); A(BUM,17.0,-10,.13); A(W1,17.0,-8,.2,'asetrate=52000')
for b in (16,17):
    for j in range(8): A('pop1.mp3',b+.2+j*.045,-16,.004,f'asetrate={40000+j*2500}')
A('cam.wav',17.3,-12,.23)
# 8 biniş kartı
for i in range(3): A(SW,17.95+i*.75,-11,.29,'asetrate=43000'); A('kagit.wav',18.02+i*.75,-6,.11); A(BUM,18.1+i*.75,-17,.13)
# 9 kapanış
A(RIS,21.95,-13,1.34,'lowpass=7000'); A(W1,20.5,-9,.2,'asetrate=42000'); A(PAR,22.1,-15,.34)
for i in range(13): A('cam.wav',22.02+i*.03,-24+(i%3),.23,f'asetrate={44000+(i*37%9)*1500},highpass=300')
A(BUM,22.0,-10,.13)
inp=['-i','m2.wav']; f=['[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=-1dB,volume=\'if(lt(t,9.98),1.75,1)\':eval=frame[a]']; m=['[a]']
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
for j,(p,t,g,pk,x) in enumerate(S):
    sr=re.search(r'asetrate=(\d+)',x); k=48000/int(sr[1]) if sr else 1; bas=t-pk*k; kes=max(0,-bas); inp+=['-i',p]; x2=x+',' if x else ''
    f.append(f'[{j+1}:a]aresample=48000,{x2}aresample=48000,aformat=channel_layouts=stereo,atrim={kes},asetpts=PTS-STARTPTS,volume={g}dB,adelay={int(max(0,bas)*1000)}:all=1[s{j}]'); m.append(f'[s{j}]')
f.append(''.join(m)+f'amix={len(m)}:normalize=0:duration=longest,atrim=0:27,afade=t=out:st=26.2:d=0.8[x]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[x]','-ar','48000','ham2.wav'],check=True)
def olc(a):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',a,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+)',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
g=-14-olc('ham2.wav')[0]
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','ham2.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=4:release=90,aresample=48000','-ar','48000','son2.wav'],check=True); i,p=olc('son2.wav'); print(round(g,2),i,p); g+=-14-i
