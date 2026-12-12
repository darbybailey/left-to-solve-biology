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
T path[10];int calls,limit;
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
 for(int gain:{3,2})for(int i=0;i<n;i++){
  int j=g[i],k=g[j];if(i==j||k==i||2+(g[k]==i)!=gain)continue;
  if(i<j&&j<k){if(step(i,j,k))return true;}
  else if(j<k&&k<i){if(step(j,k,i))return true;}
  else if(k<i&&i<j){if(step(k,i,j))return true;}
  if(calls>limit)return false;
 }
 if(bonds+1+3*(9-d)<n)return false;
 for(int gain:{1,0})for(int i=0;i<n;i++)if(g[i]!=i)
 for(int j=i+1;j<n;j++)if(g[j]!=j)
 for(int k=j+1;k<n;k++)if(g[k]!=k&&((g[i]==j)+(g[j]==k)+(g[k]==i))==gain){
  if(step(i,j,k))return true;
  if(calls>limit)return false;
 }
 return false;
}

#include <sstream>
int main(int argc,char**argv){
 string line;limit=atoi(argv[1]);int miss=0;long long total=0;
 while(getline(cin,line)){
   istringstream f(line);W p,a;int iv;f>>p>>iv;cout<<p;
   for(auto &x:p)x-='A';
   if(iv){a=p;for(int i=0;i<n;i++)p[(int)a[i]]=i;}
   int d=0;
   while(f>>a){int i=a[0]-65,j=a[1]-65,k=a[2]-65;path[d++]={i,j,k};rotate(p.begin()+i,p.begin()+j,p.begin()+k);}
   calls=0;
   if(dfs(p,d)){
    cout<<" "<<iv;
    for(int i=0;i<d||!is_sorted(p.begin(),p.end());i++){
     assert(i<10);
     auto [x,y,z]=path[i];cout<<" "<<char(x+65)<<char(y+65)<<char(z+65);
     if(i>=d)rotate(p.begin()+x,p.begin()+y,p.begin()+z);
    }
   }else miss++;
   total+=calls;cout<<"\n";
 }
 cerr<<"miss "<<miss<<", calls "<<total<<endl;
}
