import bisect as b,glob as g
f,=g.glob('/input/*')
w=open('/output'+f[6:-2]+'out','w')
for l in[*open(f)][2::2]:
 t=[]
 for x in map(int,l.split()):t[(i:=b.bisect_left(t,x)):i+1]=x,
 print(len(t),file=w)