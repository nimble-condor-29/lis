from bisect import*;from os import listdir
f=listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-3]+'.out','w')
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  x=next(a);j=bisect_left(t,x);t[j:j+1]=x,
 print(len(t),file=w)