import os,math
P=[2]
for i in range(3,1000,2):
 if all(i%p for p in P if p*p<=i):P.append(i)
C={};PC={}
def isp(n):
 v=PC.get(n)
 if v is not None:return v
 r=_isp(n);PC[n]=r;return r
def _isp(n):
 for p in P[:12]:
  if n%p==0:return n==p
 d=n-1;s=0
 while d%2==0:d//=2;s+=1
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  if a%n==0:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 if n%2==0:return 2
 if n%3==0:return 3
 for c in range(1,99):
  y=c+2;r=1;q=1;g=1
  while g==1 and r<1<<21:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    g=math.gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=math.gcd(abs(x-ys),n)
  if 1<g<n:return g
 return n
def fac(n,d):
 if n==1:return
 if isp(n):d[n]=d.get(n,0)+1;return
 s=math.isqrt(n)
 if s*s==n:fac(s,d);fac(s,d);return
 p=rho(n);fac(p,d);fac(n//p,d)
def sig(x):
 if x in C:return C[x]
 n=x;d={}
 for p in P:
  if p*p>n:break
  while n%p==0:d[p]=d.get(p,0)+1;n//=p
 if n>1:fac(n,d)
 s=1
 for p,e in d.items():s*=(pow(p,e+1)-1)//(p-1)
 C[x]=s;return s
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
a=list(map(int,open(os.path.join(i,f)).read().split()))
os.makedirs(o,exist_ok=True)
r=[str(sig(x)) for x in a[1:1+a[0]]]
open(os.path.join(o,os.path.splitext(f)[0]+'.out'),'w').write('\n'.join(r)+'\n')
