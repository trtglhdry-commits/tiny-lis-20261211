import os
from bisect import*
i=os.listdir('/input')[0]
d=map(int,open('/input/'+i).read().split())
n=next
o=''
for _ in[0]*n(d):
 s=[]
 for _ in[0]*n(d):
  j=bisect_left(s,x:=n(d));s[j:j+1]=[x]
 o+=f'{len(s)}\n'
open('/output/'+i[:-2]+'out','w').write(o)
