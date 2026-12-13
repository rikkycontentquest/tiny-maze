import os
f='/input/'+os.listdir('/input')[0]
L=open(f).read().split('\n')
t=int(L[0]);i=1;o=[]
for _ in range(t):
 R,C=map(int,L[i].split());i+=1
 g=L[i:i+R];i+=R
 s=e=0
 for r in range(R):
  for c in range(C):
   if g[r][c]=='S':s=r,c
   if g[r][c]=='E':e=r,c
 q=[s];d={s:0}
 for r,c in q:
  if (r,c)==e:break
  for a,b in (r+1,c),(r-1,c),(r,c+1),(r,c-1):
   if 0<=a<R and 0<=b<C and g[a][b]!='#' and (a,b) not in d:
    d[a,b]=d[r,c]+1;q+= (a,b),
 o.append(d.get(e,-1))
open('/output/'+os.path.basename(f)[:-2]+'out','w').write('\n'.join(map(str,o)))
