#include <algorithm>
#include <array>
#include <set>
#include <string>
#include <iostream>
#include <cassert>
using namespace std;
using W=string;
constexpr int n=19;
using T=array<int,3>;
W canonical(const W&p){
 W best=p,q(n,0),inv(n,0);
 for(int j=0;j<n;j++)inv[(int)p[j]]=j;
 for(const W* a:{&p,(const W*)&inv})for(int s:{1,-1})for(int i=0;i<n;i++){
   for(int j=0;j<n;++j){q[j]=(n+s*((*a)[(i+n+s*j)%n]-(*a)[i]))%n;
     if(q[j]>best[j])break;
     if(q[j]<best[j]){for(int k=j+1;k<n;++k)q[k]=(n+s*((*a)[(i+n+s*k)%n]-(*a)[i]))%n;best=q;break;}
   }
 }
 return best;
}
T path[10];int seed;int calls,limit;
bool dfs(const W& p,int d){
 if(++calls>limit)return false;
 unsigned seen=0;int idx[n],g[n],odds=0,bonds=0;
 for(int i=0;i<n;i++)idx[(int)p[(i+1)%n]]=i;
 for(int i=0;i<n;i++) {g[i]=idx[(p[i]+1)%n];bonds+=g[i]==i;}
 if(bonds==n)return true;
 if(d==10||bonds+3*(10-d)<n)return false;
 for(int i=0;i<n;i++)if(!(seen>>i&1)){
  int j=i,r=0;do{seen|=1u<<j;j=g[j];r^=1;}while(j!=i);odds+=r;
 }
 if(n-odds>2*(10-d))return false;
 auto step=[&](int x,int y,int z){
  W w=p;rotate(w.begin()+x+1,w.begin()+y+1,w.begin()+z+1);path[d]={x+1,y+1,z+1};
  return dfs(w,d+1);
 };
 for(int gain:{3,2})for(int u=0;u<n;u++){ int i=(seed+u)%n;
  int j=g[i],k=g[j];if(i==j||k==i||2+(g[k]==i)!=gain)continue;
  if(i<j&&j<k){if(step(i,j,k))return true;}
  else if(j<k&&k<i){if(step(j,k,i))return true;}
  else if(k<i&&i<j){if(step(k,i,j))return true;}
  if(calls>limit)return false;
 }
 if(bonds+1+3*(9-d)<n)return false;
 for(int u=0;u<n;u++){
  int i=(u+seed)%n,j=g[i];if(j==i)continue;
  for(int v=1;v<n;v++){
   int k=(j+v)%n;if(k==i)break;
   if(g[k]==k||g[k]==i||g[j]==k)continue;
   if(i<j){if(k>j?step(i,j,k):step(k,i,j))return true;}
   else if(step(j,k,i))return true;
   if(calls>limit)return false;
  }
 }
 for(int i=0;i<n;i++)if(g[i]!=i)
 for(int j=i+1;j<n;j++)if(g[j]!=j)
 for(int k=j+1;k<n;k++)if(g[k]!=k&&((g[i]==j)+(g[j]==k)+(g[k]==i))==0){
  if(step(i,j,k))return true;
  if(calls>limit)return false;
 }
 return false;
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);limit=atoi(argv[1]);int miss=0;long long total=0;W w;
 while(cin>>w){
   cout<<w;
   for(auto &x:w)x-='A';
   W b=w;for(int i=0;i<n;i++)b[(int)w[i]]=i;
   bool ok=false;
   for(int r=0;r<n&&!ok;r++)for(int iv=0;iv<=1;iv++){
    seed=(7*r+5)%n;
    W p=iv?b:w;calls=0;
    ok=dfs(p,0);total+=calls;
    if(!ok)continue;
    cout<<" "<<iv;
    for(int i=0;!is_sorted(p.begin(),p.end());i++){
     assert(i<10);auto [x,y,z]=path[i];cout<<" "<<char(x+65)<<char(y+65)<<char(z+65);
     rotate(p.begin()+x,p.begin()+y,p.begin()+z);
    }
    break;
   }
   miss+=!ok;cout<<"\n";
 }
 cerr<<"miss "<<miss<<", calls "<<total<<endl;
}
