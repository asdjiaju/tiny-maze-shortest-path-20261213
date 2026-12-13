import os
E=os.getenv;i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output')
n,=os.listdir(i);a=open(i+'/'+n).read().split();p=1;r=''
while a[p:]:
 R,C=map(int,a[p:p+2]);p+=2;w=C+1
 g='#'*w+'#'.join(a[p:p+R])+'#'*w;p+=R
 s,e=map(g.index,'SE');f=v={s};d=0
 while f and{e}-f:d+=1;f={y for q in f for y in(q-1,q+1,q-w,q+w)if g[y]!='#'}-v;v|=f
 r+=f"{[-1,d][e in f]}\n"
open(o+'/'+n[:-3]+'.out','w').write(r)