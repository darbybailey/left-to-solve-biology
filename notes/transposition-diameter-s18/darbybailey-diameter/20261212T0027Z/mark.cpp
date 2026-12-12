// C++17. Path extensions in G, pinned reversed triple. No external dependencies.
#include <iostream>
#include <fstream>
#include <cstdint>
#include <algorithm>
#include <chrono>
#include <cassert>
using namespace std;
using U=uint32_t; using V=uint64_t;
constexpr int n=19;
int g[n],label[n],q[n],col[n];
U avail[n],ok[n][n];
V nodes,even_count,realizable,inverse_ok,filtered;
ofstream fout;
bool positive(int x,int y,int z){return (x<y&&y<z)||(y<z&&z<x)||(z<x&&x<y);}
bool patterns(int *G) {
 int chord[n],m=0;
 for(int i=0;i<n;i++) {
   int j=G[i],k=G[j];
   if(k==i&&i<j){
     for(int h=0;h<m;h++)if(chord[h]>i&&chord[h]<j)return false;
     chord[m++]=j;
   }
   if(i<j && i<k && G[k]==i){
     if(k>=j)return false;
     U r[3]={};
     for(int x=0;x<n;x++)if(x!=i&&x!=j&&x!=k)
       r[(x>i&&x<k)?0:(x>k&&x<j)?1:2]|=1u<<x;
     for(int z=0;z<3;z++)for(U v=r[z];v;v&=v-1)
       if(r[(z+1)%3]>>G[__builtin_ctz(v)]&1u)return false;
   }
 }
 return true;
}
void visit(){
 even_count++;
 int x=0;
 for(int i=0;i<n;i++){
   label[x]=i; x=(g[x]+1)%n;
   if(x==0&&i<n-1)return;
 }
 assert(x==0);
 realizable++;
 for(int i=0;i<n;i++)if(g[g[i]]!=i&&!positive(label[i],label[g[i]],label[g[g[i]]]))return;
 inverse_ok++;
 for(int i=0;i<n;i++)q[label[g[i]]]=label[i];
 if(!patterns(g)||!patterns(q))return;
 filtered++;
 for(int i=0;i<n;i++)fout<<char('A'+label[i]);
 fout<<'\n';
}
void cycles(U rem,int sign);
void path(U rem,int sign,int a,int b,int u,int v){
 ++nodes;
 U mask=ok[u][v];
 if((mask>>a&1u) && (ok[v][a]>>b&1u)){
   g[v]=a;
   if(!rem){if(sign==0)visit();}
   else if(rem&(rem-1))cycles(rem,sign);
 }
 for(U w=rem&mask;w;w&=w-1){
   int x=__builtin_ctz(w);g[v]=x;
   path(rem^(1u<<x),sign^1,a,b,v,x);
 }
}
void cycles(U rem,int sign){
 int a=__builtin_ctz(rem);rem^=1u<<a;
 for(U w=rem&avail[a];w;w&=w-1){
   int b=__builtin_ctz(w);
   g[a]=b;
   path(rem^(1u<<b),sign^1,a,b,a,b);
 }
}
int main(int argc,char**argv){
 assert(argc==2);fout.open(argv[1]);assert(fout);
 int a,b,c;V expected;
 while(cin>>a>>b>>c>>expected){
   assert(a+b+c==16);
   auto t=chrono::steady_clock::now();
   int r=a+1,s=a+b+2;g[0]=s;g[s]=r;g[r]=0;
   U rem=((1u<<n)-1)^1u^(1u<<r)^(1u<<s);
   for(int i=0;i<n;i++)col[i]=(i>r)+(i>s);
   for(int i=0;i<n;i++){
     avail[i]=0;
     for(int j=0;j<n;j++)if(i!=j&&((j+1)%n)!=i&&col[j]!=(col[i]+1)%3)
         avail[i]|=1u<<j;
     for(int j=0;j<n;j++){
        ok[j][i]=avail[i];
        for(int k=0;k<n;k++)if(positive(j,i,k))ok[j][i]&=~(1u<<k);
     }
   }
   nodes=even_count=realizable=inverse_ok=filtered=0;
   cycles(rem,0);
   cout<<a<<' '<<b<<' '<<c<<' '<<nodes<<' '<<even_count<<' '<<realizable<<' '<<inverse_ok<<' '<<filtered<<' '
     <<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<endl;
   assert(even_count==expected);
 }
}
