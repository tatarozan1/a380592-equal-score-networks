// Enumerate fixtures invariant under all projective lines in F_p^2 for labelled teams.
// Independent of the Fourier grid and CRT count. C++17; one logical CPU.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <map>
#include <unordered_map>
#include <vector>
using namespace std;
using State=vector<int>; using ll=long long;
struct Arc{int a,b,w;};
const Arc Q[6]={{0,6,1},{1,4,2},{2,2,1},{3,3,2},{4,1,2},{6,0,1}};
int p,q,N; ll fact[16]; unordered_map<uint64_t,int> memo[16]; ll nodes=0;
int add(int a,int b){return (a+b)%q;}
bool inside_single(int h,int m){return h>=0 && h<=6*(m-1) && h!=6*(m-1)-1;}
int plain(State h){
  sort(h.begin(),h.end()); int m=h.size(); if(!m)return 1;
  if(!inside_single(h.front(),m)||!inside_single(h.back(),m))return 0;
  ll key=0,total=0,high=0,low=0;
  for(int i=0;i<m;i++){key=(key<<6)|(uint64_t)h[i];total+=h[i]; if(!inside_single(h[i],m))return 0;
    int k=i+1;high+=h[m-1-i];low+=h[i];
    if(low<2*k*(k-1) || high>3*k*(k-1)+6*k*(m-k))return 0;}
  if(total<2*m*(m-1)||total>3*m*(m-1))return 0;
  if(m<=1)return h[0]==0;
  auto &tab=memo[m];auto it=tab.find(key);if(it!=tab.end())return it->second;
  nodes++;
  int pivot= h[0] <= 6*(m-1)-h.back()?0:m-1;int target=h[pivot];h.erase(h.begin()+pivot);
  State a=h;
  function<int(int,int,int,int,ll,int)> walk=[&](int j,int rem,int first,int ct,ll den,int len){
    if(rem<0||rem>6*((int)h.size()-j))return 0;
    if(j==(int)h.size())return rem==0?plain(a):0;
    bool last=j+1==(int)h.size()||h[j]!=h[j+1];int acc=0;
    for(int k=first;k<6;k++){auto o=Q[k];int d=h[j]-o.b;if(!inside_single(d,m-1))continue;
      int cnt=k==first?ct+1:1;ll D=k==first?den:den*fact[ct];int L=len+1;
      ll mult=last?fact[L]/(D*fact[cnt]):1; a[j]=d;
      int w=(mult*o.w)%q;if(!w)continue;
      int v=walk(j+1,rem-o.a,last?0:k,last?0:cnt,last?1:D,last?0:L);
      acc=(acc+w*v)%q;
    }
    a[j]=h[j];return acc;
  };
  int v=walk(0,target,0,0,1,0);tab.emplace(key,v);return v;
}
map<pair<int,int>,int> inter(int steps,int scale){
  map<pair<int,int>,int> f={{{0,0},1}};
  for(int i=0;i<steps;i++){
    map<pair<int,int>,int> g; for(auto kv:f)for(auto ab:vector<pair<int,int>>{{3,0},{1,1},{0,3}}){
      auto t=make_pair(kv.first.first+scale*ab.first,kv.first.second+scale*ab.second);
      g[t]=(g[t]+kv.second)%q;}
    f.swap(g);
  }return f;
}
int fixed(int P,int clusters,int coupled){
  int s=N-clusters*p;State ini(s,P);map<int,int> ins;
  for(int j=0;j<p;j++){ll b=fact[p-1]/fact[j]/fact[p-1-j];ins[2*(p-1)+j]=b*(1LL<<j)%q;}
  map<pair<int,int>,int> fin;
  if(clusters==1){for(auto kv:ins)fin[{kv.first,0}]=kv.second;}
  else for(auto c:inter(coupled?2*p:2,coupled?1:p))for(auto x:ins)for(auto y:ins){
    auto key=make_pair(c.first.first+x.first,c.first.second+y.first);
    fin[key]=(fin[key]+c.second*x.second*y.second)%q;}
  function<int(int,State,int)> eliminate=[&](int level,State old,int h0){
    sort(old.begin(),old.end());State nw=old;
    function<int(int,int,int,int,ll,int)> walk=[&](int j,int h,int first,int ct,ll den,int len){
      if(h<2*(p-1) || h>3*(p-1)+6*(s-j)+6*p*(clusters-1))return 0;
      if(j==s){
        if(level+1<clusters)return eliminate(level+1,nw,h);
        pair<int,int> k=clusters==1?make_pair(h,0):make_pair(h0,h);
        auto it=fin.find(k);if(it==fin.end()||!it->second)return 0;return it->second*plain(nw)%q;
      }
      bool last=j+1==s||old[j]!=old[j+1];int acc=0;
      for(int k=first;k<6;k++){
        auto a=Q[k];int d=old[j]-p*a.b;
        int high=6*(s-1)+6*p*(clusters-level-1);
        if(d<0||d>high || (level+1==clusters&&!inside_single(d,s)))continue;
        int cnt=k==first?ct+1:1;ll D=k==first?den:den*fact[ct];int L=len+1;
        ll mult=last?fact[L]/(D*fact[cnt]):1;nw[j]=d;
        int w=(mult*a.w)%q;if(!w)continue;
        int v=walk(j+1,h-a.a,last?0:k,last?0:cnt,last?1:D,last?0:L);
        acc=(acc+w*v)%q;
      }
      nw[j]=old[j];return acc;
    };return walk(0,P,0,0,1,0);
  };return eliminate(0,ini,0);
}
int main(int argc,char**argv){
 if(argc!=3)return 2;N=atoi(argv[1]);p=atoi(argv[2]);if(p!=2&&p!=3&&p!=5&&p!=7)return 2;if(N<2*p||N>14||N-p>10)return 2; // base-64 key: at most 10 residual quotas
 q=p*p;fact[0]=1;for(int j=1;j<=15;j++)fact[j]=fact[j-1]*j;
 cout<<"n="<<N<<" p="<<p<<" modulus="<<q<<" | labelled C_p x C_p actions | P axis diagonal whole combined\n";
 int total=0;for(int P=2*(N-1);P<=3*(N-1);P++){
  int axis=fixed(P,1,0);int diag=fixed(P,2,1);int whole=fixed(P,2,0);
  int v=((2*axis+(p-1)*diag-p*whole)%q+q)%q;total=(total+v)%q;
  cout<<P<<" "<<axis<<" "<<diag<<" "<<whole<<" "<<v<<"\n"<<flush;
 }cout<<"total "<<total<<" mod "<<q<<" ; pure states "<<nodes<<"\n";
}
