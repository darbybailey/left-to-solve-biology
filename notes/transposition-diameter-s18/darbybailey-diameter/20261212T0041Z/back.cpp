// Independent backwards enumeration. The two known end labels are 0 and 1.
#include <cassert>
#include <iostream>
#include <string>
#include <algorithm>
#include <cstdlib>
using namespace std;
constexpr int N=19;
int D,fwd[N],backward[N],rank2[N],A[N],Q[N],first;
unsigned pick[N];long long cnt,done,reps;int split;
int spin(int a,int b,int c){return ((a>b)^(b>c)^(a>c))?-1:1;}
bool triple(int a,int b,int c){
 if(a==c)return true;
 if(fwd[c]==a)return false;
 return spin(a,b,c)==-1&&spin(rank2[a],rank2[b],rank2[c])==1;
}
bool crossing(int *r){
 // Traverse pairs in circular order. Properly nested pairs form a stack.
 int z[N],stack[N],k=0;
 for(int a=0;a<N;a++)z[r[a]]=r[fwd[a]];
 for(int a=0;a<N;a++)if(z[z[a]]==a){
  if(z[a]>a)stack[k++]=z[a];
  else if(!k||stack[--k]!=a)return true;
 }
 return k!=0;
}
void emit(){
 for(int a=0;a<N;a++)Q[a]=rank2[a]/2;
 for(int a=0;a<N;a++)if((Q[fwd[a]]-Q[a]+N)%N<D)return;
 cnt++;
 if(crossing(A)||crossing(Q))return;
 done++;
 int inv[N];for(int i=0;i<N;i++)inv[Q[i]]=i;
 for(auto seq:{Q,inv})for(int r=0;r<N;r++)if(seq[(r+1)%N]==(seq[r]+N-1)%N){
   for(int t=1;t<N;t++){
    int j=(N+seq[(r+t+1)%N]-seq[(r+1)%N])%N;
    if(j<Q[t])return;
    if(j>Q[t])break;
   }
   for(int t=1;t<N;t++){
    int j=(N+seq[r]-seq[(r+N-t)%N])%N;
    if(j<Q[t])return;
    if(j>Q[t])break;
   }
 }
 ++reps;
 for(int i:Q)cout<<char('A'+i);
 cout<<'\n';
}
void grow(int x,int i,unsigned unused){
 int y=(x+N-1)%N;
 
 for(unsigned t=pick[y]&unused;t;t&=t-1){
  int v=__builtin_ctz(t);
  if(i>1&&v==first)continue; if(i==N-1&&v!=split)continue;
  rank2[v]=2*i;backward[y]=v;fwd[v]=y;
  if((backward[v]<0||triple(backward[v],v,y))&&(fwd[y]<0||triple(v,y,fwd[y]))){
    if(i==1)emit();else grow(v,i-1,unused^(1u<<v));
  }
  fwd[v]=backward[y]=-1;
  if(i>1)rank2[v]=3;
 }
}
int main(int argc,char**argv){
 D=2;split=atoi(argv[1]);ios::sync_with_stdio(false);
 for(int y=0;y<N;y++){
  fwd[y]=backward[y]=-1;rank2[y]=3;A[y]=y;
  for(int v=0;v<N;v++)if((v+N-y)%N>=D)pick[y]|=1u<<v;
 }
 first=N+1-D;rank2[0]=0;rank2[first]=2;
 fwd[0]=N-D;backward[N-D]=0;
 grow(0,N-1,(1u<<N)-2);
 cerr<<split<<' '<<cnt<<' '<<done<<' '<<reps<<'\n';
}
