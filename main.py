import json,os
from urllib.request import Request,urlopen
U=os.getenv('MAKEFUN_ENV_URL');F='abcdefgh';bc=int.bit_count
def post(p,b):return json.load(urlopen(Request(U+p,json.dumps(b).encode(),{'content-type':'application/json'}),timeout=9))
M=(1<<64)-1;A=0x0101010101010101;H=0x8080808080808080;G=H>>1;B=A<<1
SM={9:~H&M,7:~A&M,-7:~H&M,-9:~A&M}
JM={18:~(G|H)&M,14:~(A|B)&M,-14:~(G|H)&M,-18:~(A|B)&M}
MD=(7,9);WD=(-7,-9);KD=MD+WD;WR=0xff;BR=WR<<56
CT=0x1818180000
def gen(b,z):
 bm,bk,wm,wk=b
 mn,kg,em,ek,dr,cr=(bm,bk,wm,wk,MD,BR) if z>0 else (wm,wk,bm,bk,WD,WR)
 en=em|ek;ow=mn|kg;ep=~(ow|en)&M;cp=[]
 def rec(q,pa,tk,e,ep,ik):
  an=0
  for d in (KD if ik else dr):
   if not 1<<q&SM[d]:continue
   m=q+d;t=q+2*d
   if m<0 or t<0 or not 1<<q&JM[2*d]:continue
   if e>>m&1 and ep>>t&1:
    an=1
    if not ik and 1<<t&cr:cp.append((pa+[t],tk+[m]))
    else:rec(t,pa+[t],tk+[m],e^1<<m,(ep|1<<q)&~(1<<t),ik)
  if not an and tk:cp.append((pa,tk))
 while ow:
  l=ow&-ow;q=l.bit_length()-1;ow-=l
  rec(q,[q],[],en,ep,l&kg>0)
 if cp:return [(p,t,0)for p,t in cp]
 o=[]
 for pc,ds,cf in ((mn,dr,1),(kg,KD,0)):
  for d in ds:
   x=pc&SM[d];t=((x<<d) if d>0 else (x>>-d))&ep
   while t:
    l=t&-t;to=l.bit_length()-1;t-=l
    o.append(([to-d,to],[],cf*(l&cr>0)))
 return o
def play(b,m,z):
 pa,tk,c=m;f=pa[0];t=pa[-1];bm,bk,wm,wk=b
 om,ok,em,ek=(bm,bk,wm,wk) if z>0 else (wm,wk,bm,bk)
 l=1<<f;ik=ok&l>0;om&=~l;ok&=~l
 for q in tk:l=~(1<<q);em&=l;ek&=l
 l=1<<t
 if ik or c or l&(BR if z>0 else WR):ok|=l
 else:om|=l
 return (om,ok,em,ek) if z>0 else (em,ek,om,ok)
def ev(b,z):
 bm,bk,wm,wk=b;k=bc(bk);j=bc(wk);n=bc(bm)+k;w=bc(wm)+j
 v=100*(n-w)+65*(k-j)
 for r in range(8):v+=(bc(bm>>8*r&255)*r-bc(wm>>8*r&255)*(7-r))*4
 v+=(bc(bk&CT)-bc(wk&CT))*5
 v+=(bc(bm&WR)-bc(wm&BR))*4
 ow=(bm|bk) if z>0 else (wm|wk);t4=bm|bk|wm|wk;op=t4^ow;ep=~t4&M;mb=0
 for d in KD:x=ow&SM[d];mb+=bc(((x<<d) if d>0 else (x>>-d))&ep)
 if v*z>0:
  v+=(120-5*(n+w)+3*bc(op&~(CT|CT>>8|CT<<8)))*z
  if n+w<=8:
   e=wk if z>0 else bk;o=bk if z>0 else wk
   if e:q=(e&-e).bit_length()-1;v+=(7-min(max(q//8-a,q%8-b)for a in(0,7)for b in(0,7))+4*(o!=0))*5*z
 return (v+mb*3)*z
N=0;TT={};K=[{},{}];H={};L=0;X=False;S=1
def key(b):return b[0]|b[1]<<64|b[2]<<128|b[3]<<192
def ok(o,t,p):k=(o[0][0],o[0][-1]);return (bool(t and o==t[3]),len(o[1])*100+o[2]*60,K[p].get(k,-1),H.get(k,0))
def srch(b,z,d,a,u,q,pl):
 global N,X
 N+=1
 if N>L:X=True;return 0
 m=gen(b,z)
 if q>=40:e=ev(b,S);return (-55 if e>60 else -20 if e>15 else 12 if e<-60 else 0)*z*S
 if not m:return -30000+pl
 c=m[0][1];st=ev(b,z)
 if q>24:st-=(q-24)*3 if st>20 else (q-24) if st<-20 else 0
 if d<=0 and not c:return st
 k=(key(b),z,q);t=TT.get(k);al=a
 if t and t[0]>=d and (t[1]==0 or t[1]==1 and t[2]>=u or t[1]<0 and t[2]<=a):return t[2]
 be=-32000;bm=0
 m.sort(key=lambda o:ok(o,t,pl%2),reverse=1)
 for i,o in enumerate(m):
  nb=play(b,o,z);dd=d-1;q2=0 if o[1] else q+1
  rd=d>=3 and i>=3 and not o[1] and not o[2]
  if i and not o[1]:
   v=-srch(nb,-z,dd-rd,-a-1,-a,q2,pl+1)
   if not X and v>a:v=-srch(nb,-z,dd,-u,-a,q2,pl+1)
  else:v=-srch(nb,-z,dd,-u,-a,q2,pl+1)
  if X:return 0
  if v>be:be=v;bm=o
  if v>a:a=v
  if a>=u:
   if not o[1]:
    kk=(o[0][0],o[0][-1]);K[pl%2][kk]=d*d;H[kk]=H.get(kk,0)+d*d
   break
 fl=(be>=u)-(be<=al)
 if len(TT)>15e4:TT.clear()
 TT[k]=(d,fl,be,bm);return be
def choose(p,lg):
 global N,TT,K,H,L,X,S
 a=p.split();bb=[0,0,0,0]
 for q,ch in enumerate(a[0]):
  if ch!='.':bb['bBwW'.index(ch)]|=1<<(q//4*8+(q%4)*2+q//4%2)
 b=tuple(bb);z=(a[1]=='b')*2-1;q=int(a[2]);m=gen(b,z)
 if len(m)==1:return lg[0]
 TT={};K=[{},{}];H={};L=10000;S=z;be=m[0];N=0
 for d in range(1,30):
  X=False;cu=-32000;pi=be
  t=TT.get((key(b),z,q));od=sorted(m,key=lambda o:ok(o,t,0),reverse=1)
  for o in od:
   v=-srch(play(b,o,z),-z,d-1,-32000,-cu,0 if o[1] else q+1,1)
   if X:break
   if v>cu:cu=v;pi=o
  if X:break
  be=pi
 return ''.join(F[i%8]+str(i//8+1) for i in be[0])
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':g=post('/move',{'game':g['game'],'move':choose(g['position'],g['legal_moves'])})
