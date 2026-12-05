import os,json,http.client as H,urllib.parse as P
BC=int.bit_count
STP=[[] for _ in range(32)]
JMP=[[] for _ in range(32)]
for i in range(32):
 k,r=i&3,i>>2
 for dr in(1,-1):
  for dk in((r&1),(r&1)-1):
   a,b=k+dk,r+dr
   if 0<=a<4 and 0<=b<8:STP[i].append(4*b+a)
 for dr in(2,-2):
  for dk in(1,-1):
   a,b=k+dk,r+dr
   if 0<=a<4 and 0<=b<8:JMP[i].append((4*(r+dr//2)+k+(r&1)-(dk<0),4*b+a))
AD=[0,3,8,15,24,36,55,0]
ADV=[AD[i>>2]for i in range(32)]
ADW=ADV[::-1]
NM=[chr(97+2*(i&3)+((i>>2)&1))+str((i>>2)+1)for i in range(32)]
TT={}
N=0
BUD=24000
SO=lambda m:(-BC(m[1]),1-m[2])
class T(Exception):pass
def ap(bm,bk,wm,wk,mv,sd):
 a,b,c=mv[0][0],mv[0][-1],mv[1]
 if sd==0:
  kg=(bk>>a)&1;bm&=~(1<<a);bk&=~(1<<a);wm&=~c;wk&=~c
  if mv[2]|kg:bk|=1<<b
  else:bm|=1<<b
 else:
  kg=(wk>>a)&1;wm&=~(1<<a);wk&=~(1<<a);bm&=~c;bk&=~c
  if mv[2]|kg:wk|=1<<b
  else:wm|=1<<b
 return bm,bk,wm,wk
def df(sq,kg,bm,bk,wm,wk,sd,pa,cp,out):
 mv=False
 for ov,ld in JMP[sq]:
  if not kg and(sd==0)==((ld>>2)<(sq>>2)):continue
  foe=(wm|wk)if sd==0 else(bm|bk)
  if(foe>>ov)&1 and not((bm|bk|wm|wk)>>ld)&1:
   mv=True
   if sd==0:
    if kg:bk^=(1<<sq)|(1<<ld)
    else:bm^=(1<<sq)|(1<<ld)
    wm&=~(1<<ov);wk&=~(1<<ov)
   else:
    if kg:wk^=(1<<sq)|(1<<ld)
    else:wm^=(1<<sq)|(1<<ld)
    bm&=~(1<<ov);bk&=~(1<<ov)
   if not kg and((sd==0 and(ld>>2)==7)or(sd==1 and(ld>>2)==0)):out.append((pa+(ld,),cp|(1<<ov),True))
   else:df(ld,kg,bm,bk,wm,wk,sd,pa+(ld,),cp|(1<<ov),out)
 if not mv and len(pa)>1:out.append((pa,cp,False))
def gen(bm,bk,wm,wk,sd):
 mm,mk=(bm,bk)if sd==0 else(wm,wk)
 oc=bm|bk|wm|wk
 cp=[]
 pc=mm|mk
 while pc:
  b=pc&-pc;s=b.bit_length()-1;pc^=b
  df(s,(mk>>s)&1,bm,bk,wm,wk,sd,(s,),0,cp)
 if cp:return cp
 out=[]
 pc=mm|mk
 while pc:
  b=pc&-pc;s=b.bit_length()-1;pc^=b
  kg=(mk>>s)&1
  for t in STP[s]:
   if(oc>>t)&1:continue
   if not kg and(sd==0)==((t>>2)<(s>>2)):continue
   pr=(not kg)and((sd==0 and(t>>2)==7)or(sd==1 and(t>>2)==0))
   out.append(((s,t),0,pr))
 return out
def ev(bm,bk,wm,wk):
 s=100*(BC(bm)-BC(wm))+300*(BC(bk)-BC(wk))
 for m,sn,t in((bm,1,ADV),(wm,-1,ADW)):
  while m:
   b=m&-m;i=b.bit_length()-1;s+=sn*t[i];m^=b
 return s
def sr(bm,bk,wm,wk,sd,d,a,b,q,pl):
 global N
 N+=1
 if N>BUD:raise T
 if q>=40:return 0
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return -9999+pl
 key=(bm,bk,wm,wk,sd)
 e=TT.get(key)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 if d<=0:
  v=ev(bm,bk,wm,wk)
  if sd:v=-v
  if d<=-8:return v
  ms=[m for m in ms if m[1]or m[2]]
  if not ms:return v
  a=max(a,v)
 ms.sort(key=SO)
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 bv=-10**9;bmv=None;fl=2
 for m in ms:
  nb=ap(bm,bk,wm,wk,m,sd)
  v=-sr(*nb,1-sd,d-1,-b,-a,0 if m[1] else q+1,pl+1)
  if v>bv:bv=v;bmv=m
  if bv>=b:fl=1;break
  if bv>a:a=bv;fl=0
 if len(TT)>200000:TT.clear()
 TT[key]=(d,bv,fl,bmv)
 return bv
def best(bm,bk,wm,wk,sd,q):
 global N
 ms=gen(bm,bk,wm,wk,sd)
 if len(ms)==1:return ms[0]
 ms.sort(key=SO)
 bv=ms[0];N=0
 for d in range(1,13):
  try:
   cur=0;cv=-10**9;a=-10**9
   for m in ms:
    nb=ap(bm,bk,wm,wk,m,sd)
    v=-sr(*nb,1-sd,d-1,-10**9,-a,0 if m[1] else q+1,1)
    if v>cv:cv=v;cur=m
    if v>a:a=v
   bv=cur
   ms.remove(cur);ms.insert(0,cur)
  except T:break
 return bv
def parse(pos):
 p=pos.split(' ');a=[0,0,0,0]
 for i,c in enumerate(p[0]):
  if c!='.':a['bBwW'.index(c)]|=1<<i
 return *a,0 if p[1]=='b' else 1,int(p[2])
def choose(g):
 bm,bk,wm,wk,sd,q=parse(g['position'])
 return ''.join(NM[s]for s in best(bm,bk,wm,wk,sd,q)[0])
def post(u,p,o):
 h=H.HTTPConnection(u.hostname,u.port or 80)
 h.request('POST',p,json.dumps(o),{'Content-Type':'application/json'})
 r=h.getresponse();d=r.read();h.close()
 return r.status,json.loads(d)
def main():
 u=P.urlparse(os.environ['MAKEFUN_ENV_URL'])
 while True:
  s,g=post(u,'/game',{})
  if g.get('status')=='done':break
  if g.get('status')!='your_move':continue
  mv=choose(g)
  s,r=post(u,'/move',{'game':g['game'],'move':mv})
  if s>=400:
   mv=g['legal_moves'][0]
   post(u,'/move',{'game':g['game'],'move':mv})
main()
