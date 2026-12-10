import glob,bisect
f,=glob.glob('/input/*')
o=open('/output/'+f[7:-2]+'out','w')
for s in[*open(f)][2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect.bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=o)