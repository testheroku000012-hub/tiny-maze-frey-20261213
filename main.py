import glob,re
n,=glob.glob('/input/*');o=open(n.replace('in','out'),'w')
for g in re.split('\d+ \d+',open(n).read())[1:]:
 w=g.find('\n',1);m=sum(1<<i for i,c in enumerate(g)if c>'#');f,t=[1<<g.find(c)for c in'SE'];a=0
 while f and not f&t:a+=1;f=(f<<1|f>>1|f<<w|f>>w)&m;m-=f
 print(a if f&t else-1,file=o)