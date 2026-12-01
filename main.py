import json as J,os,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL","")
M=100000
DF=(-1,1,-1,1)
DR=(1,1,-1,-1)
P=[[-1]*4 for _ in range(32)]
Jm=[[(-1,-1)]*4 for _ in range(32)]
for a in range(32):
 f=(a&3)*2+((a>>2)&1);r=a>>2
 for d in range(4):
  x,y=f+DF[d],r+DR[d]
  if 0<=x<8 and 0<=y<8:
   i=y*4+(x-(y&1))//2;P[a][d]=i
   X,Y=f+2*DF[d],r+2*DR[d]
   if 0<=X<8 and 0<=Y<8:Jm[a][d]=(i,Y*4+(X-(Y&1))//2)
MP=[6,6,6,6,5,5,5,5,10,14,14,10,15,19,19,15,20,24,24,20,25,29,29,25,30,30,30,30,35,35,35,35]
KP=[0,4,6,2,4,8,6,2,4,8,10,6,8,12,10,6,6,10,12,8,6,10,8,4,2,6,8,4,2,6,4,0]
V=[-175,-100,0,100,175]
W=[-x for x in KP[::-1]+MP[::-1]]+[0]*32+MP+KP
N=0
B=24000
T={};K=[0]*13
S=[0,0,0]
def tx(m):return "".join("abcdefgh"[(a&3)*2+((a>>2)&1)]+str((a>>2)+1) for a in m[0])
def ps(z):
 f=z.split()
 return [[1,2,-1,-2,0]["bBwW".find(ch)] for ch in f[0]],1 if f[1]=="b"else-1
def gn(b,s):
 c=[];t=[]
 for a in range(32):
  p=b[a]
  if p*s<=0:continue
  k=abs(p)==2;d=(0,1,2,3)if k else((0,1),(2,3))[s<0]
  b[a]=0;jf(b,a,d,(a,),0,0,0,c,s,not k);b[a]=p
  for e in d:
   u=P[a][e]
   if u>=0 and b[u]==0:t.append(((a,u),0,0,(not k) and (u>=28 if s==1 else u<4),0))
 return c or t
def jf(b,q,d,ph,cm,km,cs,o,s,mn):
 y=False
 for e in d:
  i,l=Jm[q][e]
  if l<0 or b[l]:continue
  v=b[i]
  if v*s>=0:continue
  y=True;b[i]=0
  nm=cm|(1<<i);nk=km|((1<<i) if abs(v)==2 else 0);ns=cs+V[abs(v)+2]
  if mn and (l>=28 if s==1 else l<4):o.append((ph+(l,),nm,nk,True,ns))
  else:jf(b,l,d,ph+(l,),nm,nk,ns,o,s,mn)
  b[i]=v
 if not y and cm:o.append((ph,cm,km,False,cs))
def mk(b,m,s):
 ph,cm,km,cr,cs=m;p=b[ph[0]];q=cm
 while q:
  l=q&-q;i=l.bit_length()-1;q^=l;v=b[i];b[i]=0;S[0]-=V[v+2];S[1]-=W[(v+2)*32+i];S[2]-=1
 b[ph[0]]=0
 n=2*s if cr else p;b[ph[-1]]=n
 S[1]-=W[(p+2)*32+ph[0]];S[1]+=W[(n+2)*32+ph[-1]]
 if cr:S[0]+=75*s
 return p
def um(b,m,s,p):
 ph,cm,km,cr,cs=m;n=b[ph[-1]]
 b[ph[-1]]=0;q=cm
 while q:
  l=q&-q;i=l.bit_length()-1;q^=l;v=(2 if km>>i&1 else 1)*-s;b[i]=v;S[0]+=V[v+2];S[1]+=W[(v+2)*32+i];S[2]+=1
 b[ph[0]]=p
 S[1]+=W[(p+2)*32+ph[0]];S[1]-=W[(n+2)*32+ph[-1]]
 if cr:S[0]-=75*s
def qs(b,s,al,be,pl):
 global N
 N+=1
 if N>B:raise Exception
 a,c,d=S;v=(a+c+(a*(24-d))//96)*s
 if v>=be:return v
 al=max(al,v)
 m=gn(b,s)
 if not m:return -M+pl
 if not m[0][1]:return al
 m.sort(key=lambda x:x[4],reverse=True)
 for x in m:
  p=mk(b,x,s)
  try:v=-qs(b,-s,-be,-al,pl+1)
  except Exception:um(b,x,s,p);raise
  um(b,x,s,p)
  if v>al:
   al=v
   if al>=be:return al
 return al
def od(m,t,p):
 m.sort(key=lambda x:1000000*(x==t)+500000*(x==K[p])+(x[1]and x[4]or 0),reverse=True)
def sr(b,s,d,al,be,pl):
 global N
 N+=1
 if N>B:raise Exception
 if d<=0:return qs(b,s,al,be,pl)
 k=(tuple(b),s);e=T.get(k);t=e[3]if e else None
 if e and e[0]>=d and (e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=al):return e[1]
 m=gn(b,s)
 if not m:return -M+pl
 od(m,t,pl)
 bs=-M-1;bm=None;ao=al
 for x in m:
  p=mk(b,x,s)
  try:v=-sr(b,-s,d-1,-be,-al,pl+1)
  except Exception:um(b,x,s,p);raise
  um(b,x,s,p)
  if v>bs:bs=v;bm=x
  al=max(al,bs)
  if al>=be:K[pl]=bm;T[k]=(d,bs,1,bm);return bs
 T[k]=(d,bs,0 if bs>ao else 2,bm);return bs
def rt(b,s,lg):
 global N,B
 m=gn(b,s)
 if not m:return lg[0]
 if len(m)==1:
  t=tx(m[0]);return t if t in lg else lg[0]
 bs=m[0]
 S[0]=sum(V[p+2] for p in b if p)
 S[1]=sum(W[(p+2)*32+a] for a,p in enumerate(b) if p)
 S[2]=32-b.count(0)
 B=24000 if S[2]>12 else 12000
 for d in range(1,13):
  N=0
  try:
   cb=None;cv=-M-1;al=-M-1;od(m,None,0)
   for x in m:
    p=mk(b,x,s)
    try:v=-sr(b,-s,d-1,-M,-al,1)
    except Exception:um(b,x,s,p);raise
    um(b,x,s,p)
    if v>cv:cv=v;cb=x
    al=max(al,v)
   if cb is not None:bs=cb
   if cv>M-100:break
  except Exception:break
 t=tx(bs)
 return t if t in lg else lg[0]
def pt(p,o):
 return J.load(U.urlopen(U.Request(E+p,data=J.dumps(o).encode(),headers={"content-type":"application/json"})))
def mn():
 while True:
  g=pt("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,s=ps(g["position"]);g=pt("/move",{"game":g["game"],"move":rt(b,s,g["legal_moves"])})
if __name__=="__main__":mn()
