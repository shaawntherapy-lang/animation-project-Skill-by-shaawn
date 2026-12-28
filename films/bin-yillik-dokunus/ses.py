# anlatım (kullanıcının kendi ses klonu) + müzik + gerçek ortam sesleri -> ses/mix.wav (36.4 sn)
import numpy as np,subprocess as sp,json
SR=48000; D=36.4; N=int(D*SR)
def oku(p,af='anull'):
    b=sp.run(['ffmpeg','-v','error','-i',p,'-af',af,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(b,np.float32).reshape(-1,2).copy()
db=lambda x:10**(x/20)
def rms(a): e=np.convolve((a**2).mean(1),np.ones(4800)/4800,'same'); return 10*np.log10(np.percentile(e,95)+1e-12)
def zarf(a,g,c):
    n=len(a); g=min(int(g*SR),n); c=min(int(c*SR),n); a=a.copy()
    if g: a[:g]*=np.sin(np.linspace(0,np.pi/2,g))[:,None]
    if c: a[-c:]*=np.cos(np.linspace(0,np.pi/2,c))[:,None]
    return a
def koy(M,a,t,g=1.,pan=0):
    i=int(t*SR); a=a*g*np.array([1-max(0,pan),1+min(0,pan)]); k=max(0,-i); a=a[k:]; i=max(i,0); a=a[:max(0,N-i)]; M[i:i+len(a)]+=a
SES="highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4500:t=q:w=1:g=1.5,acompressor=threshold=-34dB:ratio=2.8:attack=8:release=200:makeup=2"
v=oku('ses/tr1.mp3',SES); V=np.zeros((N,2),np.float32); HV=-19.5; Z=json.load(open('zaman.json'))
for n_,(a,b,t) in Z.items(): p=zarf(v[int(a*SR):int(b*SR)],.03,.10); koy(V,p,t,db(HV-rms(p)+(1.5 if n_=='b' else 0)))
kuru=V.copy()
for g,s in ((-16,.047),(-20,.083),(-24,.127)): V[int(s*SR):]+=kuru[:-int(s*SR)][:,::-1]*db(g)
m=oku('ses/muz.mp3','dynaudnorm=f=900:g=11:p=0.5:m=4:b=1')[int(.9*SR):]; m=m[:N]; m=np.pad(m,((0,N-len(m)),(0,0))); m*=db(-22-rms(m))
e=np.sqrt(np.convolve((kuru**2).mean(1),np.ones(2400)/2400,'same')); h=(e>db(-38)).astype(np.float32)
h=np.convolve(np.minimum(1,np.convolve(h[::48],np.ones(300),'same')),np.hanning(601)/np.hanning(601).sum(),'same'); h=np.repeat(h,48)[:N]; h=np.pad(h,(0,N-len(h)))
tt=np.arange(N)/SR; hb=np.clip((tt-6.0)/.6,0,1)*np.clip((9.6-tt)/1.2,0,1); M=m*((1-h*(1-db(-6.5)))*(1-hb*(1-db(-6))))[:,None]; ek=np.zeros((N,2),np.float32)
def hiz(a,r): i=np.arange(0,len(a)-1,r); j=i.astype(int); q=(i-j)[:,None]; return (a[j]*(1-q)+a[j+1]*q).astype(np.float32)
t=oku('ses/tarla.mp3','highpass=f=120'); koy(ek,zarf(t[:int(11.4*SR)],.8,1.8),0,db(-28.5-rms(t))); koy(ek,zarf(hiz(t[int(2*SR):int(5*SR)],1.25),.5,.9),9.3,db(-25-rms(t)),.2) # kameranın dibinden geçen başaklar
koy(ek,zarf(t[int(8*SR):int(14.8*SR)],1.2,1.2),10.6,db(-35-rms(t))); koy(ek,zarf(t[int(3*SR):int(9*SR)],1.2,2),23.6,db(-38-rms(t)))
d=oku('ses/tas.mp3','highpass=f=55'); gd=-27-rms(d); koy(ek,zarf(d[int(1*SR):int(7.2*SR)],1.4,1.6),17.2,db(gd))
# tanenin inişi ve düşen taneler: değirmen kaydının tıkırtılı üst bölümü
k=oku('ses/tas.mp3','highpass=f=2200'); koy(ek,zarf(k[int(8*SR):int(12.2*SR)],.6,1.2),17.9,db(-33-rms(k)))
w=oku('ses/cark.mp3','highpass=f=70'); gw=-26.5-rms(w); koy(ek,zarf(w[int(1*SR):int(10.2*SR)],2.2,.6)*np.linspace(.45,1,int(9.2*SR))[:,None]**1.2,27.3,db(gw))
X=V+M+ek; X[-int(.5*SR):]*=np.cos(np.linspace(0,np.pi/3,int(.5*SR)))[:,None]
print('konusma/zemin dB',[round(10*np.log10((kuru[int((t+.1)*SR):int((t+b-a-.2)*SR)]**2).mean()/((M+ek)[int((t+.1)*SR):int((t+b-a-.2)*SR)]**2).mean()),1) for a,b,t in Z.values()])
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_f32le','ses/ham.wav'],input=X.astype(np.float32).tobytes(),check=True)
