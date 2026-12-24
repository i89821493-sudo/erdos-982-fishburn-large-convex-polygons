"""Arithmetic for Appendix I. Run with Python 3.9+ and assertions enabled.
The three geometric inputs in I.1 are assumptions, not outputs of this program.
"""
if not __debug__:
    raise RuntimeError("Run without -O so that all comparisons are checked.")
from fractions import Fraction as F
def e(k): return F(2)**k
n=e(935); eps=e(-20); c=F(1,6)+F(1,64)
assert F(1,12)-1/(2*n)-6/e(10)>e(-4)
assert eps/2-1/(2*n)-6/e(26)>e(-22)
assert c<F(9,40) and eps<F(1,300)
assert 6*eps<F(1,1000) and 8*eps<F(1,25000)
# Maximum curve degree. The next three rows give the first three exponents.
D=2**15
assert D**2<e(-48)*n/4 and F(1,128)-F(3,1536)-6*D**2/(e(-48)*n/4)>e(-8)
for name,y,d,p,C,w,A,m in [('small',68,4,10,6,6,27,e(10)),('large',6,22,10,6,6,81,e(26)),('curve',48,8,20,51,22,46,5*1536*D**2)]:
 b=2*y+5*d+(11 if p==10 else 13);u=3*d+10
 R=y+3*b+C+3+int(p==20)
 if p==20:
  R-=1 # q0, measured per unit degree
  E=(52+4*w+A+3*R)//2+1
 else:
  E=(52+7*w+A+3*R)//2+1
 N=e(E)
 assert 8*m<e(-y-d)*N/100
 cap=2*p**2*100/(120*e(b-2*y-5*d))+200/(6*e(u-3*d))
 assert cap<F(19,100) and F(3,5)**3>F(1,8)
 assert e(-u)/15>=2*e(-A)
 if p==20:
  assert (e(-u)/15-2/N)/e(18)>100*e(-66)
  assert e(-u)/15-e(-66)>2*e(-A)
 assert N*e(-R)>=e(10+4*w) and e(33+w-R)<=e(-A)
 assert N*N>e(52+(4 if p==20 else 7)*w+A+3*R)
 if p==20: assert e(33+2*w-R)<=e(-A)
 assert E+2*int(p==20)<=935
 print(name,b,u,R,A,E,float(cap))
# Four-column extraction. Round the required motion threshold up on a dyadic grid.
from math import comb
h=e(933)
assert h>e(813) and 20*e(-66)+320/h<F(1,100000)
P,Z=525,80
low=4*F(19999,100000)-F(165,P)-F(30,Z)
def root_up(x):
 lo=0; hi=1
 x*=e(210)
 while hi**3<=x: hi*=2
 while hi-lo>1:
  mid=(lo+hi)//2
  if mid**3<=x: lo=mid
  else: hi=mid
 return hi/e(70)
opts=[]
for i in range(48,261):
 b=i*e(-44)
 t=F(22,25)*b
 def choice(j):
  T=F(j,100); a=T*t; v=a**5/128
  lam=root_up(132/(h*a**7*v**3))
  raw=4*max(2*e(-66)/a,lam+2/h)+e(-39)+e(-28)+e(-60)
  m=raw/(F(22,25)*(1-T))
  return (m,T,a,v,lam,raw)
 m,T,a,v,lam,raw=min(choice(j) for j in range(60,100))
 assert (raw-2/h)/e(18)>100*e(-66)
 assert h*lam**3*a**7*v**3>132
 # u in [1,1/t], substitute worst powers
 assert (v*a/160)**3*t**7>e(-390*3)
 assert (v/(2**25*12*40))**3*t**10>e(-390*3)
 rho3=(a*v)**3*t**7
 assert (lam*h)**3*rho3>=1024**3 and h**3*rho3**2>e(81)
 assert rho3*v**3*t**10*h**3>=80000**3 and rho3*h**3>128**3
 opts.append((b,m))
q=e(-390);B=e(26)
assert h>9*B**2/(2*q**2) and e(-40)*q*h/(6*(3*B)**6)>100*B
cap=F(0);used=set()
for j in range(3,P):
 cost,idx=min((max(b*comb(j,3),m),i) for i,(b,m) in enumerate(opts))
 mass=sum(2*comb(i-1,2)*max(0,min(Z,P*(Z-i)-j*Z)) for i in range(3,Z))
 cap+=F(mass,P*Z)*cost
 if mass: used.add(idx)
assert low>cap
print('4 columns: pairs used',len(used),'lower',float(low),'upper',float(cap),'gap',float(low-cap))
assert 104976<2**17 and 162**2<2**15
print('motion 933; combined 935')
assert F(1,128)+F(127,128)**2*F(5,11)<F(911,2000)
assert F(25,49)+F(1,64)<F(9,10)
assert F(25,49)**2+F(1,128)<F(911,2000)
# Appendix I.2. Bound each interval from above before taking the worst margin.
def gap(i):
 a=F(i,10000);v=a+F(1,10000)
 if i<7750:
  S=v-v*v/10;T=2*v*v
  loss=S*T/(S+T)+min((1-a)**2,(1-a)/2)
 else: loss=F(911,2000)*v*v+v*(1-a)+max((1-a)**2,c*(1-a))
 return F(1,2)-loss-eps-F(2,100000)
for i,j in [(4900,7750),(7750,10000)]:
 margin,k=min((gap(k),k) for k in range(i,j))
 print('margin',i,j,margin,float(margin),'at',k)
 assert margin>F(1,1000)
