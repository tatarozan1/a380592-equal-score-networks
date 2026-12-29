// Exact complete score-profile maxima by draw count for a small terminal league.
// Every stage checks labelled mass 3^(m*(m-1)); keys encode sorted scores.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <unordered_map>
#include <vector>
using namespace std;using I=uint64_t;
const int X[6]={6,4,3,2,1,0},Y[6]={0,1,3,2,4,6},W[6]={1,2,2,1,2,1};
int fac[]={1,1,2,6,24,120,720};
map<int,I> maxima;
I orbit(const array<int,6>&v,int n){int d=1,h=0;for(int i=0;i<n;i++){if(i==0 || v[i]==v[i-1])h++;else {d*=fac[h];h=1;}}d*=fac[h];return fac[n]/d;}
I key(const array<int,6>&v,int n){I x=0;for(int i=0;i<n;i++)x|=I(v[i])<<(5*i);return x;}
array<int,6> unpack(I x,int n){array<int,6>v{};for(int i=0;i<n;i++)v[i]=(x>>(5*i))&31;return v;}
void add(int i,int n,int p,I z,const array<int,6>&base,array<int,6>&v,unordered_map<I,I>&out){
 if(i==n){v[n]=p;auto u=v;sort(u.begin(),u.begin()+n+1);out[key(u,n+1)]+=z;return;}
 for(int h=0;h<6;h++){v[i]=base[i]+X[h];add(i+1,n,p+Y[h],W[h]*z,base,v,out);}
}
int main(int argc,char**argv){int max_n=argc>1?atoi(argv[1]):5;if(max_n<2||max_n>6)return 2;
 unordered_map<I,I> old{{0,1}};cout<<"n,d,max_profile_count"<<endl;cout<<"1,0,1"<<endl;
 for(int n=1;n<max_n;n++){int N=n+1;unordered_map<I,I> out;
 for(auto[k,z]:old){auto base=unpack(k,n),v=base;add(0,n,0,z,base,v,out);}
 old=move(out);map<int,I> maxs;I mass=0;for(auto[k,z]:old){mass+=z;auto v=unpack(k,N);I sz=orbit(v,N);if(z%sz)return 10;int d=3*N*n-accumulate(v.begin(),v.begin()+N,0);
 maxs[d]=max(maxs[d],z/sz);}
 I expected=1;for(int j=0;j<N*n;j++)expected*=3;if(mass!=expected)return 11;cerr<<"n="<<N<<" orbit_count="<<old.size()<<" mass="<<mass<<" OK"<<endl;
 for(auto[d,z]:maxs)cout<<N<<","<<d<<","<<z<<endl;}}
