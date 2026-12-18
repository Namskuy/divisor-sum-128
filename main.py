import os,math
def m(n):
 d=n-1;e=(d&-d).bit_length()-1;d>>=e
 for a in (2,*range(3,38,2)):
  if n%a<1:return n==a
  if 1<(x:=pow(a,d,n))<n-1 and all((x:=x*x%n)-n+1 for _ in range(e-1)):
   return 0
 return 1
def r(n):
 c=1;b=32
 while 1:
  x=y=2;g=1
  while g<2:
   q=1
   for _ in range(b):
    x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n
    q=q*(x-y)%n
   g=math.gcd(q,n)
  if g<n:return g
  c+=b<2;b=1
def s(n):
 if n<2:return 1
 p=n%2 and n or 2;t=1
 while not m(p):p=r(p)
 while n%p<1:n//=p;t=t*p+1
 return t*s(n)
d=os.getenv("MAKEFUN_INPUT_DIR","/input");f=os.listdir(d)[0]
o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
open(o+"/"+f[:-3]+".out","w").writelines(
 str(s(int(x)))+"\n"for x in list(open(d+"/"+f))[1:])
