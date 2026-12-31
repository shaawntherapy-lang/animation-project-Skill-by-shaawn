import subprocess,re
F='/home/user/tas2/ses/f/'
# dosya, an (tepe), dB, tepe konumu, filtre
O='/home/user/on/ses/'; W1,W2,SW,BUM,PAR,RIS,PUF,CUV=[O+x+'.wav' for x in 'w1 w2 sw bum par ris puf cuval'.split()]
S=[]; KAY=0
A=lambda f,t,g,pk=0,x='':S.append((f,t+KAY,g,pk,x))
C=lambda k:5.6+.8*k
A(BUM,.12,-15,.13); A(SW,.1,-15,.29)
for i in range(11): A('pop1.mp3',.32+i*.035,-17,.004,f'asetrate={42000+i*1500}')
for i in range(9): A('tik.wav',.68+i*.035,-17,.01,f'asetrate={44000+i*1200}')
for i in range(5): A('pop1.mp3',.95+i*.035,-17,.004,f'asetrate={48000+i*2000}')
# parmak ve her görsel değişimi AYNI geçiş sesi, aynı aralık
for i in range(5): A(SW,1.6+.8*i,-13,.29,f'asetrate={40000 if i%2 else 43000}')
for k in range(27): A(SW,C(k),-10.5,.29,f'asetrate={40000 if k%2 else 43000}')
A(W1,C(0),-8,.2)
for k in (0,1,2,19,20,21,22): A('kagit.wav',C(k)+.03,-10,.11); A('kart.wav',C(k)+.2,-11,.01)
for k in (3,4): A('pop1.mp3',C(k)+.2,-10,.004); A('tik.wav',C(k)+.3,-10,.01)
for k in (5,6,7,8): A('dekl.mp3',C(k)+.02,-6,.02); A('kart.wav',C(k)+.2,-12,.01)
for k in (10,11,12): A('tik.wav',C(k)+.2,-8,.01)
for k in (13,14,15): A('tik.wav',C(k)-.18,-7,.01,'asetrate=30000'); A('zil.wav',C(k)+.23,-17,0,'afade=t=out:st=0.35:d=0.4,atrim=0:0.75')
A(CUV,C(15)+.2,-10,.02)
for k in (16,17,18):
    A(BUM,C(k),-12,.13)
    for j in range(8): A('pop1.mp3',C(k)+.1+j*.03,-19,.004,f'asetrate={40000+j*2500}')
A('cam.wav',C(17)+.25,-14,.23); A('cam.wav',C(18)+.25,-16,.23,'asetrate=52000')
for k in (23,24,25): A('kagit.wav',C(k)+.05,-7,.11); A(BUM,C(k)+.15,-18,.13)
A(W1,C(26),-11,.2,'asetrate=42000'); A(RIS,C(28)-.05,-14,1.34,'lowpass=7000')
A(BUM,C(28),-10,.13); A(SW,C(28),-10,.29); A(PAR,C(29),-15,.34)
for i in range(13): A('cam.wav',C(28)+.08+i*.03,-24+(i%3),.23,f'asetrate={44000+(i*37%9)*1500},highpass=300')
inp=['-i','m75.mp3']; f=['[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=-1dB,volume=\'if(lt(t,5.5),1.8,1)\':eval=frame[a]']; m=['[a]']
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
for j,(p,t,g,pk,x) in enumerate(S):
    sr=re.search(r'asetrate=(\d+)',x); k=48000/int(sr[1]) if sr else 1; bas=t-pk*k; kes=max(0,-bas); inp+=['-i',p]; x2=x+',' if x else ''
    f.append(f'[{j+1}:a]aresample=48000,{x2}aresample=48000,aformat=channel_layouts=stereo,atrim={kes},asetpts=PTS-STARTPTS,volume={g}dB,adelay={int(max(0,bas)*1000)}:all=1[s{j}]'); m.append(f'[s{j}]')
f.append(''.join(m)+f'amix={len(m)}:normalize=0:duration=longest,atrim=0:32,afade=t=out:st=31.2:d=0.8[x]')
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[x]','-ar','48000','ham3.wav'],check=True)
def olc(a):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',a,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+)',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
g=-14-olc('ham3.wav')[0]
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','ham3.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=4:release=90,aresample=48000','-ar','48000','son3.wav'],check=True); i,p=olc('son3.wav'); print(round(g,2),i,p); g+=-14-i
