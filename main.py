from glob import*
t=open(f:=glob('/input/*')[0]).read().split()[1:];o=''
while t:
 r,c=map(int,t[:2]);c+=2
 a='#'*-~c;g=a+'##'.join(t[2:r+2])+a;t=t[r+2:]
 d={g.find('S'):0};q=[*d]
 for p in q:
  for n in p-1,p+1,p-c,p+c:
   if g[n]>'#'and n not in d:d[n]=d[p]+1;q+=n,
 o+=f'{d.get(g.find("E"),-1)}\n'
open('/output/'+f[7:-3]+'.out','w').write(o)