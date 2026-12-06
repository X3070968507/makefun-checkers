import json,os,random,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL","")
XY=[((i%4)*2+(i//4)%2,i//4)for i in range(32)]
AT={p:i for i,p in enumerate(XY)}
NM=[chr(97+x)+str(y+1)for x,y in XY]
NB=[[(dy,AT.get((x+dx,y+dy),-1),AT.get((x+2*dx,y+2*dy),-1))
 for dx,dy in((1,1),(-1,1),(1,-1),(-1,-1))]for x,y in XY]
PST=[[0,5,10,16,24,36,55,0][y]+(6 if 1<x<6 and 1<y<6 else 0)
 +(7 if y==0 else 3 if y==1 else 0)-(2 if x in(0,7)else 0)for x,y in XY]
KP=[int(7-abs(x-3.5)-abs(y-3.5))*2 for x,y in XY]
VAL=[[-(165+KP[i]),-(100+PST[31-i]),0,100+PST[i],165+KP[i]]for i in range(32)]
R=random.Random(7)
Z=[[R.getrandbits(64)for _ in range(32)]for _ in range(5)]
ZS=R.getrandbits(64);NZ=[R.getrandbits(64)for _ in range(41)]
TT={};nodes=0;BUD=37500
def ev(b,nc):
 s=t=0
 for i,p in enumerate(b):
  if p:s+=VAL[i][p+2];t+=1
 s+=s*(24-t)//28
 if s:s-=2*nc*(1 if s>0 else-1)
 return s
def chain(b,s,i,p,king,path,caps,out):
 ext=0
 for dy,st,la in NB[i]:
  if(king or dy==s)and st>=0 and la>=0 and b[st]*s<0 and b[la]==0:
   ext=1;cap=b[st];b[st]=0;b[i]=0;b[la]=p
   if not king and la//4==7*(s>0):out.append((path+(la,),caps+((st,cap),)))
   else:chain(b,s,la,p,king,path+(la,),caps+((st,cap),),out)
   b[st]=cap;b[i]=p;b[la]=0
 if not ext and caps:out.append((path,caps))
def gen(b,s):
 caps=[];steps=[]
 for i,p in enumerate(b):
  if p*s>0:
   king=abs(p)==2
   for dy,st,la in NB[i]:
    if(king or dy==s)and st>=0:
     q=b[st]
     if q==0:steps.append(((i,st),()))
     elif q*s<0 and la>=0 and b[la]==0:chain(b,s,i,p,king,(i,),(),caps)
 return caps or steps
def do(b,m,s,h):
 path,caps=m;p=b[path[0]];b[path[0]]=0;h^=Z[p+2][path[0]]
 for c,q in caps:b[c]=0;h^=Z[q+2][c]
 e=path[-1];np=2*s if abs(p)==1 and e//4==7*(s>0)else p
 b[e]=np;h^=Z[np+2][e]^ZS
 return p,np,h
def undo(b,m,p):
 path,caps=m;b[path[-1]]=0;b[path[0]]=p
 for c,q in caps:b[c]=q
def order(b,moves,tm):
 moves.sort(key=lambda m:-((m==tm)*1048576
  +sum(100+65*(abs(q)==2)for c,q in m[1])
  +(60 if abs(b[m[0][0]])==1 and m[0][-1]//4 in(0,7)else 0)))
def search(b,s,d,al,be,nc,ply,h):
 global nodes;nodes+=1
 if nodes>BUD:raise Exception
 if nc>=40:return 0
 moves=gen(b,s)
 if not moves:return-99999+ply
 if d<=0 and not moves[0][1]:return ev(b,nc)*s
 key=h^NZ[nc];ent=TT.get(key);tm=None
 if ent:
  ed,flag,val,tm=ent
  if ed>=d:
   if flag==0:return val
   if flag==1 and val>=be:return val
   if flag==2 and val<=al:return val
 order(b,moves,tm)
 best=-10**9;bm=moves[0];a0=al
 for j,m in enumerate(moves):
  p,np,nh=do(b,m,s,h);nn=0 if m[1]else nc+1;nd=d-1 if d>0 else 0
  if d>=3 and j>=3 and not m[1]:
   v=-search(b,-s,nd-1,-al-1,-al,nn,ply+1,nh)
   if v>al:v=-search(b,-s,nd,-be,-al,nn,ply+1,nh)
  else:v=-search(b,-s,nd,-be,-al,nn,ply+1,nh)
  undo(b,m,p)
  if v>best:best,bm=v,m
  if v>al:al=v
  if al>=be:break
 if len(TT)<6e5:TT[key]=(d,2 if best<=a0 else 1 if best>=be else 0,best,bm)
 return best
def choose(pos,legal):
 if len(legal)==1:return legal[0]
 f=pos.split()
 b=["Ww.bB".index(c)-2 for c in f[0]];s=1 if f[1]=="b"else-1;nc=int(f[2])
 moves=gen(b,s)
 if not moves:return legal[0]
 global nodes,BUD
 pc=sum(map(bool,b));BUD=48000 if pc<=10 else 38000 if pc<=16 else 28000
 if len(TT)>5e5:TT.clear()
 h=0
 for i,p in enumerate(b):
  if p:h^=Z[p+2][i]
 if s<0:h^=ZS
 nodes=0;best=moves[0]
 for d in range(1,41):
  order(b,moves,best);al=-10**9;cur=best;cv=-10**9
  try:
   for m in moves:
    p,np,nh=do(b,m,s,h)
    v=-search(b,-s,d-1,-10**9,-al,0 if m[1]else nc+1,1,nh)
    undo(b,m,p)
    if v>cv:cv,cur=v,m
    if v>al:al=v
  except Exception:break
  best=cur
  if cv>90000 or nodes>BUD//3:break
 mv="".join(NM[i]for i in best[0])
 return mv if mv in legal else legal[0]
def post(path,body):
 req=U.Request(E+path,data=json.dumps(body).encode(),
  headers={"content-type":"application/json"})
 with U.urlopen(req)as r:return json.load(r)
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],
    "move":choose(g["position"],g["legal_moves"])})
if __name__=="__main__":main()
