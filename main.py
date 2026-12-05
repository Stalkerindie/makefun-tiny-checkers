import os,json,urllib.request as u,random
R=random.Random(7);Z=[[R.getrandbits(64)for _ in[0]*5]for _ in[0]*32]
def sq(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and r%2==f%2 else-1
N,J,PM,PK=[],[],[],[]
for s in range(32):
 r=s//4;f=2*(s%4)+r%2
 D=(1,-1),(1,1),(-1,-1),(-1,1);N.append([sq(r+dr,f+df)for dr,df in D]);J.append([sq(r+2*dr,f+2*df)for dr,df in D])
 PM.append(r*5+(2<=f<=5)*4+(r==0)*6+(r==6)*8);PK.append(10-abs(2*f-7)-abs(2*r-7)//2)
def nm(s):return chr(97+2*(s%4)+s//4%2)+str(s//4+1)
DS=((0,1,2,3),(2,3),(),(0,1),(0,1,2,3))
def gen(b,sd):
 caps=[]
 def ext(bd,pos,path,taken,p):
  f=0
  for d in DS[p+2]:
   m,l=N[pos][d],J[pos][d]
   if m>=0 and l>=0 and bd[m]*sd<0 and bd[l]==0:
    f=1;b2=bd[:];b2[pos]=0;b2[m]=0;cr=p*p==1 and l//4==(p>0)*7;b2[l]=2*sd if cr else p
    caps.append((path+[l],taken+[m]))if cr else ext(b2,l,path+[l],taken+[m],p)
  if not f and taken:caps.append((path,taken))
 for s,p in enumerate(b):
  if p*sd>0:ext(b,s,[s],[],p)
 if caps:return caps,True
 return[([s,N[s][d]],[])for s,p in enumerate(b)if p*sd>0 for d in DS[p+2]if N[s][d]>=0 and b[N[s][d]]==0],False
def ap(b,h,mv,sd):
 pa,ta=mv;b2=b[:];p=b2[pa[0]];b2[pa[0]]=0;h^=Z[pa[0]][p+2]
 for t in ta:h^=Z[t][b2[t]+2];b2[t]=0
 e=pa[-1];q=2*sd if p*p==1 and e//4==(p>0)*7 else p;b2[e]=q;h^=Z[e][q+2]
 return b2,h
V=[[0]*32 for _ in[0]*5]
for i in range(32):V[3][i]=100+PM[i];V[4][i]=300+PK[i];V[1][i]=-100-PM[28-i+2*(i%4)];V[0][i]=-300-PK[i]
def ev(b,sd):
 s=nb=nw=mb=mw=0
 for i,p in enumerate(b):
  if p:
   s+=V[p+2][i];m=0
   for d in DS[p+2]:
    n=N[i][d]
    if n>=0:m+=b[n]==0;j=J[i][d];m+=3*(j>=0 and b[n]*p<0 and b[j]==0)
   nb+=p>0;nw+=p<0;mb+=m*(p>0);mw+=m*(p<0)
 return(s+(mb-mw)*2+((nb>nw)-(nw>nb))*(24-nb-nw)*2)*sd
T={};nd=L=0;I=10**9
AB=Exception
H={}
def order(ms,b,tm):
 c=ms[0][1];ms.sort(key=lambda m:-sum(abs(b[t])for t in m[1])if c else-H.get((m[0][0],m[0][-1]),0))
 ms.sort(key=lambda m:m!=tm)
 return ms
def qs(b,h,sd,a,bt,ply,nc):
 global nd;nd+=1
 if nd>L:raise AB
 if nc>=40:return 0
 ms,cap=gen(b,sd)
 if not ms:return-10**5+ply
 if not cap:return ev(b,sd)
 best=-I
 for mv in ms:
  b2,h2=ap(b,h,mv,sd);sc=-qs(b2,h2,-sd,-bt,-a,ply+1,0)
  best=max(best,sc);a=max(a,sc)
  if a>=bt:break
 return best
def sr(b,h,sd,dep,a,bt,ply,nc):
 global nd;nd+=1
 if nd>L:raise AB
 if nc>=40:return 0
 if dep==0:return qs(b,h,sd,a,bt,ply,nc)
 key=(h,sd,nc);e=T.get(key);tm=e and e[2]
 if e and e[0]>=dep and(e[3]==0 or e[3]==1 and e[1]>=bt or e[3]==2 and e[1]<=a):return e[1]
 ms,cap=gen(b,sd)
 if not ms:return-10**5+ply
 best=-I;a0=a
 for i,mv in enumerate(order(ms,b,tm)):
  b2,h2=ap(b,h,mv,sd);nn=0 if cap else nc+1
  sc=-sr(b2,h2,-sd,dep-1,-bt,-a,ply+1,nn)if i==0 else-sr(b2,h2,-sd,dep-1,-a-1,-a,ply+1,nn)
  if i and a<sc<bt:sc=-sr(b2,h2,-sd,dep-1,-bt,-a,ply+1,nn)
  if sc>best:best=sc;bm=mv
  if sc>a:a=sc
  if a>=bt:
   if not cap:k=(mv[0][0],mv[0][-1]);H[k]=H.get(k,0)+dep*dep
   break
 T[key]=(dep,best,bm,(best<=a0)*2+(best>=bt))
 return best
def best(b,sd,nc,lim):
 global nd,L;L=lim;nd=0;T.clear();H.clear()
 ms,cap=gen(b,sd)
 if len(ms)==1:return ms[0]
 h=0
 for i,p in enumerate(b):h^=Z[i][p+2]*(p!=0)
 bm=ms[0]
 try:
  for dep in range(1,40):
   a=-I;cs=-I
   for mv in order(ms,b,bm):
    b2,h2=ap(b,h,mv,sd);sc=-sr(b2,h2,-sd,dep-1,-I,-a,1,0 if cap else nc+1)
    if sc>cs:cs=sc;cur=mv
    if sc>a:a=sc
   bm=cur
   if cs>90000:break
 except AB:pass
 return bm
URL=os.getenv('MAKEFUN_ENV_URL','')
def post(p,b):return json.load(u.urlopen(u.Request(URL+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})))
def play():
 sp=0
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   pos=g['position'].split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c]for c in pos[0]];sd=(pos[1]=='b')*2-1;nc=int(pos[2]);lg=g['legal_moves']
   if len(lg)==1:mv=lg[0]
   else:
    lim=1e4 if sp>11e6 else 21e3 if sp>7e6 else 56e3+28e3*(sum(map(bool,b))<=10)
    m=best(b,sd,nc,lim);sp+=nd;mv=''.join(nm(s)for s in m[0])
    if mv not in lg:mv=lg[0]
   g=post('/move',{'game':g['game'],'move':mv})
if __name__=='__main__':play()