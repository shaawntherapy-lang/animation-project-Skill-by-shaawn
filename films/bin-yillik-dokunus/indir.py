import re,subprocess,sys
s=open('/root/.claude/projects/-home-user/031c2f8b-bf2e-5fc1-b753-b25e8a9c15b9.jsonl').read()[-3000000:]
for a in sys.argv[1:]:
    k,n=a.split('='); m=re.findall(r'https://storage\.googleapis\.com/xi-backend/[^"\\]*/'+k+r'/content\.mp3\?[^"\\]*',s)
    print(n,subprocess.run(['curl','-sSf','-m','40','-o',f'ses/{n}.mp3',m[-1]]).returncode if m else 'yok')
