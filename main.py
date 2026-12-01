import json,os
from urllib.request import urlopen,Request
E=os.environ['MAKEFUN_ENV_URL']
S=[-1]*128
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  a=1-2*(d>1);b=d%2*2-1;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
P=bytes((0,9,5,9,1,1,1,0,2,6,6,3,5,8,8,4,7,11,11,8,12,15,15,11,16,17,17,17,1,1,1,0))
W=bytes((0,6,9,3,6,12,9,3,6,12,15,9,12,18,15,9,9,15,18,12,9,15,12,6,3,9,12,6,3,9,12,6,3,9,6,0))
T={};H=[0]*2048;Z=[0]*256;N=[0,0];M=1e5
X=Exception
def V(b,w,k,s):
 v=0;p=0
 for m,g in((b,1),(w,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;p+=1;v+=g*(144+W[31-q if g<0 else q] if k>>q&1 else 99+P[31-q if g<0 else q])
 v+=v*(24-p)//96
 return v if s==0 else -v
def G(b,w,k,s):
 u=(b,w)[s];t=(w,b)[s];o=b|w;c=15<<28-28*s;f=2*s;O=[]
 def j(a,q,g,oc,tm,tk):
  n=0
  for d in range(f*(not g),4 if g else f+2):
   m=S[q*4+d];l=S[m*4+d] if m>=0 else -1
   if l<0 or oc>>l&1:continue
   if not tm>>m&1:continue
   n=1;x=tk|1<<m
   if not g and c>>l&1:O.append((a,l,x,1))
   else:j(a,l,g,oc&~(1<<m),tm&~(1<<m),x)
  if not n and tk:O.append((a,q,tk,0))
 p=u
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;j(q,q,k>>q&1,o&~(1<<q),t,0)
 if O:return O
 p=u
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;g=k>>q&1
  for d in range(f*(not g),4 if g else f+2):
   t=S[q*4+d]
   if t>=0 and not o>>t&1:O.append((q,t,0,1 if not g and c>>t&1 else 0))
 return O
def Y(b,w,k,s,q,f,t,p,c):
 a=(b&~(1<<f)|1<<t,w&~p) if s==0 else (b&~p,w&~(1<<f)|1<<t)
 n=k&~p
 if k>>f&1:n=n&~(1<<f)|1<<t
 elif c:n|=1<<t
 return a[0],a[1],n,1-s,0 if p else q+1
def Q(b,w,k,s,q,a,e,p):
 N[0]+=1
 if N[0]>N[1]:raise X
 if q>=40:return 0
 v=V(b,w,k,s)
 if v>=e:return e
 a=max(a,v);g=G(b,w,k,s)
 if not g:return -M+p
 g=[m for m in g if m[2]]
 if not g:return a
 g.sort(key=lambda m:-m[2].bit_count())
 for f,t,cp,cr in g:
  v=-Q(*Y(b,w,k,s,q,f,t,cp,cr),-e,-a,p+1)
  if v>=e:return e
  a=max(a,v)
 return a
def R(b,w,k,s,q,d,a,e,p):
 N[0]+=1
 if N[0]>N[1]:raise X
 if q>=40:return 0
 z=(b,w,k,s,q);y=T.get(z);m=None
 if y and y[0]>=d and abs(y[2])<M-500:
  if y[1]==1:return y[2]
  if y[1]==2 and y[2]>=e:return e
  if y[1]==3 and y[2]<=a:return a
  m=y[3]
 if d<=0:return Q(b,w,k,s,q,a,e,p)
 g=G(b,w,k,s)
 if not g:return -M+p
 def o(x):
  f,t,cp,cr=x
  if x==m:return -10**5
  v=0;c=cp
  while c:
   l=c&-c;c^=l;v+=100+50*(k>>(l.bit_length()-1)&1)
  if v:return -10000-v-500*cr
  if Z[p*2]==f*32+t or Z[p*2+1]==f*32+t:return -5000
  return -H[s*1024+f*32+t]
 g.sort(key=o);r=-M;F=3
 for f,t,cp,cr in g:
  v=-R(*Y(b,w,k,s,q,f,t,cp,cr),d-1,-e,-a,p+1)
  if v>r:r=v;m=(f,t,cp,cr)
  if v>=e:
   if abs(e)<M-500:T[z]=(d,2,e,m)
   if not cp:
    Z[p*2+1]=Z[p*2];Z[p*2]=f*32+t;H[s*1024+f*32+t]+=d*d
   return e
  if v>a:a=v;F=1
 if abs(r)<M-500:T[z]=(d,F,r,m)
 return r
def D(q):return 'abcdefgh'[q%4*2+(q//4)%2]+str(q//4+1)
def F(b,w,k,s,f,t,cp,L):
 if not cp:return D(f)+D(t)
 p=[f];c=f;r=cp;o=b|w
 while r:
  for d in range(4):
   m=S[c*4+d];l=S[m*4+d] if m>=0 else -1
   if l>=0 and r>>m&1 and not o>>l&1:
    p.append(l);r&=~(1<<m);o&=~(1<<m);c=l;break
  else:break
 x=''.join(map(D,p))
 if x in L:return x
 for y in L:
  if y[:2]==D(f) and y[-2:]==D(t) and len(y)//2-1==cp.bit_count():return y
 return x
def C(b,w,k,s,q,L,n):
 N[1]=20000-10000*(n>119)-5000*(n>239)
 g=G(b,w,k,s)
 if len(g)==1:
  f,t,cp,cr=g[0];return F(b,w,k,s,f,t,cp,L)
 N[0]=0;B0=g[0]
 try:
  for d in range(1,13):
   c=None;v=a=-M;e=M
   for f,t,cp,cr in sorted(g,key=lambda x:-x[2].bit_count()*2-x[3]):
    u=-R(*Y(b,w,k,s,q,f,t,cp,cr),d-1,-e,-a,1)
    if u>v:v=u;c=(f,t,cp,cr)
    a=max(a,u)
   if c:B0=c
 except X:pass
 f,t,cp,cr=B0
 return F(b,w,k,s,f,t,cp,L)
def U(p,y):
 q=Request(E+p,data=json.dumps(y).encode())
 with urlopen(q) as r:return json.load(r)
def A(s):
 t,u,v=s.split();b=w=k=0
 for i,c in enumerate(t):
  if c!='.':
   m=1<<i
   if c in 'bB':b|=m
   else:w|=m
   if c.isupper():k|=m
 return b,w,k,u=='w',int(v)
while 1:
 g=U('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b,w,k,s,q=A(g['position'])
  g=U('/move',{'game':g['game'],'move':C(b,w,k,s,q,g['legal_moves'],g['plies'])})
