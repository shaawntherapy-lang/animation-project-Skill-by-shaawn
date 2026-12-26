"""Özgün müzik ve ses: tamamen kodla. Isparta = kanun benzeri hicaz, Jeju = gayageum benzeri pentatonik, final = ikisi birlikte."""
import numpy as np, wave, sys
SR = 48000; T = 394/24+.6; n = int(T*SR); L = np.zeros(n); Rr = np.zeros(n); wetL = np.zeros(n); wetR = np.zeros(n); rng = np.random.default_rng(3)
def add(x, t, g=1, pan=0, wet=.35):
    i = int(t*SR); x = x[:max(0, n-i)]*g; a = (pan+1)*np.pi/4; l, r = np.cos(a)*x, np.sin(a)*x
    L[i:i+len(x)] += l; Rr[i:i+len(x)] += r; wetL[i:i+len(x)] += l*wet; wetR[i:i+len(x)] += r*wet
f = lambda m: 440*2**((m-69)/12)
def lp(x, fc):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X/(1+(q/fc)**4)**.5, len(x))
def hp(x, fc): return x-lp(x, fc)
def pluck(m, d=2.2, bright=.5, damp=.996, bend=0):
    """Karplus-Strong tel; bend: gayageum'daki gibi perde titretme (yarım ton)."""
    N = int(d*SR); p = SR/f(m); k = int(p); e = rng.uniform(-1, 1, k); e = lp(np.tile(e, 3), 1500+9000*bright)[k:2*k]; y = np.zeros(N+k); y[:k] = e
    for i in range(k, N+k, k-1):
        j = min(i+k-1, N+k); s = y[i-k:j-k]; s2 = np.concatenate([[y[i-k-1] if i > k else 0], s[:-1]]); y[i:j] = damp*(.5*s+.5*s2)
    y = y[:N]
    if bend:
        t = np.arange(N)/SR; ph = np.arange(N)+SR*.0009*bend*(1-np.cos(2*np.pi*5*t))*np.clip((t-.12)*4, 0, 1)*np.exp(-t*1.2); y = np.interp(ph, np.arange(N), y)
    y *= np.minimum(1, np.arange(N)/60)*np.minimum(1, (N-np.arange(N))/4000); return y/np.abs(y).max()
def kanun(m, t, g, pan=-.2): add(pluck(m, 1.8, .8, .9945), t, g, pan); add(pluck(m+.06, 1.8, .7, .9945), t+.008, g*.6, pan+.15)
def gaya(m, t, g, pan=.25, b=1): add(pluck(m, 2.4, .35, .9965, b), t, g, pan, .45)
def pad(ms, t, d, g):
    N = int(d*SR); x = np.arange(N)/SR; y = np.zeros(N)
    for m in ms:
        for c in (-.05, 0, .05):
            for h, a in ((1, 1), (2, .35), (3, .12)): y += a*np.sin(2*np.pi*f(m+c)*h*x+rng.uniform(0, 6.3))
    e = np.sin(np.pi*np.clip(x/d, 0, 1))**.7; add(lp(y, 1400)*e/len(ms), t, g, 0, .5)
def bell(m, t, g, pan=0): x = np.arange(int(3*SR))/SR; add(sum(a*np.sin(2*np.pi*f(m)*h*x)*np.exp(-x*k) for h, a, k in ((1, 1, 1.6), (2.76, .4, 3), (5.4, .15, 6))), t, g, pan, .8)
def drum(t, g): x = np.arange(int(.5*SR))/SR; add(np.sin(2*np.pi*(62*x+5*(1-np.exp(-x*30))))*np.exp(-x*9)+.12*lp(rng.normal(size=len(x)), 2500)*np.exp(-x*45), t, g, 0, .25)
def noise(d, lo, hi_, env): N = int(d*SR); return hp(lp(rng.normal(size=N), hi_), lo)*env(np.linspace(0, 1, N))
def plop(t, g, f0=520):
    x = np.arange(int(.35*SR))/SR; add(np.sin(2*np.pi*np.cumsum(f0+900*np.clip(x-.02, 0, .12)/.12)/SR)*np.exp(-x*17)*np.minimum(1, x*400), t, g, 0, .9)
# ortam: rüzgâr, su
add(noise(T, 150, 900, lambda u: .5+.5*np.sin(u*19)**2), 0, .035, 0, .2)
add(noise(3.4, 400, 3800, lambda u: np.sin(np.pi*u)**2), 4.6, .05, .1, .3)             # sahil
add(noise(1.5, 250, 5000, lambda u: u**3*(1-u)**.35*2), 2.25, .13, 0, .5)              # damlaya giriş
add(noise(1.0, 300, 4500, lambda u: (1-u)**2*np.minimum(1, u*8)), 9.95, .09, 0, .5)    # damladan çıkış
# giriş: cam çanlar
for m, t, p in ((74, .25, -.3), (81, .95, .3), (78, 1.6, -.1), (86, 2.2, .2)): bell(m, t, .10, p)
pad((50, 57, 62), 0, 4.2, .07)
# Isparta: hicaz (re)
b = .30; seq = [62, 66, 67, 69, 70, 69, 67, 66, 69, 67, 66, 63]; t0 = 3.05
for i, m in enumerate(seq): kanun(m+(12 if i in (4,) else 0)*0, t0+i*b, .20 if i % 3 else .27, -.25+.04*i)
for i in range(0, 12, 3): kanun(50 if i % 6 == 0 else 57, t0+i*b, .16, -.1); drum(t0+i*b, .26)
pad((50, 57, 66), 2.9, 4.2, .08)
# Jeju: pentatonik (re-mi-sol-la-si)
t1 = 6.85
for m, t, g in ((74, 0, .26), (71, .45, .2), (69, .75, .2), (67, 1.2, .24), (69, 1.65, .2), (74, 1.95, .24), (76, 2.4, .26), (79, 2.85, .2)): gaya(m, t1+t, g)
for t in (0, 1.2, 2.4): gaya(50, t1+t, .2, 0, 0); drum(t1+t, .20)
pad((55, 62, 67, 71), 6.4, 4.6, .08)
# düşüş, damla, final
IMP = (272+4)/24; plop(IMP, .55); plop(IMP+.17, .2, 760); drum(IMP, .5)
pad((50, 57, 62, 66, 69), IMP-.1, T-IMP+.1, .11)
for i, (m, w) in enumerate(((62, 0), (69, 1), (66, 0), (74, 1), (69, 0), (78, 1), (74, 0), (81, 1))):
    (gaya if w else kanun)(m, IMP+.45+i*.36, .20)
kanun(62, IMP+3.5, .22); gaya(74, IMP+3.52, .22); gaya(50, IMP+3.5, .2, 0, 0); bell(86, IMP+3.5, .08)
# yankı
q = np.arange(int(2.6*SR))/SR
for w, d in ((wetL, L), (wetR, Rr)):
    ir = lp(rng.normal(size=len(q)), 5200)*np.exp(-q*2.6)*np.minimum(1, q*60); ir /= np.sqrt((ir**2).sum()); N = 1 << int(np.ceil(np.log2(n+len(ir)))); d += hp(np.fft.irfft(np.fft.rfft(w, N)*np.fft.rfft(ir, N), N)[:n], 140)*.55
x = np.stack([L, Rr], 1); x *= .8/np.abs(x).max(); x = np.tanh(x*1.3)/np.tanh(1.3); fo = int(.9*SR); x[-fo:] *= np.linspace(1, 0, fo)[:, None]**1.5
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32000*.88).astype("<i2").tobytes()); w.close()
