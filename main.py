import os,json,urllib.request as R
I=10**9;BUD=12000;NN=[0];HH=[0]
def fr(i):r=i//4;return 2*(i%4)+(r&1),r
def sq(f,r):return r*4+f//2
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 f,r=fr(i)
 for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=f+a,r+b
  if 0<=x<8 and 0<=y<8:S[i].append((sq(x,y),b))
  x,y=f+2*a,r+2*b
  if 0<=x<8 and 0<=y<8:J[i].append((sq(x,y),sq(f+a,r+b),b))
P=[100+8*(i//4) for i in range(32)]
K=[175+7*(3-int(max(abs((i%4)*2+(i//4&1)-3.5),abs(i//4-3.5)))) for i in range(32)]
E=[[-x for x in K[::-1]],[-x for x in P[::-1]],0,P,K]
Z=[[((k*32+i)*2654435761)&((1<<64)-1) for i in range(32)] for k in range(5)]
TT={};KL=[None]*128
class A(Exception):pass
def cw(p,l):return abs(p)==1 and l//4==(7 if p>0 else 0)
def cv(m):return sum(100 if abs(v)==1 else 175 for _,v in m[1])
def ju(B,s,i,pa,ca,out):
 p=B[i];f=False
 for l,m,dr in J[i]:
  if abs(p)==1 and dr!=s:continue
  if B[l]==0 and B[m]*s<0:
   q=B[m];B[m]=0;B[i]=0;B[l]=p
   if cw(p,l):out.append((tuple(pa+[l]),tuple(ca+[(m,q)])))
   else:ju(B,s,l,pa+[l],ca+[(m,q)],out)
   f=True;B[m]=q;B[i]=p;B[l]=0
 if not f and len(pa)>1:out.append((tuple(pa),tuple(ca)))
def cp(B,s):
 o=[]
 for i,p in enumerate(B):
  if p*s>0:ju(B,s,i,[i],[],o)
 return o
def qu(B,s):
 o=[]
 for i,p in enumerate(B):
  if p*s>0:
   for t,dr in S[i]:
    if B[t]==0 and (abs(p)==2 or dr==s):o.append(((i,t),()))
 return o
def gn(B,s):
 c=cp(B,s);return c if c else qu(B,s)
def up(B,m,o,n):
 HH[0]^=Z[o+2][m[0][0]]^Z[n+2][m[0][-1]]^1
 for q,v in m[1]:HH[0]^=Z[v+2][q]
def ap(B,m):
 o=B[m[0][0]];B[m[0][0]]=0
 for q,v in m[1]:B[q]=0
 l=m[0][-1];n=o*2 if cw(o,l) else o;B[l]=n;up(B,m,o,n);return o
def un(B,m,o):
 l=m[0][-1];n=B[l];B[l]=0;B[m[0][0]]=o
 for q,v in m[1]:B[q]=v
 up(B,m,o,n)
def ev(B,s):return sum(E[p+2][i] for i,p in enumerate(B) if p)*s+8
def od(mv,t,pl,B,s):
 return sorted(mv,key=lambda m:((10**7 if t and m[0][0]==t[0] and m[0][-1]==t[1] else 0)+cv(m)+(900 if KL[pl]==(m[0][0],m[0][-1]) else 0)),reverse=True)
def qs(B,s,a,b,pl):
 NN[0]+=1
 if NN[0]>BUD:raise A()
 c=cp(B,s)
 if not c:return ev(B,s)
 c.sort(key=lambda m:-cv(m))
 for m in c:
  o=ap(B,m);x=-qs(B,-s,-b,-a,pl+1);un(B,m,o)
  if x>=b:return x
  if x>a:a=x
 return a
def sr(B,s,d,a,b,pl):
 NN[0]+=1
 if NN[0]>BUD:raise A()
 if d<=0:return qs(B,s,a,b,pl)
 k=HH[0];e=TT.get(k);a0=a
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:b=min(b,e[2])
  if a>=b:return e[2]
 mv=gn(B,s)
 if not mv:return -100000+pl
 mv=od(mv,e[3] if e else None,pl,B,s)
 be=-I;bm=None
 for j,m in enumerate(mv):
  o=ap(B,m)
  if j==0:x=-sr(B,-s,d-1,-b,-a,pl+1)
  else:
   x=-sr(B,-s,d-1,-a-1,-a,pl+1)
   if a<x<b:x=-sr(B,-s,d-1,-b,-a,pl+1)
  un(B,m,o)
  if x>be:be=x;bm=m
  if be>a:a=be
  if a>=b:
   if not m[1]:KL[pl]=(m[0][0],m[0][-1])
   break
 if len(TT)>300000:TT.clear()
 TT[k]=d,0 if a0<be<b else 1 if be>=b else 2,be,(bm[0][0],bm[0][-1])
 return be
def ch(B,s,lg):
 if len(lg)==1:return lg[0]
 ms=[]
 for v in lg:
  pa=tuple(sq(ord(v[k])-97,int(v[k+1])-1) for k in range(0,len(v),2));ca=[]
  for x,y in zip(pa,pa[1:]):
   fx,rx=fr(x);fy,ry=fr(y)
   if abs(rx-ry)==2:
    w=sq((fx+fy)//2,(rx+ry)//2);ca.append((w,B[w]))
  ms.append((pa,tuple(ca)))
 sc=[0]*len(ms);be=ms[0]
 for d in range(1,31):
  ix=sorted(range(len(ms)),key=lambda j:-sc[j])
  try:
   a=-I;b=I;cb=-I;cu=None
   for j in ix:
    m=ms[j];o=ap(B,m);v=-sr(B,-s,d-1,-b,-a,1);un(B,m,o);sc[j]=v
    if v>cb:cb=v;cu=m
    if v>a:a=v
  except A:break
  be=cu
 return ''.join(chr(97+fr(i)[0])+str(fr(i)[1]+1) for i in be[0])
U=os.environ['MAKEFUN_ENV_URL']
def po(p,o):return json.loads(R.urlopen(R.Request(U+p,json.dumps(o).encode(),{'Content-Type':'application/json'})).read())
g=po('/game',{})
while g.get('status')!='done':
 if g.get('status')=='your_move':
  B=[0]*32;w=g['position'].split();s=1 if w[1]=='b' else -1
  for i,c in enumerate(w[0]):B[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
  HH[0]=0
  for i,p in enumerate(B):
   if p:HH[0]^=Z[p+2][i]
  if s<0:HH[0]^=1
  NN[0]=0
  g=po('/move',{'game':g['game'],'move':ch(B,s,g['legal_moves'])})
 else:g=po('/game',{})
