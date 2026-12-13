import os
f,=os.listdir('/input')
t=open('/input/'+f).read().split()
o=open('/output/'+f[:-2]+'out','w')
for _ in' '*int(t.pop(0)):
 r,w=int(t.pop(0)),int(t.pop(0))+1
 s='#'.join(t.pop(0)for _ in' '*r)+'#'*w
 d={s.find('S'):0};q=list(d)
 for x in q:
  for n in x+1,x-1,x-w,x+w:
   if s[n]!='#'and n not in d:d[n]=d[x]+1;q+=n,
 print(d.get(s.find('E'),-1),file=o)