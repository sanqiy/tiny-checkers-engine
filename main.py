import json as j,os,sys,urllib.request as r
U=os.environ.get("MAKEFUN_ENV_URL")
M=(1<<64)-1
MA=0xFEFEFEFEFEFEFEFE
MH=0x7F7F7F7F7F7F7F7F
DK=0xAA55AA55AA55AA55
DS=((9,MH),(7,MA),(-7,MH),(-9,MA))
AD=(10,1,3,5,7,10,14,20)
W=10**9
AB=Exception
N=[0]
TT={}
KI=[[] for _ in range(64)]
def sh(x,d,m):return((x&m)<<d&M)if d>0 else(x&m)>>-d
def pa(B,q):return next((t+1 for t in range(4) if (B[t]>>q)&1),0)
def jp(B,q,k,p,o):
 bm,bk,wm,wk,s=B
 en=(wm|wk,bm|bk)[s<0]
 em=~(bm|bk|wm|wk)&DK
 P=1<<q
 ds=DS if k else (DS[:2],DS[2:])[s<0]
 ix=(s<0)*2+k
 f=0
 for d,m in ds:
  md=sh(P,d,m)
  if md and md&en and (ld:=sh(md,d,m)) and ld&em:
   f=1
   lq=ld.bit_length()-1
   mq=md.bit_length()-1
   nb=list(B)
   nb[pa(B,mq)-1]^=md
   nb[ix]^=P
   jx=1+(s<0)*2 if not k and (lq//8==(7 if s==1 else 0)) else ix
   nb[jx]^=ld
   if jx==ix:jp(tuple(nb),lq,k,p+(lq,),o)
   else:o.append(p+(lq,))
 if not f and len(p)>1:o.append(p)
def cp(B):
 bm,bk,wm,wk,s=B
 en=(wm|wk,bm|bk)[s<0]
 em=~(bm|bk|wm|wk)&DK
 o=[]
 sn=0
 for g in (0,1):
  pc=(bm,bk,wm,wk)[g+(s<0)*2]
  dd=DS if g else (DS[:2],DS[2:])[s<0]
  for d,m in dd:
   if not (aj:=sh(pc,d,m)&en):continue
   if not (ld:=sh(aj,d,m)&em):continue
   rm=(MA,MH)[d in (7,-9)]
   c=sh(sh(ld,-d,rm),-d,rm)&pc
   x=c&~sn
   while x:
    l=x&-x
    q=l.bit_length()-1
    jp(B,q,g,(q,),o)
    sn|=l
    x^=l
 return o
def mv(B):
 bm,bk,wm,wk,s=B
 em=~(bm|bk|wm|wk)&DK
 o=[]
 ds=(DS[:2],DS[2:])[s<0]
 for pc,dd in (((bm if s==1 else wm),ds),((bk if s==1 else wk),DS)):
  for d,m in dd:
   tg=sh(pc,d,m)&em
   rm=(MA,MH)[d in (7,-9)]
   sc=sh(tg,-d,rm)&pc
   while sc:
    sl=sc&-sc
    a=sl.bit_length()-1
    o.append((a,a+d))
    sc^=sl
 return o
def ap(B,p):
 nb=list(B[:4])
 s=B[4]
 a=p[0]
 ix=pa(B,a)-1
 nb[ix]^=1<<a
 for x,y in zip(p,p[1:]):
  if abs(x-y)in(14,18):
   mq=(x+y)//2
   nb[pa(nb,mq)-1]^=1<<mq
 e=p[-1]
 if ix%2==0 and (e//8==(7 if s==1 else 0)):ix=1+(s<0)*2
 nb[ix]^=1<<e
 return (*nb,-s)
def ev(B):
 bm,bk,wm,wk=B[:4]
 t=0
 for o in range(0,64,8):
  cb=((bm>>o)&255).bit_count()
  cw=((wm>>o)&255).bit_count()
  t+=(100+AD[o//8])*cb-(100+AD[7-o//8])*cw
 return t+280*(bk.bit_count()-wk.bit_count())
def sr(B,d,al,be,pl):
 N[0]+=1
 if N[0]>18000:raise AB
 s=B[4]
 e=TT.get(B)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
 cs=cp(B)
 if cs:
  ms=cs;nd=max(d-1,0);cap=1
 elif d<=0:return ev(B)*s
 elif not (ms:=mv(B)):return -99990+pl
 else:nd=d-1;cap=0
 a0,b0=al,be
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 if cap:ms.sort(key=lambda m:-(10*len(m)+100+180*(pa(B,(m[0]+m[1])//2)%2==0)))
 else:
  kl=KI[pl] if pl<64 else []
  ms.sort(key=lambda m:(-50*(m[1]//8==7 if s==1 else m[1]//8==0)-30*(m in kl)-AD[m[1]//8 if s==1 else 7-m[1]//8]))
 bt,bm=-W,ms[0]
 for m in ms:
  v=-sr(ap(B,m),nd,-be,-al,pl+1)
  if v>bt:bt,bm=v,m
  al=max(al,bt)
  if al>=be:
   if not cap and pl<64 and m not in KI[pl]:KI[pl]=[m]+KI[pl][:1]
   break
 if len(TT)>4e5:TT.clear()
 TT[B]=(d,bt,0 if a0<bt<b0 else 1 if bt>=b0 else 2,bm)
 return bt
def pp(p):
 B=[0,0,0,0]
 for i,c in enumerate(p[:32]):
  v=".bBwW".find(c)
  if v:B[v-1]|=1<<(2*i+(i//4)%2)
 return (*B,1 if p[33]=="b" else -1)
def ch(B,legal):
 ms=[(tuple((int(m[i+1])*8+ord(m[i])-105 for i in range(0,len(m),2))),m) for m in legal]
 if len(ms)==1:return legal[0]
 N[0]=0
 bt=ms[0]
 for d in range(1,17):
  try:
   cu,cv=None,-W
   for pr in ms:
    v=-sr(ap(B,pr[0]),d-1,-W,W,1)
    if v>cv:cv,cu=v,pr
   bt=cu
   ms.remove(cu)
   ms.insert(0,cu)
  except AB:
   break
 return bt[1]
def po(p,b):
 try:
  with r.urlopen(r.Request(U+p,data=j.dumps(b).encode()),timeout=9) as z:return z.status,j.load(z)
 except Exception:
  return 0,{}
def mn():
 if not U:sys.exit(1)
 while True:
  st,g=po("/game",{})
  if st!=200:sys.exit(1)
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   st,g=po("/move",{"game":g["game"],"move":ch(pp(g["position"]),g["legal_moves"])})
   if st!=200:sys.exit(1)
if __name__=="__main__":
 mn()
