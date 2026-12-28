from fontTools.ttLib import TTFont
from fontTools.merge import Merger
import os
D='fnt/fontsource-barlow-condensed-6.0.1/package/files/barlow-condensed-'
for w in('300','400','500'):
    fs=[]
    for s in('latin','latin-ext'):
        f=TTFont(D+f'{s}-{w}-normal.woff2'); f.flavor=None; p=f'fnt/{s}-{w}.ttf'; f.save(p); fs.append(p)
    m=Merger().merge(fs); m.save(f'fnt/bc{w}.ttf'); c=m.getBestCmap(); print(w,[ch for ch in 'İĞŞÇÖÜIığşçöü’·' if ord(ch) not in c])
