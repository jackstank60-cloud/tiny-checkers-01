import json,os,sys
from urllib.request import*
V=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
T={};N=[0];B=9000;H={}
def P(p,b):
 q=Request(V+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
def D(p,s):return(7,9,-7,-9)if abs(p)==2 else((7,9)if s>0 else(-7,-9))
def J(b,s,i,pa,ca,o):
 p=b[i];f=0
 for d in D(p,s):
  j=i+d;k=i+2*d
  if 0<=k<64 and abs((k&7)-(i&7))==2 and b[j]*s<0 and b[k]==0:
   f=1;v=b[j];b[i]=0;b[j]=0;b[k]=p
   if(p==1 and k>55)or(p==-1 and k<8):o.append((pa+(k,),ca+(j,)))
   else:J(b,s,k,pa+(k,),ca+(j,),o)
   b[i]=p;b[j]=v;b[k]=0
 if not f and len(pa)>1:o.append((pa,ca))
def M(b,s):
 c=[];t=[]
 for i,p in enumerate(b):
  if p*s>0:
   J(b,s,i,(i,),(),c)
   for d in D(p,s):
    j=i+d
    if 0<=j<64 and abs((j&7)-(i&7))==1 and b[j]==0:t.append(((i,j),()))
 return c or t
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i>>3;f=i&7
   w=(r if p>0 else 7-r)*6+3-abs(f-3) if abs(p)==1 else 8-abs(f-3)-abs(r-3)
   t+=((100 if abs(p)==1 else 130)+w)*(1 if p>0 else -1)
 return t*s
def A(b,m):
 pa,ca=m;p=b[pa[0]];t=[p]+[b[x] for x in ca];b[pa[0]]=0
 for c in ca:b[c]=0
 e=pa[-1]
 if p==1 and e>55:p=2
 if p==-1 and e<8:p=-2
 b[e]=p;return t
def U(b,m,t):
 pa,ca=m;b[pa[0]]=t[0]
 for c,v in zip(ca,t[1:]):b[c]=v
 b[pa[-1]]=0
class X(Exception):pass
def Q(b,s,a,be,pl):
 m=M(b,s)
 if not m:return-100000+pl
 if m[0][1]:
  z=-10**6
  for x in m:
   t=A(b,x);v=-Q(b,-s,-be,-a,pl+1);U(b,x,t)
   if v>z:z=v
   if z>=be:return z
  return z
 return E(b,s)
def S(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>B:raise X
 if d==0:return Q(b,s,a,be,pl)
 k=(tuple(b),s,d);e=T.get(k)
 if e:
  ed,v,fl,bm=e
  if ed>=d:
   if fl==0:return v
   if fl==1 and v>=be:return v
   if fl==2 and v<=a:return v
 m=M(b,s)
 if not m:return-100000+pl
 if e and e[3] in m:m.remove(e[3]);m.insert(0,e[3])
 if pl in H and H[pl] in m:m.remove(H[pl]);m.insert(0,H[pl])
 ao=a;z=-10**6;bm=m[0]
 for x in m:
  t=A(b,x);v=-S(b,-s,d-1,-be,-a,pl+1);U(b,x,t)
  if v>z:z=v;bm=x
  if z>a:a=z
  if a>=be:
   if not x[1]:H[pl]=x
   break
 T[k]=(d,z,2 if z<=ao else(1 if z>=be else 0),bm)
 if len(T)>200000:T.clear()
 return z
def G(b,s):
 m=M(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 N[0]=0;z=m[0]
 for d in range(1,13):
  try:
   c=None;w=-10**6;a=-10**6;o=list(m)
   if z in o:o.remove(z);o.insert(0,z)
   for x in o:
    t=A(b,x);v=-S(b,-s,d-1,-10**6,-a,1);U(b,x,t)
    if v>a:a=v
    if v>w:w=v;c=x
   z=c
  except X:break
 return z
def R(b,s):
 m=G(b,s)
 if m is None:return None
 return"".join("abcdefgh"[x&7]+str((x>>3)+1)for x in m[0])
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 T.clear()
 while g["status"]=="your_move":
  b=[0]*64
  for i,ch in enumerate(g["position"].split()[0]):
   r=i>>2;f=(i&3)*2+(r&1)
   b[r*8+f]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
  s=1 if g["colour"]=="black" else-1
  mv=R(b,s)
  if mv is None:
   g=P("/resign",{"game":g["game"]});break
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
