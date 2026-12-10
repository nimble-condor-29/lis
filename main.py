from bisect import*;from os import listdir
p=listdir('/input')[0]
d=map(int,open('/input/'+p).read().split())
o=open('/output/'+p[:-3]+'.out','w')
for _ in[0]*next(d):
 s=[]
 for _ in[0]*next(d):
  v=next(d);k=bisect_left(s,v);s[k:k+1]=v,
 print(len(s),file=o)