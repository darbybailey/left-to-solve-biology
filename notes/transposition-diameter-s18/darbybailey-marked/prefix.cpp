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
T path[10];int calls,limit,maxd;
bool dfs(const W& p,int d){
 if(++calls>limit)return false;
 unsigned seen=0;int idx[n],g[n],odds=0,bonds=0;
 for(int i=0;i<n;i++)idx[(int)p[(i+1)%n]]=i;
 for(int i=0;i<n;i++) {g[i]=idx[(p[i]+1)%n];bonds+=g[i]==i;}
 if(bonds==n|| (d<=4&&d>0&&bonds>=2*d))return true;
 if((maxd<10&&(d>=maxd||bonds+3*(maxd-d)<2*maxd))||d==10||bonds+3*(10-d)<n)return false;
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
 if((maxd<10&&bonds+1+3*(maxd-d-1)<2*maxd)||bonds+1+3*(9-d)<n)return false;
 for(int gain:{1,0})for(int i=0;i<n;i++)if(g[i]!=i)
 for(int j=i+1;j<n;j++)if(g[j]!=j)
 for(int k=j+1;k<n;k++)if(g[k]!=k&&((g[i]==j)+(g[j]==k)+(g[k]==i))==gain){
  if(step(i,j,k))return true;
  if(calls>limit)return false;
 }
 return false;
}
int main(int argc,char**argv){
 W p; set<W> all;limit=argc>1?atoi(argv[1]):5000;
 while(cin>>p){assert(p.size()==n);for(auto&x:p)x-='A';all.insert(canonical(p));}
 cerr<<all.size()<<" canonical"<<endl;
 int m=0,k=0;long long tot=0;
 for(auto q:all){
  for(char x:q)cout<<char('A'+x);
  calls=0;bool ok=false;
  W a=q,b=q;for(int i=0;i<n;i++)b[(int)a[i]]=i;
  for(int dep:{3,4,10}){maxd=dep;
    for(int iv=0;iv<2;iv++){
     q=iv?b:a;calls=0;
     if(dfs(q,0)){cout<<" "<<iv;ok=true;break;}
    }
    if(ok)break;
  }
  if(ok){int d=0;for(;d<10;d++){
    int b=0;for(int i=0;i<n;i++)b+=q[(i+1)%n]==(q[i]+1)%n;
    if(b==n||(d<=4&&d>0&&b>=2*d))break;
    auto [i,j,l]=path[d];rotate(q.begin()+i,q.begin()+j,q.begin()+l);
    cout<<' '<<char('A'+i)<<char('A'+j)<<char('A'+l);
  }}else k++;
  cout<<'\n';tot+=calls;
  if(++m%10000==0)cerr<<m<<' '<<k<<' '<<tot<<endl;
 }
 cerr<<m<<' '<<k<<' '<<tot<<endl;
}
