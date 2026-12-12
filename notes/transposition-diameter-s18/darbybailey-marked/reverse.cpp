// Independent reverse-cover enumeration. Reads no counts or filters from the forward scan.
#include <iostream>
#include <string>
#include <cstdlib>
#include <algorithm>
#include <cassert>
using namespace std;
constexpr int N=19;
using M=unsigned;
int h[N],group[N],pos[N],ind[N];
M candidates[N],allowed[N][N];
long long even_total,connected,oriented,leftover;
int spin(int x,int y,int z){return 1-2*((x>y)^(x>z)^(y>z));}
bool between(int p,int r,int x){return (x-p+N)%N < (r-p+N)%N && x!=p;}
// On vertex coordinates, use ranks o for the circular order.
bool check(int *f,int *o){
 int v[N],m=0;
 for(int x=0;x<N;x++){
  int y=f[x],z=f[y];
  if(x==z) {
   if(x<y)v[m++]=x;
  }else if(f[z]==x&&x<min(y,z)){
   int region[N]; // region 0 is x..z, then z..y, then y..x
   for(int t=0;t<N;t++)
    region[t]=between(o[x],o[z],o[t])?0:between(o[z],o[y],o[t])?1:2;
   for(int t=0;t<N;t++)if(t!=x&&t!=z&&t!=y&&
       (region[f[t]]+3-region[t])%3==1)return false;
  }
 }
 for(int i=0;i<m;i++)for(int j=0;j<i;j++){
  int a=o[v[i]],b=o[f[v[i]]];
  if(between(a,b,o[v[j]])!=between(a,b,o[f[v[j]]]))return false;
 }
 return true;
}
void evaluate(){
 ++even_total;
 int t=0;
 for(int j=N-1;j>=1;j--){
  t=h[(t+N-1)%N];
  if(!t)return;
  pos[t]=j;
 }
 assert(h[(t+N-1)%N]==0);
 ++connected;
 for(int a=0;a<N;a++){
  int b=h[a],c=h[b];
  if(c!=a&&spin(pos[a],pos[b],pos[c])>0)return;
 }
 ++oriented;
 int g[N];for(int i=0;i<N;i++)g[h[i]]=i;
 if(!check(h,pos)||!check(g,ind))return;
 ++leftover;
 for(int i:pos)cout<<char(i+'A');
 cout<<'\n';
}
// Extend a cycle of H=G^-1 from its largest vertex. Track the number of cycles left modulo two.
void build(M rem,int odd,int a,int b,int prev,int last){
 M next=prev<0?candidates[last]:allowed[prev][last];
 if(prev>=0 && ((next>>a)&1) && ((allowed[last][a]>>b)&1)){
  h[last]=a;
  if(!rem){if(odd)evaluate();}
  else if(rem&(rem-1)){
   int hi=31-__builtin_clz(rem);
   build(rem^(1u<<hi),!odd,hi,0,-1,hi);
  }
 }
 for(M r=rem&next;r;){
  int w=31-__builtin_clz(r);r^=1u<<w;
  h[last]=w;
  build(rem^(1u<<w),odd,a,prev<0?w:b,last,w);
 }
}
int main(){
 int count=0;
 for(int a=1;a<=16;a++)for(int b=a;b<=16-a;b++){
  int c=16-a-b;if(c<b)continue;
  int r=a+1,s=r+1+b;h[0]=r;h[r]=s;h[s]=0;
  M rest=(1u<<N)-2-(1u<<r)-(1u<<s);
  for(int i=0;i<N;i++){ind[i]=i;group[i]=i<r?0:i<s?1:2;}
  for(int i=0;i<N;i++){
   candidates[i]=0;
   for(int j=0;j<N;j++)if(i!=j&&j!=(i+1)%N&&(group[i]+3-group[j])%3!=1)
    candidates[i]|=1u<<j;
   for(int k=0;k<N;k++){
    M val=0;
    for(int j=0;j<N;j++)if(k==j||spin(k,i,j)>0)val|=1u<<j;
    allowed[k][i]=val&candidates[i];
   }
  }
  even_total=connected=oriented=leftover=0;
  build(rest^(1u<<18),0,18,0,-1,18);
  cerr<<a<<' '<<b<<' '<<c<<' '<<even_total<<' '<<connected<<' '<<oriented<<' '<<leftover<<endl;
  ++count;
 }
 assert(count==21);
}
