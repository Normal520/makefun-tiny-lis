import bisect,glob,os
os.umask(0o022);os.makedirs('/output',exist_ok=1)
for f in glob.glob('/input/*.in'):
 d=map(int,open(f).read().split());w=open('/output/'+f[7:-3]+'.out','w').write
 for _ in range(next(d)):
  a=[]
  for x in[next(d)for _ in range(next(d))]:j=bisect.bisect_left(a,x);a[j:j+1]=[x]
  w(str(len(a))+'\n')
