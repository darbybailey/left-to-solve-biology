#include <algorithm>
#include <array>
#include <iostream>
#include <string>
#include <cassert>
using namespace std;
constexpr int n=19;
using W=array<unsigned char,n>;
struct T{int a,b,c;};
T cuts[4];
T sorted(int i,int j,int k){
 if(i>j)swap(i,j);
 if(j>k)swap(j,k);
 if(i>j)swap(i,j);
 return {i,j,k};
}
W change(W q,T t){
 rotate(q.begin()+t.a+1,q.begin()+t.b+1,q.begin()+t.c+1);
 return q;
}
W graph(const W& p){
 W idx,g;
 for(int i=0;i<n;i++)idx[p[(i+1)%n]]=i;
 for(int i=0;i<n;i++)g[i]=idx[(p[i]+1)%n];
 return g;
}
bool cw(int i,int j,int k){
 return ((i<j&&j<k)||(j<k&&k<i)||(k<i&&i<j));
}
int last(const W& p,int dep){
 W g=graph(p);
 for(int i=0;i<n;i++){
  int j=g[i],k=g[j];
  if(i<j&&j<k&&g[k]==i){cuts[dep]={i,j,k};return dep+1;}
 }
 return 0;
}
int middle(const W& p){
 W g=graph(p);
 for(int i=0;i<n;i++){
  int j=g[i],k=g[j];
  if(!cw(i,j,k))continue;
  cuts[1]=sorted(i,j,k);
  if(g[k]==i)return 2;
  if(last(change(p,cuts[1]),2))return 3;
 }
 return 0;
}
int first(const W& p){
 W g=graph(p);
 for(int i=0;i<n;i++){
  int j=g[i];
  for(int k=(j+1)%n;k!=i;k=(k+1)%n){
    cuts[0]=sorted(i,j,k);
    int v=middle(change(p,cuts[0]));if(v)return v;
  }
 }
 return 0;
}
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 string s;long long num[2][4]={};
 while(cin>>s){
  W a{},b{};for(int i=0;i<n;i++){a[i]=s[i]-65;b[a[i]]=i;}
  int t=first(a),iv=0;
  if(!t){iv=1;t=first(b);}
  num[iv][t]++;
  cout<<s;
  if(t){
   W q=iv?b:a;
   cout<<' '<<iv;
   for(int r=0;r<t;r++){
    T x=cuts[r];q=change(q,x);
    cout<<' '<<char(x.a+66)<<char(x.b+66)<<char(x.c+66);
   }
   int nb=0;for(int i=0;i<n;i++)nb+=(q[i]+1)%n==q[(i+1)%n];
   assert(nb>=2*t);
  }
  cout<<'\n';
 }
 for(auto& r:num)cerr<<r[0]<<' '<<r[2]<<' '<<r[3]<<'\n';
}
