from os import environ as e,listdir
from math import gcd,isqrt

def P(n):
 s=(n-1&-(n-1)).bit_length()-1
 d=n-1>>s
 for a in 2,325,9375,28178,450775,9780504,1795265022:
  if a%n:
   x=pow(a,d,n)
   if x in(1,n-1):continue
   for _ in range(s-1):
    x=x*x%n
    if x==n-1:break
   else:return 0
 return 1

def R(n):
 if n%2<1:return 2
 c=1
 while 1:
  y,r,q,g=2,1,1,1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    z=y
    for _ in range(min(128,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g<2:z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g
  c+=1

def F(n,o):
 r=isqrt(n)
 if r*r==n:F(r,o);F(r,o);return
 if P(n):o+=[n];return
 d=R(n);F(d,o);F(n//d,o)

def S(n):
 f=[];F(n,f);r=1
 for p in set(f):r*=(p**(f.count(p)+1)-1)//(p-1)
 return r

i=e.get("MAKEFUN_INPUT_DIR","/input")
o=e.get("MAKEFUN_OUTPUT_DIR","/output")
f=[x for x in listdir(i)if x[-3:]==".in"][0]
a=open(i+"/"+f).read().split()[1:]
c={};s=""
for x in a:
 if x not in c:c[x]=S(int(x))
 s+=str(c[x])+"\n"
open(o+"/"+f[:-3]+".out","w").write(s)
