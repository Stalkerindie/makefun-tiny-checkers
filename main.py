import os,json,urllib.request as u,random
R=random.Random(7);Z=[[R.getrandbits(64)for _ in[0]*5]for _ in[0]*32]
def sq(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
N=[];J=[];PM=[];PK=[]
for s in range(32):
 r,f=s//4,2*(s%4)+s//4%2
 N.append([sq(r+dr,f+df)for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))]);J.append([sq(r+2*dr,f+2*df)for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))])
 PM.append(r*5+(2<=f<=5)*4+(r==0)*6+(r==6)*8);PK.append(10-abs(2*f-7)-abs(2*r-7)//2)
def nm(s):return chr(97+2*(s%4)+s//4%2)+str(s//4+1)
def ds(p):return(0,1)if p==1 else(2,3)if p==-1 else(0,1,2,3)
def gen(b,sd):
 caps=[]
 for s,p in enumerate(b):
  if p*sd>0:
   st=[(b,s,[s],[])]
   while st:
    bd,pos,path,taken=st.pop();found=False
    for d in ds(p):
     m,l=N[pos][d],J[pos][d]
     if m>=0 and l>=0 and bd[m]*sd<0 and bd[l]==0:
      found=True;b2=bd[:];b2[pos]=0;b2[m]=0;cr=abs(p)==1 and l//4==(7 if p>0 else 0);b2[l]=2*sd if cr else p
      if cr:caps.append((path+[l],taken+[m]))
      else:st.append((b2,l,path+[l],taken+[m]))
    if not found and taken:caps.append((path,taken))
 if caps:return caps,True
 return[([s,N[s][d]],[])for s,p in enumerate(b)if p*sd>0 for d in ds(p)if N[s][d]>=0 and b[N[s][d]]==0],False
def ap(b,h,mv,sd):
 path,taken=mv;b2=b[:];p=b2[path[0]];b2[path[0]]=0;h^=Z[path[0]][p+2]
 for t in taken:h^=Z[t][b2[t]+2];b2[t]=0
 e=path[-1];q=2*sd if abs(p)==1 and e//4==(7 if p>0 else 0)else p;b2[e]=q;h^=Z[e][q+2]
 return b2,h
def mob(b,i,p):
 m=0
 for d in ds(p):
  n=N[i][d]
  if n>=0:m+=b[n]==0;j=J[i][d];m+=3*(j>=0 and b[n]*p<0 and b[j]==0)
 return m
def ev(b,sd):
 s=nb=nw=mb=mw=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i];nb+=1;mb+=mob(b,i,p)
  if p==2:s+=300+PK[i];nb+=1;mb+=mob(b,i,p)
  if p==-1:s-=100+PM[28-i+2*(i%4)];nw+=1;mw+=mob(b,i,p)
  if p==-2:s-=300+PK[i];nw+=1;mw+=mob(b,i,p)
 s+=(mb-mw)*2+((nb>nw)-(nw>nb))*(24-nb-nw)*2
 return s*sd
TT={};nodes=LIM=0;INF=10**9
AB=Exception
def order(ms,b,tm,cap):
 if cap:ms.sort(key=lambda m:-len(m[1]))
 if tm in ms:ms.remove(tm);ms.insert(0,tm)
 return ms
def qs(b,h,sd,a,bt,ply,nc):
 global nodes;nodes+=1
 if nodes>LIM:raise AB
 if nc>=40:return 0
 ms,cap=gen(b,sd)
 if not ms:return-10**5+ply
 if not cap:return ev(b,sd)
 best=-INF
 for mv in ms:
  b2,h2=ap(b,h,mv,sd);sc=-qs(b2,h2,-sd,-bt,-a,ply+1,0)
  if sc>best:best=sc
  if sc>a:a=sc
  if a>=bt:break
 return best

def sr(b,h,sd,dep,a,bt,ply,nc):
 global nodes;nodes+=1
 if nodes>LIM:raise AB
 if nc>=40:return 0
 if dep==0:return qs(b,h,sd,a,bt,ply,nc)
 key=(h,sd,nc);e=TT.get(key);tm=e[2]if e else None
 if e and e[0]>=dep:return e[1]
 ms,cap=gen(b,sd)
 if not ms:return-10**5+ply
 best=-INF;bm=None;a0=a
 for mv in order(ms,b,tm,cap):
  b2,h2=ap(b,h,mv,sd);sc=-sr(b2,h2,-sd,dep-1,-bt,-a,ply+1,0 if cap else nc+1)
  if sc>best:best=sc;bm=mv
  if sc>a:a=sc
  if a>=bt:break
 TT[key]=(dep,best,bm)if a0<best<bt else(0,0,bm)
 return best
def best(b,sd,nc,lim):
 global nodes,LIM;LIM=lim;nodes=0;TT.clear()
 ms,cap=gen(b,sd)
 if len(ms)==1:return ms[0]
 h=0
 for i,p in enumerate(b):h^=Z[i][p+2]*(p!=0)
 bm=ms[0]
 try:
  for dep in range(1,40):
   a=-INF;cur=None;cs=-INF
   for mv in order(ms,b,bm,cap):
    b2,h2=ap(b,h,mv,sd);sc=-sr(b2,h2,-sd,dep-1,-INF,-a,1,0 if cap else nc+1)
    if sc>cs:cs=sc;cur=mv
    if sc>a:a=sc
   bm=cur
   if cs>90000:break
 except AB:pass
 return bm
URL=os.getenv('MAKEFUN_ENV_URL','')
def post(p,b):
 r=u.Request(URL+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with u.urlopen(r)as x:return json.load(x)
def play():
 spent=0
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   pos=g['position'].split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c]for c in pos[0]];sd=1 if pos[1]=='b' else-1;nc=int(pos[2]);legal=g['legal_moves']
   if len(legal)==1:mv=legal[0]
   else:
    lim=4e4+2e4*(sum(map(bool,b))<=10)
    lim=7e3 if spent>8e6 else 15e3 if spent>5e6 else lim
    m=best(b,sd,nc,lim);spent+=nodes;mv=''.join(nm(s)for s in m[0])
    if mv not in legal:mv=legal[0]
   g=post('/move',{'game':g['game'],'move':mv})
if __name__=='__main__':play()