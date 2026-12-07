import json as J,os,sys
from urllib.request import urlopen as U,Request as Q
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
V=130;B=19000;M=100000
S=[-1]*128;T=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:T[q*4+d]=x*4+(y>>1)
W=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
G=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
Y={};KI=[0]*256;HI=[0]*2048;NN=[0];AB=[0];CP=[0];GP=[0]
def j(f,q,k,o,t,a,v,x,y,s):
 z=0
 for d in range(x,y+1):
  l=T[q*4+d];h=S[q*4+d]
  if l>=0 and not o>>l&1 and t>>h&1:
   z=1;u=a|1<<h
   if not k and(l>=28 if s==0 else l<4):v.append(f|l<<5|u<<10|1<<42)
   else:j(f,l,k,o&~(1<<h),t&~(1<<h),u,v,x,y,s)
 if not z and a:v.append(f|q<<5|a<<10)
def g(C,H,K,s):
 u=C if s==0 else H;e=H if s==0 else C;o=C|H;v=[];f0=0 if s==0 else 2;P=[q for q in range(32) if u>>q&1]
 for q in P:
  k=K>>q&1;f=0 if k else f0;w=3 if k else f0+1
  j(q,q,k,o&~(1<<q),e,0,v,f,w,s)
 if v:return list(dict.fromkeys(v))
 for q in P:
  k=K>>q&1;f=0 if k else f0;w=3 if k else f0+1
  for d in range(f,w+1):
   t=S[q*4+d]
   if t>=0 and not o>>t&1:v.append(q|t<<5|(not k and(t>=28 if s==0 else t<4))<<42)
 return v
def a(C,H,K,s,q,m):
 f=m&31;t=m>>5&31;u=m>>10&0xFFFFFFFF;c=m>>42
 if s==0:C=C&~(1<<f)|1<<t;H&=~u
 else:H=H&~(1<<f)|1<<t;C&=~u
 K&=~u
 if c:K|=1<<t
 elif K>>f&1:K=K&~(1<<f)|1<<t
 return C,H,K,s^1,0 if u else q+1
def e(C,H,K,s):
 a=0;p=0
 for b,v,w in((C&~K,100,W),(C&K,V,G),(H&~K,-100,W),(H&K,-V,G)):
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l;a+=v;p+=w[q] if v>0 else -w[31-q]
 return a+p if s==0 else -a-p
def O(v,t,p,s):
 v.sort(key=lambda m:(m==t,(m>>10).bit_count(),m>>42,m==KI[p],HI[s*1024+(m&1023)]),reverse=True)
def F(C,H,K,s,q,p,d,al,be):
 NN[0]+=1
 if CP[0] and NN[0]>=CP[0]:AB[0]=1;return 0
 if q>=40:return 0
 if d<0:d=0
 k=(C,H,K,s,q,min(400-GP[0]-p,40));z=Y.get(k);t=-1
 if z:
  t=z[3]
  if z[0]>=d:
   v=z[1]+(-p if z[1]>M-128 else p if z[1]<-M+128 else 0)
   if z[2]==0 or z[2]==1 and v>=be or z[2]==2 and v<=al:return v
 mv=g(C,H,K,s)
 if not mv:return -M+p
 if GP[0]+p>=400:return 0
 if d<=0 and not(mv[0]>>10&0xFFFFFFFF):return e(C,H,K,s)
 O(mv,t,p,s);a0=al;w=-M-1;bm=mv[0]
 for m in mv:
  C2,H2,K2,s2,q2=a(C,H,K,s,q,m)
  v=-F(C2,H2,K2,s2,q2,p+1,d-1,-be,-al)
  if AB[0]:return 0
  if v>w:w=v;bm=m
  if v>al:al=v
  if al>=be:
   if not m>>10:KI[p]=m;HI[s*1024+(m&1023)]+=d*d+1
   break
 v=w+(p if w>M-128 else -p if w<-M+128 else 0)
 if len(Y)>2e5:Y.clear()
 Y[k]=(d,v,1 if w>=be else 2 if w<=a0 else 0,bm)
 return w
def t(C,H,K,s,q,gp,L):
 NN[0]=0;AB[0]=0;GP[0]=gp;R=g(C,H,K,s);X={}
 for x in L:
  z=[(ord(x[i])-97,int(x[i+1])-1) for i in range(0,len(x),2)]
  f=z[0][1]*4+(z[0][0]>>1);o=z[-1][1]*4+(z[-1][0]>>1);u=0
  for (c1,r1),(c2,r2) in zip(z,z[1:]):
   if abs(r2-r1)==2:u|=1<<((r1+r2)//2*4+((c1+c2)//2>>1))
  w=0 if K>>f&1 else 1 if(o>=28 if s==0 else o<4) else 0
  X[f|o<<5|u<<10|w<<42]=x
 if len(R)==1:return X.get(R[0],L[0])
 bm=R[0]
 for d in range(1,33):
  CP[0]=0 if d==1 else B//2 if gp>200 else B
  al=-M-1
  for m in R:
   C2,H2,K2,s2,q2=a(C,H,K,s,q,m)
   v=-F(C2,H2,K2,s2,q2,1,d-1,-M-1,-al)
   if AB[0]:break
   if v>al:al=v;bm=m
  if AB[0]:break
  R.remove(bm);R.insert(0,bm)
 return X.get(bm,L[0])
def X(p):
 z=p.split();B2=W2=K2=0
 for i,ch in enumerate(z[0]):
  o='bBwW'.find(ch)
  if~o:
   if o<2:B2|=1<<i
   else:W2|=1<<i
   if o&1:K2|=1<<i
 return B2,W2,K2,0 if z[1]=='b' else 1,int(z[2])
def P(p,b):
 try:
  r=Q(E+p,data=J.dumps(b).encode())
  with U(r) as s:return s.status,J.load(s)
 except Exception as y:return getattr(y,'code',0),{}
while True:
 st,A=P("/game",{})
 if st-200:sys.exit()
 if A["status"]=="done":break
 while A["status"]=="your_move":
  C,H,K,s,q=X(A["position"])
  mv=t(C,H,K,s,q,A["plies"],A["legal_moves"])
  st,D=P("/move",{"game":A["game"],"move":mv})
  if st!=200:
   st,D=P("/move",{"game":A["game"],"move":A["legal_moves"][0]})
   if st-200:sys.exit()
  A=D
