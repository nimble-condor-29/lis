import glob
from bisect import*
s,=glob.glob('/input/*')
o=open('/output/'+s[7:-3]+'.out','w')
s=map(int,open(s).read().split())
for _ in range(next(s)):
 d=[]
 for _ in range(next(s)):
  v=next(s);k=bisect_left(d,v);d[k:k+1]=v,
 print(len(d),file=o)