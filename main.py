import os
from bisect import*
n=os.listdir('/input')[0]
a=iter(map(int,open('/input/'+n).read().split()))
o=[]
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):
  j=bisect_left(d,x:=next(a));d[j:j+1]=[x]
 o+=[len(d)]
print(*o,sep='\n',file=open('/output/'+n[:-3]+'.out','w'))
