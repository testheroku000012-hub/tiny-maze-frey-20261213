from glob import*
n,=glob('/input/*');t=open(n).read().split()[::-1];p=t.pop;p();o=open('/output/'+n[7:-2]+'out','w')
while t:
 r=int(p());p();d={x+y*1j:c for y in range(r)for x,c in enumerate(p())};*_,e,s=sorted(d,key=d.get);f={s};a=0
 while f and e not in f:a+=1;f={z+v for z in f for v in(1,-1,1j,-1j)if d.pop(z+v,'#')>'#'}
 print(a*(e in f)or-1,file=o)
