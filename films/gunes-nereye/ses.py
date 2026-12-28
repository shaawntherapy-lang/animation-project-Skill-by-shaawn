# anlatım + müzik + efekt -> ses/mix.wav (36 sn)
import numpy as np,subprocess as sp
SR=48000; D=36.0; N=int(D*SR)
def oku(p,af='anull'):
    b=sp.run(['ffmpeg','-v','error','-i',p,'-af',af,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(b,np.float32).reshape(-1,2).copy()
db=lambda x:10**(x/20)
def rms(a):
    e=np.convolve((a**2).mean(1),np.ones(4800)/4800,'same'); return 10*np.log10(np.percentile(e,95)+1e-12)
def zarf(a,g,c):
    n=len(a); g=min(int(g*SR),n); c=min(int(c*SR),n); a=a.copy()
    if g: a[:g]*=np.sin(np.linspace(0,np.pi/2,g))[:,None]
    if c: a[-c:]*=np.cos(np.linspace(0,np.pi/2,c))[:,None]
    return a
def koy(M,a,t,g=1.,pan=0):
    i=int(t*SR); a=a*g*np.array([1-max(0,pan),1+min(0,pan)]); k=max(0,-i); a=a[k:]; i=max(i,0); a=a[:max(0,N-i)]; M[i:i+len(a)]+=a
SES="highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4500:t=q:w=1:g=1.5,acompressor=threshold=-34dB:ratio=2.8:attack=8:release=200:makeup=2"
v=oku('ses/tr3.mp3',SES); ad=oku('ses/ad1.mp3',SES); V=np.zeros((N,2),np.float32)
HV=-19.5
for a,b,k in ((.0,2.95,1.5),(3.05,5.45,5.6),(5.58,9.65,8.5),(9.80,12.85,11.0),(12.93,16.24,11.7)):
    p=zarf(v[int(a*SR):int(b*SR)],.03,.12); koy(V,p,a+k,db(HV-rms(p)))
p=zarf(ad,.03,.10); koy(V,p,31.2,db(HV-rms(p)))
kuru=V.copy()
for g,s in ((-15,.047),(-19,.083),(-23,.127)): V[int(s*SR):]+=kuru[:-int(s*SR)][:,::-1]*db(g)
# müzik: seviyeyi yavaşça dengele, konuşurken geri çek
m=oku('ses/muz1.mp3','dynaudnorm=f=900:g=11:p=0.5:m=5:b=1')[:N]; m=np.pad(m,((0,N-len(m)),(0,0))); m*=db(-21.5-rms(m))
e=np.sqrt(np.convolve((kuru**2).mean(1),np.ones(2400)/2400,'same')); h=(e>db(-38)).astype(np.float32); K=int(.45*SR); w=np.hanning(2*K+1); w/=w.sum(); h=np.convolve(np.minimum(1,np.convolve(h[::48],np.ones(300),'same')),np.hanning(601)/np.hanning(601).sum(),'same'); h=np.repeat(h,48)[:N]; h=np.pad(h,(0,N-len(h)))
M=m*(1-h*(1-db(-6.5)))[:,None]
ek=np.zeros((N,2),np.float32)
o=oku('ses/ortam.mp3'); koy(ek,zarf(o[:int(12.8*SR)],1.2,3),0,db(-37-rms(o))); koy(ek,zarf(o[int(12.*SR):int(23.5*SR)],2,2.5),18.2,db(-40-rms(o)))
f=oku('ses/fener.mp3')[int(.55*SR):int(2.7*SR)]; gf=-29-rms(f)
def hiz(a,r): i=np.arange(0,len(a)-1,r); j=i.astype(int); q=(i-j)[:,None]; return (a[j]*(1-q)+a[j+1]*q).astype(np.float32)
for t,r,g,pn in ((5.0,.94,-1,-.3),(6.9,1,0,0),(8.35,1.06,-2,.25),(8.85,1.12,-3,-.35),(9.35,1.19,-3,.35),(9.85,1.26,-4,-.2),(10.3,1.335,-4,-.25),(10.75,1.414,-4,.3),(12.9,.75,2,0)): koy(ek,zarf(hiz(f,r),.05,.5),t-.35,db(gf+g),pn)
dm=oku('../logo/ses/damla.mp3'); koy(ek,dm,20.72-.50,db(-25-rms(dm)))
koy(ek,zarf(hiz(f,.84),.05,.6),20.5,db(gf-2))
q=oku('ses/vur.mp3','highpass=f=90'); en=np.convolve((q**2).mean(1),np.ones(480)/480,'same'); pk=[]; e2=en.copy()
for _ in range(3): i=int(e2.argmax()); pk.append(i); e2[max(0,i-9000):i+9000]=0
pk.sort(); print('vurus',[round(i/SR,2) for i in pk])
for i,t in zip(pk,(22.18,22.72,23.26)): p=zarf(q[max(0,i-2400):i+9000],.01,.08); koy(ek,p,t-.05,db(-27-rms(p)),-.12)
koy(ek,zarf(hiz(f,.62),.4,1.2),23.7,db(gf+1))
ku=oku('ses/kus.mp3'); koy(ek,zarf(ku[int(2*SR):int(11.4*SR)],2.2,.8),26.6,db(-31-rms(ku)))
X=V+M+ek; X[-int(.5*SR):]*=np.cos(np.linspace(0,np.pi/3,int(.5*SR)))[:,None]
print('konusma/zemin dB',[round(10*np.log10((kuru[int(a*SR):int(b*SR)]**2).mean()/((M+ek)[int(a*SR):int(b*SR)]**2).mean()),1) for a,b in ((1.6,4),(8.8,10.7),(14.2,17.8),(20.9,23.5),(24.7,28),(31.4,33.6))])
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_f32le','ses/ham.wav'],input=X.astype(np.float32).tobytes(),check=True)
