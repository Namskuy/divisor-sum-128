import os
from math import gcd

def mr(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in (2,*range(3,38,2)):
  if n%a<1:return n==a
  x=pow(a,d,n)
  if 1<x<n-1 and all((x:=x*x%n)!=n-1 for _ in range(s-1)):
   return 0
 return 1

def rho(n,b=32):
 if n%2<1:return 2
 c=1
 while 1:
  x=y=2;g=1
  while g<2:
   q=1
   for _ in range(b):
    x=(x*x+c)%n
    y=(y*y+c)%n;y=(y*y+c)%n
    q=q*(x-y)%n
   g=gcd(q,n)
   if g==n and b>1:return rho(n,1)
  if g<n:return g
  c+=1

def sig(n):
 if n<2:return 1
 p=n
 while not mr(p):p=rho(p)
 e=1
 while n%p**e<1:e+=1
 return (p**e-1)//(p-1)*sig(n//p**(e-1))

d=os.getenv("MAKEFUN_INPUT_DIR","/input");f=os.listdir(d)[0]
o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
open(o+"/"+f[:-3]+".out","w").write("\n".join(
 str(sig(int(x)))for x in open(d+"/"+f).read().split()[1:])+"\n")
