// Independent exact lower bound. All 19 labels always retained. Memoize identical maps only.
#include <array>
#include <cassert>
#include <iostream>
#include <unordered_set>
#include <string>
using namespace std;
constexpr int n=19;
using Map=array<unsigned char,n>;
unordered_set<string> visited;
long long arcs=0, examined=0;
int odd(const Map &g){
 unsigned pending=(1u<<n)-1;
 int z=0;
 while(pending){
  int i=__builtin_ctz(pending),j=i,m=0;
  do{pending^=1u<<j;j=g[j];m^=1;}while(i!=j);
  z+=m;
 }
 return z;
}
bool can(Map g,int o){
 if(o==19)return true;
 if(!visited.emplace(reinterpret_cast<const char*>(g.data()),n).second)return false;
 Map pred,order;
 for(int i=0;i<n;i++)pred[g[i]]=i;
 order[0]=0;
 // On labels G = S^-1 F, so S(i) = F(G^-1(i)).
 for(int i=1;i<n;i++)order[i]=(pred[order[i-1]]+1)%n;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){
  int a=order[i],b=order[j],c=order[k];
  examined++;
  // G'=(a b c)^-1 G, acting on the values of the map.
  g[pred[a]]=c;g[pred[b]]=a;g[pred[c]]=b;
  if(odd(g)==o+2){arcs++;if(can(g,o+2))return true;}
  g[pred[a]]=a;g[pred[b]]=b;g[pred[c]]=c;
 }
 return false;
}
int main(){
 int id;while(cin>>id){
  Map g{};int prev=0;
  for(int i=1;i<n;i++){int v;cin>>v;g[v-1]=prev;prev=v;}
  g[n-1]=prev;
  assert(odd(g)==1);
  arcs=examined=0;visited.clear();
  bool ok=can(g,1);
  assert(!ok && examined==969LL*visited.size());
  cout<<id<<" "<<visited.size()<<" "<<examined<<" "<<arcs<<endl;
 }
}
