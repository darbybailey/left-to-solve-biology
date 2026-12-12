#include <cassert>
#include <array>
#include <cstdio>
#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <sstream>
#include <algorithm>
using namespace std;
using U=unsigned __int128;
int id[20][20][20];
int main(int argc,char **argv){
 assert(argc==3);
 ios::sync_with_stdio(false);
 cin.tie(nullptr);
 ifstream in(argv[1]);ofstream out(argv[2],ios::binary);
 assert(in && out);
 int m=0;
 for(int i=1;i<=19;i++)for(int j=i+1;j<=19;j++)for(int k=j+1;k<=19;k++)id[i][j][k]=++m;
 assert(m==969);
 long long paths=0,moves=0;
 string line,ref,prev;
 while(getline(cin,line)){
    assert(in>>ref);
    assert(ref>prev);prev=ref;
    assert(line.substr(0,19)==ref);assert(ref.size()==19);
    assert(line[19]==' '&&(line[20]=='0'||line[20]=='1'));
    string w=ref;
    if(line[20]=='1')for(int i=0;i<19;i++)w[ref[i]-65]=65+i;
    int d=(line.size()-21)/4;
    assert(d>0&&d<=10&&21+4*d==line.size());
    U code=(line[20]-'0');
    for(int a=0;a<d;a++){
       int b=21+4*a;
       int i=line[b+1]-65,j=line[b+2]-65,k=line[b+3]-65;
       assert(line[b]==' '&&1<=i&&i<j&&j<k&&k<=19);
       rotate(w.begin()+i,w.begin()+j,w.begin()+k);
       code|=U(id[i][j][k])<<(1+10*a);
    }
    assert(w=="ABCDEFGHIJKLMNOPQRS");
    for(int b=0;b<13;b++){out.put(char(code&255));code>>=8;}
    assert(!code);
    ++paths;moves+=d;
 }
 assert(!(in>>ref));out.close();assert(out);
 cout<<argv[2]<<' '<<paths<<' '<<moves<<endl;
}
