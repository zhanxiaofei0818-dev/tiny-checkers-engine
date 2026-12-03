import json,os,urllib.request as U
EU=os.environ["MAKEFUN_ENV_URL"];bc=int.bit_count
S=[];F=[];N=[];P=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);F.append(f);N.append("abcdefgh"[f]+str(r+1));a=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df;a.append(r1*4+(f1>>1)if 0<=r1<8 and 0<=f1<8 else-1)
 S.append(a);P.append((0,1,3,6,10,16,24,0)[r]+3*(1<r<6)*(1<f<6)-(f%7==0)+(2,8,4,8)[f>>1]*(r==0))
J=[[S[l][d]if(l:=S[s][d])>=0 else-1 for d in range(4)]for s in range(32)]
MB=[sum(1<<t for t in S[s][:2]if t>=0)for s in range(32)];MW=[sum(1<<t for t in S[s][2:]if t>=0)for s in range(32)]
def E(B,W,K,y,q):
 o=B|W;s=v=0;m=o
 while m:
  x=(m&-m).bit_length()-1;m&=m-1;b=B>>x&1;g=1 if b else-1;k=K>>x&1;v+=g*(100+75*k);s+=g*((4*(min(F[x],7-F[x])+min(x//4,7-x//4))-8)if k else P[x]if b else P[31-x]);s+=2*g*bc(((MB[x]|MW[x])if k else MB[x]if b else MW[x])&~o)
  if not k:
   r=x>>2;a=r-3 if b else 4-r
   if a>=0:
    en=W if b else B
    while en:
     t=(en&-en).bit_length()-1;en&=en-1;dr=(t//4-r)*g
     if dr>0 and abs(F[t]-F[x])<=dr:break
    else:s+=g*(26+10*a)
 s+=v*(120-bc(o))//96
 if not o&~K and-1<=bc(B&K)-bc(W&K)<=1:s//=3
 s+=2*q*((v<-50)-(v>50));return-s if y else s
def C(f,s,k,D,o,t,c,P,O,y):
 a=0
 for d in D:
  if(l:=J[s][d])<0 or o>>l&1 or not t>>(m:=S[s][d])&1:continue
  a=1;nc=c|1<<m;P.append(l)
  if not k and l>>2==7-7*y:O.append((f|l<<5|nc<<10,tuple(P)))
  else:C(f,l,k,D,o^(1<<m),t^(1<<m),nc,P,O,y)
  P.pop()
 if not a and c:O.append((f|s<<5|c<<10,tuple(P)))
def G(B,W,K,y,R=0):
 u,t=(W,B)if y else(B,W);o=B|W;O=[];Q=[]
 while u:
  s=(u&-u).bit_length()-1;u&=u-1;k=K>>s&1;D=((0,1),(2,3),(0,1,2,3))[2*k or y];n=len(O);C(s,s,k,D,o^(1<<s),t,0,[s],O,y)
  if len(O)==n:Q+=[(s|to<<5,(s,to))if R else s|to<<5 for d in D if(to:=S[s][d])>=0 and not o>>to&1]
 return(O if R else[m for m,_ in O],1)if O else(Q,0)
def RT(B,W,K,y):return list({m:p for m,p in G(B,W,K,y,1)[0]}.items())
def A(B,W,K,y,mv):
 fb=1<<(f:=mv&31);tb=1<<(t:=mv>>5&31);c=mv>>10;K&=~c
 if K>>f&1:K^=fb|tb
 elif t>>2==7-7*y:K|=tb
 return(B&~c,W^fb|tb,K)if y else(B^fb|tb,W&~c,K)
T={};H=[0]*2048;ND=BD=MV=0;AB=0
def O(ms,y,tm):return sorted(ms,key=lambda mv:-((mv==tm)<<24|bc(mv>>10)<<20|H[y*1024+(mv&1023)]))
def SR(B,W,K,y,q,d,a,b):
 global ND,AB;ND+=1
 if ND&1023==0 and ND>BD:AB=1;return 0
 if q>=40:return 0
 tm=-1;e=T.get(k:=(B,W,K,y,q>23 and q))
 if e:
  ed,fl,s,tm=e
  if ed>=d and(1,s>=b,s<=a)[fl]:return s
 ms,ic=G(B,W,K,y)
 if not ms:return-100000
 if d<=0 and not ic:return E(B,W,K,y,q)
 d+=len(ms)==1 and d<64;ms=O(ms,y,tm);be=-100001
 for i,mv in enumerate(ms):
  nq=0 if mv>>10 else q+1
  if i==0:s=-SR(*A(B,W,K,y,mv),y^1,nq,d-1,-b,-a)
  else:
   s=-SR(*A(B,W,K,y,mv),y^1,nq,d-1,-a-1,-a)
   if not AB and a<s<b:s=-SR(*A(B,W,K,y,mv),y^1,nq,d-1,-b,-a)
  if AB:return 0
  if s>be:be,bm=s,mv
  a=max(a,s)
  if a>=b:H[y*1024+(mv&1023)]+=d*d+1;break
 T[k]=(d,(be>=b)+2*(be<a),be,bm);return be
def CH(B,W,K,y,q,pl,bg=0):
 global ND,BD,AB;R=RT(B,W,K,y)
 MV%50 or T.clear()
 o=B|W;BD=bg or(3600 if not o&~K else 1000*(18,12,10,9,8,7)[min(5,max(0,(bc(o)-3)//2))])
 if not bg:
  if pl>60:BD=BD*2//(4 if pl>120 else 3)
  BD//=1+(q>=24);BD=BD*(100,65,45,30)[sum(MV>x for x in(274,499,799))]//100
 bp=R[0][1];ND=0;AB=0
 for d in range(1,65):
  a=-100000;L=[]
  for mv,p in R:
   s=-SR(*A(B,W,K,y,mv),y^1,0 if mv>>10 else q+1,d-1,-100000,-a)
   if AB:break
   L.append((s,mv,p));a=max(a,s)
  if AB:break
  L.sort(key=lambda t:-t[0]);R=[(m,p)for _,m,p in L];bp=L[0][2]
 return"".join(N[s]for s in bp)
def parse(p):
 a,b,c=p.split();B=W=K=0
 for i,ch in enumerate(a):
  v=1<<i;B|=v*(ch in"bB");W|=v*(ch in"wW");K|=v*ch.isupper()
 return B,W,K,b!="b",int(c)
def post(p,b):return json.load(U.urlopen(U.Request(EU+p,data=json.dumps(b).encode())))
def pick(g,pl):
 global MV;MV+=1;B,W,K,y,q=parse(g["position"]);mv=CH(B,W,K,y,q,pl)
 return mv if mv in g["legal_moves"]else max(g["legal_moves"],key=len)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 pl=4-(g["position"].split()[1]=="w")
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":pick(g,pl)});pl+=2
