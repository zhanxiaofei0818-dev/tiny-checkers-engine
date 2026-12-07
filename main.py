import json,os,urllib.request as U
EU=os.environ["MAKEFUN_ENV_URL"];bc=int.bit_count
S=[];F=[];R=range(32)
for s in R:
 r=s>>2;c=s&3;p=r&1;b=s+p;f=2*c+p;F+=f,
 S+=[t if-1<t<32 and-2<(t&3)-c<2 else-1 for t in(b+3,b+4,b-5,b-4)],
J=[[S[l][d]if~l else-1 for d,l in enumerate(x)]for x in S]
MB=[sum(1<<t for t in x[:2]if~t)for x in S];MW=[int(f"{MB[31-x]:032b}"[::-1],2)for x in R]
CB=[sum(1<<t for t in R if 0<(d:=t//4-x//4)>=abs(F[t]-F[x]))for x in R];CW=[int(f"{CB[31-x]:032b}"[::-1],2)for x in R]
P,KP=[[c-50 for c in t]for t in(b"6P?G/><49,8--3115;76CGB>F[TF2221",b"+12$:66(-<B.1GG11GG1.B<-(66:$21+")]
def E(B,W,K,y,q):
 m=o=B|W;np=bc(o);s=v=0
 while m:
  x=bc((m&-m)-1);m&=m-1;b=B>>x&1;g=2*b-1;k=K>>x&1;r=x>>2;v+=g*100*(1+k);a=(g*r+4-7*b)*(k<1)-k;mb=bc((MB[x]*(b|k)|MW[x]*(k|1-b))&~o);en=(W,B)[b^1];sp=(MB,MW)[b][x]&(o^en)>0
  s+=g*((KP[x]*(100+168*(np<9))//100 if k else P[x^31*(1-b)])+mb*(10-6*k)+10*sp*(k<1)-3*(a>1)*(2*sp-1)+(16*sum(~(l:=J[x][d])and en>>S[x][d]&1 and o>>l&1<1 for d in(range(2-2*b,4-2*b),range(4))[k])if b!=y else 0))
  if a>=0 and en&(CW,CB)[b][x]<1:s+=g*(16+6*a)
 s+=v*(120-np)//64
 if o&~K<1>(bc(B&K)-bc(W&K))**2-2:s//=3
 s+=4*q*((v<-50)-(v>50));return s*(1-2*y)+12
def C(f,s,k,D,o,t,c,P,O,y):
 a=0
 for d in D:
  if(l:=J[s][d])<0 or t>>(m:=S[s][d])&1<1 or o>>l&1:continue
  a=1;nc=c|1<<m;P+=l,
  if k<1 and l>>2==7-7*y:O+=(f|l<<5|nc<<10,P[:]),
  else:C(f,l,k,D,o^(1<<m),t^(1<<m),nc,P,O,y)
  P.pop()
 if not a and c:O+=(f|s<<5|c<<10,P[:]),
 return a
def G(B,W,K,y,R=0):
 u,t=(B,W)[::1-2*y];o=B|W;O=[];Q=[]
 while u:
  s=bc((u&-u)-1);u&=u-1;k=K>>s&1;D=(range(2*y,2*y+2),range(4))[k]
  if not C(s,s,k,D,o^(1<<s),t,0,[s],O,y):Q+=[(s|to<<5,(s,to))if R else s|to<<5 for d in D if~(to:=S[s][d])and o>>to&1<1]
 return(O if R else[*dict(O)],1)if O else(Q,0)
def RT(B,W,K,y):return[*dict(G(B,W,K,y,1)[0]).items()]
def A(B,W,K,y,mv):
 fb=1<<(f:=mv&31);tb=1<<(t:=mv>>5&31);c=mv>>10;K&=~c
 K^=fb^tb if K>>f&1 else tb*(t>>2==7-7*y)
 return(B&~c,W^fb|tb,K)if y else(B^fb|tb,W&~c,K)
T={};H=[0]*2048;KL=[0]*512;ND=BD=MV=AB=0
def SR(B,W,K,y,q,d,a,b,p):
 global ND,AB;ND+=1
 if ND&1023<1 and ND>BD:AB=1;return 0
 if q>39:return 0
 tm=-1;e=T.get(k:=(B,W,K,y,q*(q>23)))
 if e:
  ed,fl,s,tm=e;s+=p*((s<-9e4)-(s>9e4))
  if ed>=d and(1,s>=b,s<=a)[fl]:return s
 ms,ic=G(B,W,K,y)
 if not ms:return p-100000
 if d<1>ic:return E(B,W,K,y,q)
 d+=len(ms)<2 and d<64;ms.sort(key=lambda mv:-((mv==tm)<<24|bc(mv>>10)<<20|(mv==KL[p*2])<<17|(mv==KL[p*2+1])<<16|min(H[y<<10|mv&1023],65535)));be=-100001
 for i,mv in enumerate(ms):
  nq=(q+1)*(mv>>10<1);c=A(B,W,K,y,mv)
  if i<1:s=-SR(*c,y^1,nq,d-1,-b,-a,p+1)
  else:
   r=d>2 and i>2 and mv>>10<1 and(K>>(mv&31)&1 or mv>>7&7!=7-7*y)
   s=-SR(*c,y^1,nq,d-1-r,-a-1,-a,p+1)
   if not AB and a<s and(r or s<b):s=-SR(*c,y^1,nq,d-1,-b,-a,p+1)
  if AB:return 0
  if s>be:be,bm=s,mv
  a=max(a,s)
  if a>=b:
   H[y<<10|mv&1023]+=d*d+1
   if mv>>10<1:KL[p*2+1],KL[p*2]=KL[p*2],mv
   break
 T[k]=(d,(be>=b)+2*(be<a),be+p*((be>9e4)-(be<-9e4)),bm);return be
def CH(B,W,K,y,q,pl,bg=0):
 global ND,BD,AB;R=RT(B,W,K,y)
 MV%50 or T.clear()
 o=B|W;BD=bg or(3600 if o==K else 1000*(18,12,10,9,8,7)[min(5,max(0,(bc(o)-3)//2))])
 if not bg:
  if pl>60:BD=BD*2//(3+(pl>120))
  BD//=1+(q>23);BD=BD*(100,65,45,30)[(MV>274)+(MV>499)+(MV>799)]//100
 bp=R[0][1];ND=AB=0
 for d in range(64):
  a=-100000;L=[]
  for mv,p in R:
   s=-SR(*A(B,W,K,y,mv),y^1,(q+1)*(mv>>10<1),d,-100000,-a,1)
   if AB:break
   L+=(s,mv,p),;a=max(a,s)
  if AB:break
  L.sort(key=lambda t:-t[0]);R=[x[1:]for x in L];bp=L[0][2]
 return"".join(chr(97+F[s])+str(s//4+1)for s in bp)
def parse(p):
 a,b,c=p.split();B=W=K=0;v=1
 for ch in a:B|=v*(ch in"bB");W|=v*(ch in"wW");K|=v*(ch in"BW");v*=2
 return B,W,K,b>"b",int(c)
def post(p,b):return json.load(U.urlopen(EU+p,data=json.dumps(b).encode()))
def pick(g,pl):
 global MV;MV+=1;B,W,K,y,q=parse(g["position"]);mv=CH(B,W,K,y,q,pl)
 return mv if mv in(L:=g["legal_moves"])else max(L,key=len)
while 1:
 g=post("/game",{})
 if g["status"]<"e":break
 pl=4-(g["position"][33]=="w")
 while g["status"]>"x":g=post("/move",{"game":g["game"],"move":pick(g,pl)});pl+=2
