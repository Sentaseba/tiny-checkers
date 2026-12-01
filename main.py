import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urllib.request.urlopen(q))
D=((1,-1),(1,1),(-1,-1),(-1,1))
N=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1);t=[]
 for dr,df in D:
  r2,f2=r+dr,f+df
  t.append(r2*4+(f2-(r2&1))//2 if 0<=r2<8 and 0<=f2<8 else -1)
 N.append(tuple(t))
TR=[]
for i in range(256):
 v=0
 for j in range(8):
  if i>>j&1:v|=1<<(7-j)
 TR.append(v)
def rev(x):
 return TR[x&255]<<24|TR[x>>8&255]<<16|TR[x>>16&255]<<8|TR[x>>24]
MV=[];KV=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1)
 v=100+(0,3,6,10,15,21,28,36)[r]
 if r==0:v+=6
 elif r==1:v+=2
 if f in(3,4):v+=3
 elif f in(2,5):v+=1
 elif r>0:v-=3
 MV.append(v);KV.append(300+2*min(f,7-f)+min(r,7-r))
def ev(S):
 m,k,e,ek=S;t=0;x=m
 while x:
  b=x&-x;t+=MV[b.bit_length()-1];x^=b
 x=k
 while x:
  b=x&-x;t+=KV[b.bit_length()-1];x^=b
 x=e
 while x:
  b=x&-x;t-=MV[31-(b.bit_length()-1)];x^=b
 x=ek
 while x:
  b=x&-x;t-=KV[b.bit_length()-1];x^=b
 return t
def dfs(pos,king,m,k,e,ek,path,cv,res):
 occ=m|k|e|ek;foe=e|ek;out=False
 for d in((0,1,2,3)if king else(0,1)):
  a=N[pos][d]
  if a<0:continue
  b=N[a][d]
  if b<0 or(occ>>b)&1 or not(foe>>a)&1:continue
  out=True;w=300 if(ek>>a)&1 else 100
  if(ek>>a)&1:e2,ek2=e,ek^(1<<a)
  else:e2,ek2=e^(1<<a),ek
  if king:dfs(b,True,m,k^(1<<pos)|(1<<b),e2,ek2,path+(b,),cv+w,res)
  elif b>=28:res.append((path+(b,),(rev(e2),rev(ek2),rev(m^(1<<pos)),rev(k|(1<<b))),cv+w+60))
  else:dfs(b,False,m^(1<<pos)|(1<<b),k,e2,ek2,path+(b,),cv+w,res)
 if not out and len(path)>1:res.append((path,(rev(e),rev(ek),rev(m),rev(k)),cv))
def gen(S):
 m,k,e,ek=S;occ=m|k|e|ek;res=[]
 x=m
 while x:
  b=x&-x;dfs(b.bit_length()-1,False,m,k,e,ek,(b.bit_length()-1,),0,res);x^=b
 x=k
 while x:
  b=x&-x;dfs(b.bit_length()-1,True,m,k,e,ek,(b.bit_length()-1,),0,res);x^=b
 if res:return res,True
 x=m
 while x:
  b=x&-x;p=b.bit_length()-1;x^=b
  for d in(0,1):
   t=N[p][d]
   if t>=0 and not(occ>>t)&1:
    if t>=28:res.append(((p,t),(rev(e),rev(ek),rev(m^(1<<p)),rev(k|(1<<t))),900))
    else:res.append(((p,t),(rev(e),rev(ek),rev(m^(1<<p)|(1<<t)),rev(k)),MV[t]-MV[p]))
 x=k
 while x:
  b=x&-x;p=b.bit_length()-1;x^=b
  for d in(0,1,2,3):
   t=N[p][d]
   if t>=0 and not(occ>>t)&1:res.append(((p,t),(rev(e),rev(ek),rev(m),rev(k^(1<<p)|(1<<t))),KV[t]-KV[p]))
 return res,False
TT={};ND=0;BUD=8000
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
 if d<=0 and not cap:return ev(S)
 mv.sort(key=lambda z:-z[2])
 if en and en[3]:
  for i,z in enumerate(mv):
   if z[0]==en[3]:mv.insert(0,mv.pop(i));break
 best=-10**9;bp=None;aa=a;fst=True
 nd=d-(0 if cap else 1)if d>0 else 0;ncc=0 if cap else nc+1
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
def apply_path(S,path):
 m,k,e,ek=S;p=path[0];king=(k>>p)&1
 for x,y in zip(path,path[1:]):
  if abs((y>>2)-(x>>2))==2:
   r1,f1=x>>2,(x&3)*2+(x>>2&1);r2,f2=y>>2,(y&3)*2+(y>>2&1)
   mid=((r1+r2)//2)*4+(((f1+f2)//2)-(((r1+r2)//2)&1))//2
   if(e>>mid)&1:e^=1<<mid
   else:ek^=1<<mid
 if king:k=k^(1<<p)|(1<<path[-1])
 elif path[-1]>=28:m^=1<<p;k|=1<<path[-1]
 else:m=m^(1<<p)|(1<<path[-1])
 return(rev(e),rev(ek),rev(m),rev(k))
def choose(S,legal,nc,tp,flip):
 global ND
 mv,cap=gen(S)
 def nm(path):return "".join("abcdefgh"[((31-i if flip else i)&3)*2+(((31-i if flip else i)>>2)&1)]+str(((31-i if flip else i)>>2)+1)for i in path)
 ok=[z for z in mv if nm(z[0])in legal]
 if not ok:
  ok=[]
  for s in legal:
   path=tuple((int(s[i+1])-1)*4+("abcdefgh".index(s[i])-((int(s[i+1])-1)&1))//2 for i in range(0,len(s),2))
   if flip:path=tuple(31-i for i in path)
   ok.append((path,apply_path(S,path),0))
 if len(ok)==1:return ok[0][0]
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
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  ps=g["position"].split();bm=bk=wm=wk=0
  for i,ch in enumerate(ps[0]):
   if ch=="b":bm|=1<<i
   elif ch=="B":bk|=1<<i
   elif ch=="w":wm|=1<<i
   elif ch=="W":wk|=1<<i
  nc=int(ps[2]);tp=g["plies"]
  if ps[1]=="b":S=(bm,bk,wm,wk);flip=False
  else:S=(rev(wm),rev(wk),rev(bm),rev(bk));flip=True
  path=choose(S,set(g["legal_moves"]),nc,tp,flip)
  if flip:path=tuple(31-i for i in path)
  mvstr="".join("abcdefgh"[(i&3)*2+(i>>2&1)]+str((i>>2)+1)for i in path)
  g=post("/move",{"game":g["game"],"move":mvstr})
print("done",file=sys.stderr)
