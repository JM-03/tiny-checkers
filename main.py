import json,os,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
S=[-1]*128
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  x=r+1-2*(d>1);y=f+d%2*2-1
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
P=[ord(c)-48 for c in'#JGK&5<1;$1%%-+49/)6;I?..SQL1110']
W=[ord(c)-48 for c in'-$(C$*DE$.8B*;4=2G:;:A9(EI42A9/$']
T={};H=[0]*2048;Z=[0]*256;N=[0,0];M=1e5
X=Exception
def V(b,w,k,s):
 v=0;p=0
 for m,g in((b,1),(w,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;p+=1;v+=g*(144+W[31-q if g<0 else q] if k>>q&1 else 99+P[31-q if g<0 else q])
 v+=v*(24-p)//96
 return v*(1-2*s)
def G(b,w,k,s):
 u=(b,w)[s];t=(w,b)[s];o=b|w;c=15<<28-28*s;f=2*s;O=[]
 def j(a,q,g,oc,tm,tk):
  n=0
  for d in range(f*(not g),4 if g else f+2):
   m=S[q*4+d];l=S[m*4+d]if m>=0 else-1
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
 u=(b,w)[s]&~(1<<f)|1<<t;v=(w,b)[s]&~p;a=(u,v)if s==0 else(v,u)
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
 if d<=8 and not any(x[2] for x in g):
  v=V(b,w,k,s)
  if v-100*d>=e:return e
 def o(x):
  f,t,cp,cr=x;u=f*32+t
  if x==m:return-1e5
  v=100*cp.bit_count()+50*(k&cp).bit_count()
  if v:return-10000-v-500*cr
  if Z[p*2]==u or Z[p*2+1]==u:return-5000
  return-H[s<<10|u]
 g.sort(key=o);r=-M;F=3
 for f,t,cp,cr in g:
  v=-R(*Y(b,w,k,s,q,f,t,cp,cr),d-1,-e,-a,p+1)
  if v>r:r=v;m=(f,t,cp,cr)
  if v>=e:
   if abs(e)<M-500:T[z]=(d,2,e,m)
   if not cp:
    u=f*32+t;Z[p*2+1]=Z[p*2];Z[p*2]=u;H[s<<10|u]+=d*d
   return e
  if v>a:a=v;F=1
 if abs(r)<M-500:T[z]=(d,F,r,m)
 return r
D=lambda q:'abcdefgh'[q%4*2+q//4%2]+str(q//4+1)
def F(b,w,k,s,f,t,cp,L):
 a=D(f);z=D(t)
 if not cp:return a+z
 p=[f];c=f;r=cp;o=b|w
 while r:
  for d in range(4):
   m=S[c*4+d];l=S[m*4+d]if m>=0 else-1
   if l>=0 and r>>m&1 and not o>>l&1:
    p.append(l);r&=~(1<<m);o&=~(1<<m);c=l;break
  else:break
 x=''.join(map(D,p))
 if x in L:return x
 for y in L:
  if y[:2]==a and y[-2:]==z and len(y)//2-1==cp.bit_count():return y
 return x
def C(b,w,k,s,q,L,n):
 N[1]=20000-10000*(n>119)-5000*(n>239)
 g=G(b,w,k,s)
 if len(g)==1:
  f,t,cp,cr=g[0];return F(b,w,k,s,f,t,cp,L)
 N[0]=0;B0=g[0]
 g.sort(key=lambda x:-x[2].bit_count()*2-x[3])
 try:
  for d in range(1,13):
   c=0;a=-M;e=M
   for f,t,cp,cr in g:
    u=-R(*Y(b,w,k,s,q,f,t,cp,cr),d-1,-e,-a,1)
    if u>a:a=u;c=(f,t,cp,cr)
   if c:B0=c
 except X:pass
 f,t,cp,cr=B0
 return F(b,w,k,s,f,t,cp,L)
def U(p,y):
 with u.urlopen(E+p,json.dumps(y).encode())as r:return json.load(r)
def A(s):
 t,u,v=s.split();b=w=k=0
 for i,c in enumerate(t):
  if c!='.':
   m=1<<i
   if c in'bB':b|=m
   else:w|=m
   if c.isupper():k|=m
 return b,w,k,u=='w',int(v)
while 1:
 g=U('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b,w,k,s,q=A(g['position'])
  g=U('/move',{'game':g['game'],'move':C(b,w,k,s,q,g['legal_moves'],g['plies'])})
