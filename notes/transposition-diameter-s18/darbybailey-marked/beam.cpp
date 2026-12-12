#include <algorithm>
#include <array>
#include <string>
#include <iostream>
#include <cassert>
#include <vector>
#include <unordered_set>
using namespace std;
constexpr int n=19;
using W=string;
struct Node{W x;int score;string log;};
int score(const W& p, int d){
 unsigned seen=0;int idx[n],g[n],odds=0,bonds=0,twos=0;
 for(int i=0;i<n;i++)idx[(int)p[(i+1)%n]]=i;
 for(int i=0;i<n;i++) {g[i]=idx[(p[i]+1)%n];bonds+=g[i]==i;}
 if(bonds==n)return 99999;
 if(d==10||bonds+3*(10-d)<n)return -1;
 for(int i=0;i<n;i++)if(!(seen>>i&1)){
  int j=i,r=0;do{seen|=1u<<j;j=g[j];r^=1;}while(j!=i);odds+=r;
 }
 if(n-odds>2*(10-d))return -1;
 for(int i=0;i<n;i++){
  int j=g[i],k=g[j];if((i<j&&j<k)||(j<k&&k<i)||(k<i&&i<j))twos+=1+(g[k]==i);
 }
 return 12*odds+9*bonds+6*twos;
}
string find_path(const W& p,int cap){
 vector<Node> A{{p,0,""}},B;
 auto comp=[](const Node&a,const Node&b){return a.score>b.score||(a.score==b.score&&a.x<b.x);};
 for(int d=1;d<=10;d++){
  unordered_set<W> seen;
  B.clear();
  for(auto &v:A){
   int ids[n],m=0;
   for(int i=0;i<n;i++)if((v.x[i]+1)%n!=v.x[(i+1)%n])ids[m++]=i+1;
   for(int a=0;a<m;a++)for(int b=a+1;b<m;b++)for(int c=b+1;c<m;c++){
    int i=ids[a],j=ids[b],k=ids[c];W q=v.x;rotate(q.begin()+i,q.begin()+j,q.begin()+k);
    int s=score(q,d);if(s<0)continue;
    if(s==99999)return v.log+" "+char(65+i)+char(65+j)+char(65+k);
    if(!seen.insert(q).second)continue;
    B.push_back({q,s,v.log+" "+char(65+i)+char(65+j)+char(65+k)});
   }
  }
  if(B.size()>(unsigned)cap){nth_element(B.begin(),B.begin()+cap,B.end(),comp);B.resize(cap);}
  A.swap(B);
 }
 return "";
}
int main(int argc,char**argv){
 W w;int left=0;
 while(cin>>w){
  W p=w;for(auto&x:p)x-='A'; string s=find_path(p,atoi(argv[1]));
  cout<<w<<(s.empty()?"":" 0"+s)<<endl;left+=s.empty();
 }
 cerr<<left<<" left\n";
}
