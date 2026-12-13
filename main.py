import os
q,=os.listdir('/input');t=open('/input/'+q).read().split()[1:]
os.makedirs('/output',exist_ok=1);o=open('/output/'+q[:-2]+'out','w')
while t:
 r=int(t[0]);w=int(t[1])+1;g='#'*w+'#'.join(t[2:2+r])+'#'*w;t=t[2+r:];f=v={g.index('S')};e=g.index('E');d=0
 while f and{e}-f:
  f={y for x in f for k in(1,-1,w,-w)if g[y:=x+k]>'#'and{y}-v};v|=f;d+=1
 o.write(f'{f and d or-1}\n')