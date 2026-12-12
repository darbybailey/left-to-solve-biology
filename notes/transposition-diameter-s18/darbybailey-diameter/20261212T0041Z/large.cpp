// Grow F from position zero. d is the minimum backward G step over both word directions.
#include <algorithm>
#include <iostream>
#include <fstream>
#include <cassert>
#include <string>
#include <cstdint>
#include <chrono>
using namespace std;
using M=unsigned;using C=uint64_t;
int n,d,g[24],h[24],p[24],last[24],jump[24][24],extra[24],X;
M go[24][24],bit[24],full,allow[24],gaps[24][24];
C calls[24],leaves,hit,chordhits;
ofstream out;
C reps;
bool canonical(){
 int inv[24];for(int i=0;i<n;i++)inv[p[i]]=i;
 for(int* t:{p,inv})for(int s:{1,-1})for(int a=0;a<n;a++){
   if((n+s*(t[(a+n-s)%n]-t[a]))%n!=1)continue;
   for(int i=1;i<n;i++){
    int c=(n+s*(t[(a+n+i*s)%n]-t[a]))%n;
    if(c<p[i])return false;
    if(c>p[i])break;
   }
 }
 return true;
}
bool chord(const int *rank){
 int u[12],m=0;
 for(int i=0;i<n;i++)if(i<g[i]&&g[g[i]]==i){
  for(int j=0;j<m;j++){
   M t=gaps[rank[i]][rank[g[i]]];
   if(!!(t&bit[rank[u[j]]])!=!!(t&bit[rank[g[u[j]]]]))return true;
  }
  u[m++]=i;
 }
 return false;
}
void endpath(){
 ++leaves;
 for(int i=0;i<n;i++){
  int j=g[i],k=g[j];
  assert(j!=i&&g[k]!=i&&jump[i][j]>=d);
  assert(jump[p[j]][p[i]]>=d);
  assert(jump[i][j]+jump[j][k]<=n);
  assert(jump[p[j]][p[i]]+jump[p[k]][p[j]]<=n);
 }
 if(chord(extra)||chord(p))return;
 ++hit;if(!canonical())return;reps++;
 if(out.is_open()){
  for(int i=0;i<n;i++)out<<char('A'+p[i]);
  out<<'\n';
 }
}
void dfs(int x,int pos,M rem){
 ++calls[pos]; // p[x] = pos. rem contains available targets y=G(x); y+1 must be next F vertex.
 int a=h[x];
 M options=rem&go[x][a];
 if(pos+1<n)options&=~bit[n-1];
 if(!pos)options&=bit[n-d];
 if(pos==1&&X>=0)options&=bit[X];
 for(;options;options&=options-1){
  int y=__builtin_ctz(options);
  int z=g[y];
  if(z<n){
    if(a==n||p[y]>p[a]||p[z]>pos||p[z]<p[y]||jump[x][y]+jump[y][z]>n||z==a)continue;
    if(n+p[y]-pos<d)continue;
  }
  int u=(y+1)%n;
  if(h[u]<n && (pos+1)-p[h[u]]<d)continue;
  g[x]=y;h[y]=x;
  if(pos==n-1)endpath();
  else{
   p[u]=pos+1;dfs(u,pos+1,rem^bit[y]);p[u]=n;
  }
  h[y]=g[x]=n;
 }
}
int main(int argc,char**argv){
 assert(argc>=4);
 n=atoi(argv[1]);d=atoi(argv[2]);X=atoi(argv[3]);
 assert(n>=5&&n<=20&&d>=2&&d*2<=n);
 if(argc>4){out.open(argv[4]);assert(out);}
 full=(1u<<n)-1;
 for(int i=0;i<n;i++){bit[i]=1u<<i;extra[i]=i;g[i]=h[i]=p[i]=n;}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  jump[i][j]=(i+n-j)%n;
  for(int k=0;k<n;k++)if(0<(k-i+n)%n&&(k-i+n)%n<(j-i+n)%n)gaps[i][j]|=bit[k];
 }
 for(int x=0;x<n;x++)for(int a=0;a<=n;a++)for(int y=0;y<n;y++){
  if(jump[x][y]>=d&&jump[x][y]<=n-d&&(a==n||jump[a][x]+jump[x][y]<=n))go[x][a]|=bit[y];
 }
 p[0]=0;
 auto t=chrono::steady_clock::now();
 dfs(0,0,full);
 cout<<n<<' '<<d<<' '<<X<<' '<<leaves<<' '<<hit<<' '<<reps<<' '<<chrono::duration<double>(chrono::steady_clock::now()-t).count();
 for(int i=0;i<n;i++)cout<<' '<<calls[i];
 cout<<endl;
}
