import json,os,sys
from urllib.request import Request,urlopen
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,b):
 q=Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urlopen(q))
N=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1);t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2,f2=r+dr,f+df
  t.append(r2*4+(f2-(r2&1))//2 if 0<=r2<8 and 0<=f2<8 else -1)
 N.append(tuple(t))
TR=[int(f"{i:08b}"[::-1],2)for i in range(256)]
def rev(x):
 return TR[x&255]<<24|TR[x>>8&255]<<16|TR[x>>16&255]<<8|TR[x>>24]
def fl(S):return(rev(S[2]),rev(S[3]),rev(S[0]),rev(S[1]))
MV=[];KV=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1)
 v=100+(0,3,6,10,15,21,28,36)[r]+(6 if r==0 else 2 if r==1 else 0)+(3 if f in(3,4)else 1 if f in(2,5)else-3 if r>0 else 0)
 MV.append(v);KV.append(300+2*min(f,7-f)+min(r,7-r))
M2=[MV[31-i]for i in range(32)]
def ev(S):
 t=0
 for x,T,s in((S[0],MV,1),(S[1],KV,1),(S[2],M2,-1),(S[3],KV,-1)):
  while x:
   b=x&-x;t+=s*T[b.bit_length()-1];x^=b
 return t
def dfs(pos,king,m,k,e,ek,path,cv,res):
 occ=m|k|e|ek;foe=e|ek;out=False
 for d in((0,1,2,3)if king else(0,1)):
  a=N[pos][d]
  if a<0:continue
  b=N[a][d]
  if b<0 or(occ>>b)&1 or not(foe>>a)&1:continue
  out=True;w=300 if(ek>>a)&1 else 100
  e2,ek2=e&~(1<<a),ek&~(1<<a)
  if king:dfs(b,True,m,k^(1<<pos)|(1<<b),e2,ek2,path+(b,),cv+w,res)
  elif b>=28:res.append((path+(b,),fl((m^(1<<pos),k|(1<<b),e2,ek2)),cv+w+60))
  else:dfs(b,False,m^(1<<pos)|(1<<b),k,e2,ek2,path+(b,),cv+w,res)
 if not out and len(path)>1:res.append((path,fl((m,k,e,ek)),cv))
def gen(S):
 m,k,e,ek=S;occ=m|k|e|ek;res=[]
 for x,ik in((m,0),(k,1)):
  while x:
   b=x&-x;dfs(b.bit_length()-1,ik,m,k,e,ek,(b.bit_length()-1,),0,res);x^=b
 if res:return res,True
 for x,ds,ik in((m,(0,1),0),(k,(0,1,2,3),1)):
  while x:
   b=x&-x;p=b.bit_length()-1;x^=b
   for d in ds:
    t=N[p][d]
    if t>=0 and not(occ>>t)&1:
     if ik:res.append(((p,t),fl((m,k^(1<<p)|(1<<t),e,ek)),KV[t]-KV[p]))
     elif t>=28:res.append(((p,t),fl((m^(1<<p),k|(1<<t),e,ek)),900))
     else:res.append(((p,t),fl((m^(1<<p)|(1<<t),k,e,ek)),MV[t]-MV[p]))
 return res,False
TT={};ND=0;BUD=5000
class TO(Exception):pass
def srch(S,d,a,b,nc,tp):
 global ND;ND+=1
 if ND>BUD:raise TO
 if nc>=40 or tp>=400:return 0
 en=TT.get(S)
 if en and en[0]>=d:
  v,f=en[1],en[2]
  if f==0:return v
  if f==1:a=max(a,v)
  else:b=min(b,v)
  if a>=b:return v
 mv,cap=gen(S)
 if not mv:return-100000-d
 if d<=0 and not cap:return ev(S)+3*(len(mv)-len(gen(fl(S))[0]))
 mv.sort(key=lambda z:-z[2])
 if en and en[3]:
  for i,z in enumerate(mv):
   if z[0]==en[3]:mv.insert(0,mv.pop(i));break
 best=-10**9;bp=None;aa=a;fst=True
 nd=max(d-(0 if cap else 1),0);ncc=0 if cap else nc+1
 for path,S2,_ in mv:
  if fst:v=-srch(S2,nd,-b,-a,ncc,tp+1);fst=False
  else:
   v=-srch(S2,nd,-a-1,-a,ncc,tp+1)
   if a<v<b:v=-srch(S2,nd,-b,-a,ncc,tp+1)
  if v>best:best,bp=v,path
  if v>a:a=v
  if a>=b:break
 if d>=2:TT[S]=(d,best,0 if aa<best<b else(1 if best>=b else 2),bp)
 return best
def sq(i):return"abcdefgh"[(i&3)*2+(i>>2&1)]+str((i>>2)+1)
def choose(S,legal,nc,tp,flip):
 global ND
 mv,cap=gen(S)
 ok=[z for z in mv if "".join(sq(31-i if flip else i)for i in z[0])in legal]
 if not ok:return legal[0]
 def nm(path):return "".join(sq(31-i if flip else i)for i in path)
 if len(ok)==1:return nm(ok[0][0])
 best=ok[0][0];d=2
 while d<=40:
  ND=0;cur=None;v0=-10**9;a=-10**9
  try:
   for path,S2,_ in ok:
    v=-srch(S2,d-1,-10**9,-a,0 if cap else nc+1,tp+1)
    if v>v0:v0,cur=v,path
    if v>a:a=v
  except TO:break
  if cur is None:break
  best=cur;d+=1
 return nm(best)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  ps=g["position"].split();B=[0,0,0,0]
  for i,ch in enumerate(ps[0]):
   j="bBwW".find(ch)
   if j>=0:B[j]|=1<<i
  bm,bk,wm,wk=B;nc=int(ps[2]);tp=g["plies"]
  if ps[1]=="b":S=(bm,bk,wm,wk);flip=False
  else:S=(rev(wm),rev(wk),rev(bm),rev(bk));flip=True
  g=post("/move",{"game":g["game"],"move":choose(S,g["legal_moves"],nc,tp,flip)})
