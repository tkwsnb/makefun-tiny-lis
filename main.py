from os import environ as e,listdir
from bisect import*
i=e['MAKEFUN_INPUT_DIR'];n=listdir(i)[0]
a=map(int,open(i+'/'+n).read().split());o=open(e['MAKEFUN_OUTPUT_DIR']+'/'+n[:-2]+'out','w')
for _ in[0]*next(a):
 p=[]
 for x in[next(a)for _ in[0]*next(a)]:j=bisect_left(p,x);p[j:j+1]=[x]
 o.write(f"{len(p)}\n")