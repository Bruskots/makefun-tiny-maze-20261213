import os
a=os.getenv('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(a)[0]
t=open(a+'/'+f).read().split()[::-1];p=t.pop
o=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write
for _ in[0]*int(p()):
 r=int(p());w=int(p())+1
 s='#'*w+'#'.join(p()for _ in[0]*r)
 q,z=map(s.find,'SE');q={q};v=q;d=0
 while q and z not in q:d+=1;q={n for x in q for n in(x-1,x+1,x-w,x+w)if s[n:n+1]>'#'}-v;v|=q
 o(f'{d*(z in q)or-1}\n')