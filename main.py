import json,os,sys,urllib.request
N=['abcdefgh'[(i%4)*2+i//4%2]+str(i//4+1) for i in range(32)]
S=[];J=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2
 for a,b in ((1,-1),(1,1),(-1,-1),(-1,1)):
  S.append((r+a)*4+(f+b)//2 if 0<=r+a<8 and 0<=f+b<8 else -1)
  J.append((r+2*a)*4+(f+2*b)//2 if 0<=r+2*a<8 and 0<=f+2*b<8 else -1)
D={1:range(2),2:range(4),5:range(2,4),6:range(4)}
def gen(B,s):
 b=list(B);caps=[];steps=[]
 def jump(i,p,path,n):
  found=False
  for d in D[p]:
   k=i*4+d;j=J[k];m=S[k]
   if j>=0 and not b[j] and b[m] and b[m]>>2!=s:
    found=True;q=b[m];b[i]=b[m]=0;b[j]=p
    crown=p%4==1 and (j<4 if s else j>=28)
    if crown:
     b[j]=p+1;caps.append((path+(j,),bytes(b),n+1))
    else:jump(j,p,path+(j,),n+1)
    b[j]=0;b[m]=q;b[i]=p
  if not found and n:caps.append((path,bytes(b),n))
 for i,p in enumerate(b):
  if p and p>>2==s:jump(i,p,(i,),0)
 if caps:return caps
 for i,p in enumerate(b):
  if p and p>>2==s:
   for d in D[p]:
    j=S[i*4+d]
    if j>=0 and not b[j]:
     b[i]=0;b[j]=p+(p%4==1 and (j<4 if s else j>=28))
     steps.append(((i,j),bytes(b),0));b[j]=0;b[i]=p
 return steps
V=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;c=7-abs(7-2*f)-abs(7-2*r)
 V.append((0,100+3*r+(8 if r==0 else 0)+c,158+2*c,0,0,-100-3*(7-r)-(8 if r==7 else 0)-c,-158-2*c))
LIMIT=8000
class Stop(Exception):pass
def search(B,s,q,d,a,z,h):
 global nodes
 if nodes>=LIMIT:raise Stop
 nodes+=1
 if q>=40:return 0
 key=(B,s,q);old=T.get(key);aa=a
 if old and old[0]>=d:
  _,v,flag,_=old
  if abs(v)>9900:v-=h if v>0 else -h
  if flag==0 or flag==1 and v>=z or flag==-1 and v<=a:return v
 moves=gen(B,s)
 if not moves:return -10000+h
 capture=moves[0][2]
 if d<=0 and not capture:
  v=sum(V[i][p] for i,p in enumerate(B))
  return (v if s==0 else -v)+len(moves)*2
 best=-20000;bm=None
 hint=old[3] if old else None
 moves.sort(key=lambda m:(m[0]==hint,m[2]*100+(B[m[0][0]]%4==1 and m[1][m[0][-1]]%4==2)*50+H.get((s,m[0]),0)),reverse=True)
 for path,C,n in moves:
  args=(C,1-s,0 if n else q+1,max(0,d-1))
  v=-search(*args,-z if bm is None else -a-1,-a,h+1)
  if bm is not None and a<v<z:v=-search(*args,-z,-a,h+1)
  if v>best:best=v;bm=path
  if v>a:a=v
  if a>=z:
   if not n:H[s,path]=H.get((s,path),0)+d*d
   break
 value=best+(h if best>0 else -h) if abs(best)>9900 else best
 T[key]=(d,value,-1 if best<=aa else 1 if best>=z else 0,bm)
 return best
def choose(position,legal):
 global T,H,nodes,depth
 text,s,q=position.split();B=bytes('.bB..wW'.index(p) for p in text);s=int(s=='w');q=int(q)
 T={};H={};nodes=0;depth=0
 if len(legal)==1:return legal[0]
 answer=legal[0]
 for d in range(1,65):
  try:
   v=search(B,s,q,d,-20000,20000,0)
   path=T[B,s,q][3];answer=''.join(N[i] for i in path);depth=d
   if abs(v)>9900:break
  except Stop:break
 return answer

def post(path,body):
 req=urllib.request.Request(os.environ['MAKEFUN_ENV_URL']+path,data=json.dumps(body).encode(),headers={'content-type':'application/json'})
 with urllib.request.urlopen(req) as r:return json.load(r)
if __name__=='__main__':
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':g=post('/move',{'game':g['game'],'move':choose(g['position'],g['legal_moves'])})
  print('game',g['game'],g['outcome'],g['reason'],file=sys.stderr)
 print('done:',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
