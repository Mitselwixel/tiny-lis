import bisect as B,glob as G
p,=G.glob('/input/*')
for s in[*open(p)][2::2]:
 t=[]
 for x in map(int,s.split()):t[(i:=B.bisect_left(t,x)):i+1]=x,
 print(len(t),file=open('/output'+p[6:-2]+'out','a'))