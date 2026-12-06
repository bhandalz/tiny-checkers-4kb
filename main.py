import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
FL="abcdefgh"
def rc(i):
 r=i//4;return r,(i%4)*2+(r&1)
def nm(i):
 r,f=rc(i);return FL[f]+str(r+1)
def dirs(p):
 if p&1:return((1,-1),(1,1))if p==1 else((-1,-1),(-1,1))
 return((-1,-1),(-1,1),(1,-1),(1,1))
def caps(b,i,p,path,res):
 r,f=rc(i);hit=0
 for dr,df in dirs(p):
  r2,f2=r+2*dr,f+2*df
  if 0<=r2<8 and 0<=f2<8:
   j=(r+dr)*4+(f+df)//2;k=r2*4+f2//2;q=b[j]
   if q and (q<3)!=(p<3) and not b[k]:
    hit=1;c=b[:];c[i]=0;c[j]=0;c[k]=p
    if p==1 and r2==7 or p==3 and r2==0:res.append(path+[k])
    else:caps(c,k,p,path+[k],res)
 if not hit and len(path)>1:res.append(path)
def gen(b,s,co=0):
 res=[]
 for i,p in enumerate(b):
  if p and (p<3)==s:caps(b,i,p,[i],res)
 if res or co:return res
 for i,p in enumerate(b):
  if p and (p<3)==s:
   r,f=rc(i)
   for dr,df in dirs(p):
    r1,f1=r+dr,f+df
    if 0<=r1<8 and 0<=f1<8 and not b[r1*4+f1//2]:res.append([i,r1*4+f1//2])
 return res
def apply(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for x,y in zip(m,m[1:]):
  rx,fx=rc(x);ry,fy=rc(y)
  if abs(ry-rx)==2:c[(rx+ry)//2*4+(fx+fy)//4]=0
 z=m[-1];c[z]=p+1 if p==1 and z>=28 or p==3 and z<4 else p
 return c
PM=[6,10,10,6,8,12,12,8,12,18,18,12,18,26,26,18,26,36,36,26,38,50,50,38,58,72,72,58,0,0,0,0]
PK=[0,4,4,0,4,10,10,4,6,14,14,6,8,16,16,8,8,16,16,8,6,14,14,6,4,10,10,4,0,4,4,0]
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:s+=100+PM[i]
   elif p==2:s+=300+PK[i]
   elif p==3:s-=100+PM[28-(i&~3)+(i&3)]
   else:s-=300+PK[i]
 if n<=12:s+=s*(12-n)//30
 return s
def gain(b,m):
 g=0
 for x,y in zip(m,m[1:]):
  rx,fx=rc(x);ry,fy=rc(y)
  if abs(ry-rx)==2:
   q=b[(rx+ry)//2*4+(fx+fy)//4];g+=300 if q in(2,4)else 100
 p=b[m[0]]
 if p==1 and m[-1]>=28 or p==3 and m[-1]<4:g+=260
 return g
INF=10**7;MATE=1000000;BUD=16000
TT={};KIL={};HIS={};ND=[0]
def qs(b,s,a,be):
 ND[0]+=1
 if ND[0]>BUD:raise TimeoutError
 st=ev(b)if s else-ev(b)
 if st>=be:return be
 if st>a:a=st
 for m in sorted(gen(b,s,1),key=lambda m:-gain(b,m)):
  v=-qs(apply(b,m),1-s,-be,-a)
  if v>=be:return be
  if v>a:a=v
 return a
def neg(b,s,d,a,be,ply):
 ND[0]+=1
 if ND[0]>BUD:raise TimeoutError
 if d<=0:return qs(b,s,a,be)
 k=(bytes(b),s);e=TT.get(k);tm=None
 if e:
  tm=e[3]
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
 ms=gen(b,s)
 if not ms:return-MATE-d
 if len(ms)==1:return-neg(apply(b,ms[0]),1-s,d,-be,-a,ply+1)
 def key(m):
  if tm and list(tm)==m:return 10**9
  g=gain(b,m)
  if g:return 500000+g
  if KIL.get(ply)==m:return 400000
  return HIS.get((s,tuple(m)),0)
 ms.sort(key=key,reverse=True)
 a0=a;best=-INF;bm=None
 for m in ms:
  v=-neg(apply(b,m),1-s,d-1,-be,-a,ply+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   if not gain(b,m):
    KIL[ply]=m;HIS[(s,tuple(m))]=HIS.get((s,tuple(m)),0)+d*d
   break
 TT[k]=(d,best,2 if best<=a0 else 1 if best>=be else 0,tuple(bm))
 return best
def pick(b,s):
 global BUD;BUD=42000 if sum(1 for p in b if p)<=10 else 16000
 ms=gen(b,s)
 if len(ms)<=1:return ms[0]if ms else None
 ND[0]=0;TT.clear();KIL.clear();HIS.clear();best=ms[0]
 for d in range(1,60):
  try:
   a=-INF;cb=None
   for m in sorted(ms,key=lambda m:(m!=best,-gain(b,m))):
    v=-neg(apply(b,m),1-s,d-1,-INF,-a,1)
    if v>a:a=v;cb=m
  except TimeoutError:break
  best=cb
  if a>MATE-1000:break
 return best
def choose(pos,legal):
 f=pos.split();b=[MP[c]for c in f[0]];s=1 if f[1]=='b'else 0
 m=pick(b,s)
 if m is None:return legal[0]
 mv=''.join(nm(i)for i in m)
 return mv if mv in legal else legal[0]
if __name__=="__main__":
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
