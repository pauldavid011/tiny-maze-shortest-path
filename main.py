B=open;from os import*
d,o=[getenv(f'MAKEFUN_{x}PUT_DIR',f'/{x.lower()}put')+'/'for x in('IN','OUT')];f,=listdir(d)
L=B(d+f).read().split();n=lambda:int(L.pop(0));o=B(o+f[:-2]+'out','w');n()
while L:
 r=n();w=n()+1;m='#'.join(L[:r])+'#'*w;L=L[r:];d={m.index('S'):0};q=[*d]
 for p in q:
  for x in(-1,1,-w,w):
   if m[y:=p+x]!='#'and y not in d:d[y]=d[p]+1;q+=y,
 print(d.get(m.index('E'),-1),file=o)