import numpy as np,subprocess as sp
R=48000
def ac(f):
    return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
if __name__=='__main__':
    for n in('m1','m2'):
        a=ac(f'ses/{n}.mp3'); m=a.mean(1); print(n,len(a)/R,'rms/0.5s dB:',' '.join('%d'%(20*np.log10(np.sqrt((m[i:i+R//2]**2).mean())+1e-9)) for i in range(0,len(m),R//2)))
    for n in('klavye','tik','vus'):
        m=abs(ac(f'ses/{n}.mp3')).max(1); e=[m[i:i+480].max() for i in range(0,len(m),480)]; on=[i for i in range(3,len(e)) if e[i]>.12*max(e) and e[i]>2.2*max(e[i-3:i-1])]; print(n,len(m)/R,max(e),len(on),[round(i/100,2) for i in on][:40],'tepe',np.argmax(e)/100)
