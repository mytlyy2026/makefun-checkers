import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+(R[i]&1) for i in range(32)]
ST=[]
for i in range(32):
 s=[]
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  r,c=R[i]+dr,C[i]+dc
  s.append(r*4+c//2 if 0<=r<8 and 0<=c<8 else -1)
 ST.append(s)
JP=[[ST[ST[i][d]][d]if ST[i][d]>=0 else-1 for d in range(4)]for i in range(32)]
PM=[];PK=[]
for i in range(32):
 r,c=R[i],C[i]
 v=(0,2,6,12,20,30,44,0)[r]+(4 if 1<c<6 else -3 if c in(0,7) else 0)+(7 if r==0 else 2 if r==1 else 0)
 PM.append(v);PK.append(3*(min(r,7-r)+min(c,7-c))-8)
CD={".":0,"b":1,"B":2,"w":3,"W":4}
def nm(i):return F[C[i]]+str(R[i]+1)
def sq(t):return(ord(t[1])-49)*4+(ord(t[0])-97)//2
def dirs(p):return(0,1)if p==1 else(2,3)if p==3 else(0,1,2,3)
def caps(bd,i,pth,cp,out):
 p=bd[i];n=0
 for d in dirs(p):
  m=ST[i][d];l=JP[i][d]
  if l>=0 and bd[l]==0 and bd[m]and(bd[m]<3)!=(p<3):
   v=bd[m];bd[m]=0;bd[i]=0
   cr=(p==1 and l>=28)or(p==3 and l<4)
   bd[l]=p+1 if cr else p
   if cr:
    out.append((pth+(l,),cp+(m,)));n+=1
   else:
    k=caps(bd,l,pth+(l,),cp+(m,),out)
    if k:n+=k
    else:out.append((pth+(l,),cp+(m,)));n+=1
   bd[i]=p;bd[m]=v;bd[l]=0
 return n
def gen(bd,s):
 w=bytearray(bd);out=[];mv=[]
 own=(1,2)if s>0 else(3,4)
 for i in range(32):
  p=bd[i]
  if p in own:
   caps(w,i,(i,),(),out)
   for d in dirs(p):
    l=ST[i][d]
    if l>=0 and bd[l]==0:mv.append(((i,l),()))
 return(out,1)if out else(mv,0)
def app(bd,m):
 b=bytearray(bd);pth,cp=m;p=b[pth[0]];b[pth[0]]=0
 for c in cp:b[c]=0
 e=pth[-1]
 if p==1 and e>=28:p=2
 if p==3 and e<4:p=4
 b[e]=p;return bytes(b)
VT=[[0]*32,[100+PM[i]for i in range(32)],[200+PK[i]for i in range(32)],[-100-PM[31-i]for i in range(32)],[-200-PK[31-i]for i in range(32)]]
def ev(bd):
 sc=0
 for i,p in enumerate(bd):sc+=VT[p][i]
 if sc:sc+=sc*(bd.count(0)-8)//96
 return sc
TT={}
ND=[0];BUD=[0]
class AB(Exception):0
def sr(bd,s,dep,al,be,ply,nc,gen=gen,app=app,ev=ev):
 if nc>=40:return 0
 ND[0]+=1
 if ND[0]>BUD[0]:raise AB
 mv,cp=gen(bd,s)
 if not mv:return -100000+ply
 if dep<=0 and not cp:return ev(bd)*s
 key=(bd,s,dep if dep>0 else 0)
 tt=TT.get(key);tm=None
 if tt:
  tm=tt[3]
  if tt[0]>=dep:
   if tt[2]==0:return tt[1]
   if tt[2]==1:al=max(al,tt[1])
   else:be=min(be,tt[1])
   if al>=be:return tt[1]
 def os_(m):
  pth,c2=m
  if pth==tm:return 1<<28
  v=0
  if c2:v=10000+sum(300 if bd[c]in(2,4)else 100 for c in c2)
  e=pth[-1]
  if (s>0 and e>=28)or(s<0 and e<4):v+=600
  v+=PM[e]-PM[pth[0]]if s>0 else PM[31-e]-PM[31-pth[0]]
  return v
 mv.sort(key=os_,reverse=True)
 a0=al;best=-10**9;bm=None;d2=dep-1 if dep>0 else 0
 for m in mv:
  nb=app(bd,m);n2=0 if m[1]else nc+1
  if bm is None:v=-sr(nb,-s,d2,-be,-al,ply+1,n2)
  else:
   v=-sr(nb,-s,d2,-al-1,-al,ply+1,n2)
   if al<v<be:v=-sr(nb,-s,d2,-be,-al,ply+1,n2)
  if v>best:best=v;bm=m[0]
  if v>al:al=v
  if al>=be:break
 TT[key]=(dep,best,0 if a0<best<be else 1 if best>=be else 2,bm)
 if len(TT)>10**5:TT.clear()
 return best
def choose(pos,legal):
 q=pos.split();bd=bytes(CD[ch]for ch in q[0]);s=1 if q[1]=="b"else-1;nc=int(q[2])
 gm,_=gen(bd,s)
 d={"".join(nm(i)for i in m[0]):m for m in gm}
 cand=[]
 for t in legal:
  m=d.get(t)
  if m is None:
   pth=tuple(sq(t[i:i+2])for i in range(0,len(t),2))
   m=(pth,tuple((a+b)//2 for a,b in zip(pth,pth[1:])if abs(R[a]-R[b])==2))
  cand.append((t,m))
 if len(cand)==1:return cand[0][0]
 n=32-bd.count(0)
 BUD[0]=28000 if n<=7 else 17000 if n<=13 else 12000 if n<=19 else 9000
 ND[0]=0;bt=cand[0][0]
 for dep in range(1,16):
  try:
   al=-10**9;cb=None
   for t,m in cand:
    v=-sr(app(bd,m),-s,dep-1,-10**9,10**9,1,0 if m[1] else nc+1)
    if v>al:al=v;cb=t
  except AB:break
  bt=cb
 return bt
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r)as x:return json.load(x)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
