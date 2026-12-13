from glob import*
i=glob('/input/*')[0]
a=open(i).read().split()[1:];o=''
while a:
 R,C=map(int,a[:2]);a=a[2:];w=C+2
 g='#'*w+'##'.join(a[:R])+'#'*w;a=a[R:]
 s={g.index('S'):0};q=[*s]
 for x in q:
  for n in x-1,x+1,x-w,x+w:
   if g[n]>'#'and n not in s:s[n]=s[x]+1;q+=n,
 o+=f"{s.get(g.index('E'),-1)}\n"
open('/output/'+i[7:-2]+'out','w').write(o)
