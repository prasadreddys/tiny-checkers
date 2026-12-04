import urllib.request,json,os,sys
W=None
F="abcdefgh"
R=[i>>2 for i in range(32)]
C=[(i&3)*2+(i>>2&1) for i in range(32)]
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r,f=R[i]+dr,C[i]+df
  if 0<=r<8 and 0<=f<8:S[i].append((r*4+(f>>1),dr))
  r2,f2=R[i]+2*dr,C[i]+2*df
  if 0<=r2<8 and 0<=f2<8:J[i].append((r*4+(f>>1),r2*4+(f2>>1),dr))
L=20000
T={}
N=[0]
class A(Exception):pass
def cp(b,s,d,p,t,o):
 q=b[s];k=q==2*d;a=0
 for v,l,dr in J[s]:
  if b[v] and b[v]*d<0 and not b[l] and(k or dr==d):
   x=b[v];b[v]=0;b[l]=q;b[s]=0
   if not k and(l>>2)==(7 if d>0 else 0):o.append((p+(l,),t+(v,)))
   else:cp(b,l,d,p+(l,),t+(v,),o)
   b[s]=q;b[l]=0;b[v]=x;a=1
 if not a and len(p)>1:o.append((p,t))
def gn(b,d):
 o=[]
 for s in range(32):
  if b[s]*d>0:cp(b,s,d,(s,),(),o)
 if o:return o
 for s in range(32):
  q=b[s]
  if q*d>0:
   k=q==2*d
   for l,dr in S[s]:
    if not b[l] and(k or dr==d):o.append(((s,l),()))
 return o
def ap(b,m,d):
 p,t=m;o=b[p[0]];v=tuple(b[x] for x in t)
 for x in t:b[x]=0
 b[p[0]]=0;q=o
 if o==d and(p[-1]>>2)==(7 if d>0 else 0):q=2*d
 b[p[-1]]=q
 return o,v
def un(b,m,d,o,v):
 p,t=m;b[p[-1]]=0;b[p[0]]=o
 for x,y in zip(t,v):b[x]=y
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p*p==1:
    r=i>>2;v=100+(r if p>0 else 7-r)*5
    if r==(0,7)[p<0]:v+=6
   else:
    r=i>>2;f=(i&3)*2+(r&1);v=170+(4 if 2<=r<=5 and 2<=f<=5 else 0)
   s+=v if p>0 else -v
 return s*6//5 if n<=10 else s
def qs(b,d,a,e,n,q,p):
 N[0]+=1
 if N[0]>L:raise A
 if n>=40:return 0
 m=gn(b,d)
 if not m:return -10000+p
 s=d*ev(b)
 if s>=e:return e
 if s>a:a=s
 if q>=12:return a
 m=[x for x in m if x[1]]
 if not m:return a
 m.sort(key=lambda x:-len(x[1]))
 for x in m:
  o,v=ap(b,x,d);u=-qs(b,-d,-e,-a,0,q+1,p+1);un(b,x,d,o,v)
  if u>a:a=u
  if a>=e:break
 return a
def sc(b,d,g,a,e,n,p):
 N[0]+=1
 if N[0]>L:raise A
 if n>=40:return 0
 if g<=0:return qs(b,d,a,e,n,0,p)
 k=None;z=None
 if n<35:
  k=(bytes([x&255 for x in b]),d);z=T.get(k)
  if z and z[0]>=g:
   _,v,f,_=z
   if f==0 or(f==1 and v>=e)or(f==2 and v<=a):return v
 m=gn(b,d)
 if not m:return -10000+p
 if z and z[3] in m:m.remove(z[3]);m.insert(0,z[3])
 else:m.sort(key=lambda x:-len(x[1]))
 o=a;B=-10**9;y=m[0]
 for x in m:
  w,v=ap(b,x,d);u=-sc(b,-d,g-1,-e,-a,0 if x[1] else n+1,p+1);un(b,x,d,w,v)
  if u>B:B,y=u,x
  if B>a:a=B
  if a>=e:break
 if k is not None:T[k]=(g,B,0 if o<B<e else(1 if B>=e else 2),y)
 return B
def cf(p):
 o=[]
 for a,c in zip(p,p[1:]):
  if abs(R[a]-R[c])==2:o.append(((R[a]+R[c])//2)*4+((C[a]+C[c])//2>>1))
 return o
def ch(b,d,l,n):
 if len(l)==1:return l[0]
 if len(T)>200000:T.clear()
 N[0]=0;r=[]
 for m in l:
  c=tuple(cf(m));r.append(((-len(c),0 if b[m[0]]==d and(m[-1]>>2)==(7 if d>0 else 0) else 1),(m,c)))
 r.sort(key=lambda t:t[0]);r=[t[1] for t in r];B=r[0][0]
 try:
  g=1
  while 1:
   v=-10**9;w=B
   for m,c in r:
    o,x=ap(b,(m,c),d);u=-sc(b,-d,g-1,-10**9,10**9,0 if c else n+1,1);un(b,(m,c),d,o,x)
    if u>v:v,w=u,m
   B=w;g+=1
 except A:pass
 return B
def ps(x):
 p,s,n=x.split();return [[1,2,-1,-2,0]["bBwW".find(c)] for c in p],1 if s=="b" else-1,int(n)
def pt(m):return tuple((int(m[i+1])-1)*4+((ord(m[i])-97)>>1) for i in range(0,len(m),2))
def sq(p):return "".join(F[C[s]]+str(R[s]+1) for s in p)
def po(p,o):
 try:
  q=urllib.request.Request(W+p,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
  with urllib.request.urlopen(q) as r:return json.loads(r.read())
 except Exception:sys.exit()
def mn():
 global W
 W=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
 while 1:
  g=po("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   b,d,n=ps(g["position"]);l=[pt(m) for m in g["legal_moves"]]
   g=po("/move",{"game":g["game"],"move":sq(ch(b,d,l,n))})
   if "status" not in g:
    g=po("/game",{})
    if g.get("status")=="your_move":
     g=po("/move",{"game":g["game"],"move":g["legal_moves"][0]})
     if "status" not in g:g=po("/game",{})
if __name__=="__main__":mn()
