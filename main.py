import bisect as b,glob
p=glob.glob('/input/*')[0]
for s in[*open(p)][2::2]:
 t=[]
 for x in map(int,s.split()):t[(i:=b.bisect_left(t,x)):i+1]=x,
 print(len(t),file=open('/output'+p[6:-2]+'out','a'))