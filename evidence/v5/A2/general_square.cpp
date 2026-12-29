// Arbitrary number of disjoint p-cycles; quotient-pair fixed sets. C++17.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <map>
#include <unordered_map>
#include <vector>
using namespace std;using ll=long long;
struct A{int u,v,w;};int fact[13]={1};int n,p,q;ll states;
struct Fixed{
 int m;vector<int> typ,sz,remaining;vector<vector<A>>internal;
 vector<vector<vector<A>>> opt;vector<unordered_map<uint64_t,int>> memo;
 Fixed(vector<int> type):m(type.size()),typ(type),sz(m),remaining(m+1),internal(m),opt(m,vector<vector<A>>(m)),memo(m+1){
   for(int i=m-1;i>=0;i--){int b=sz[i]=(typ[i]?p:1);remaining[i]=remaining[i+1]+b;
     for(int k=0;k<b;k++){int w=(ll)fact[b-1]/fact[k]/fact[b-1-k]*(1<<k)%q;if(w)internal[i].push_back({2*(b-1)+k,0,w});}
     for(int j=i+1;j<m;j++){int c=sz[j],g=(typ[i]>=2&&typ[i]==typ[j])?b:1;
       map<pair<int,int>,int> f={{{0,0},1}};
       for(int h=0;h<2*g;h++){map<pair<int,int>,int> next;
         for(auto [x,w]:f)for(auto [a,d]:{pair<int,int>{3,0},{1,1},{0,3}}){auto y=make_pair(x.first+a*c/g,x.second+d*b/g);next[y]=(next[y]+w)%q;}f.swap(next);}
       for(auto [x,w]:f)if(w)opt[i][j].push_back({x.first,x.second,w});
     }
   }
 }
 int eval(int i,vector<int> r){
  if(i==m)return 1;
  int t=0;while(t<(int)r.size()){int b=t;while(t<(int)r.size()&&typ[i+t]==typ[i+b])t++;sort(r.begin()+b,r.begin()+t);}
  int N=remaining[i],mass=0;uint64_t key=0;for(int j=i;j<m;j++){
    int d=r[j-i],s=sz[j];if(d<2*(s-1)||d>3*(s-1)+6*(N-s))return 0;
    mass+=s*d;key=key*64+d;
  }if(mass<2*N*(N-1)||mass>3*N*(N-1))return 0;
  auto it=memo[i].find(key);if(it!=memo[i].end())return it->second;states++;
  int h=r[0];r.erase(r.begin());vector<int> z=r;
  vector<vector<A>> row(m);vector<int> lo(m+1),hi(m+1);
  int min_i=internal[i].front().u,max_i=internal[i].back().u;lo[m]=min_i;hi[m]=max_i;
  for(int j=m-1;j>i;j--){int original=r[j-i-1],b=sz[j],top=3*(b-1)+6*(remaining[i+1]-b),bot=2*(b-1);
    for(auto a:opt[i][j])if(original-a.v>=bot&&original-a.v<=top)row[j].push_back(a);
    if(row[j].empty())return 0;lo[j]=lo[j+1]+row[j].front().u;hi[j]=hi[j+1]+row[j].back().u;
  }
  function<int(int,int,int,int,ll,int,int)> walk=[&](int j,int rem,int first,int ct,ll den,int len,int mult){
    if(rem<lo[j]||rem>hi[j])return 0;
    if(j==m){for(auto a:internal[i])if(a.u==rem)return (a.w*mult)%q*eval(i+1,z)%q;return 0;}
    bool last=j+1==m||typ[j]!=typ[j+1]||r[j-i-1]!=r[j-i];int acc=0;
    for(int k=first;k<(int)row[j].size();k++){auto a=row[j][k];int cnt=(k==first?ct+1:1);
      ll D=(k==first?den:den*fact[ct]);int L=len+1;
      int w=(ll)mult*a.w%q;if(!w)continue;
      if(last){w=(ll)w*(fact[L]/(D*fact[cnt]))%q;if(!w)continue;}
      z[j-i-1]=r[j-i-1]-a.v;
      acc+=walk(j+1,rem-a.u,last?0:k,last?0:cnt,last?1:D,last?0:L,w);
    }return acc%q;
  };
  int v=walk(i+1,h,0,0,1,0,1);memo[i].emplace(key,v);return v;
 }
};
int main(int argc,char**argv){
 if(argc!=3)return 2;n=atoi(argv[1]);p=atoi(argv[2]);int t=n/p,s=n%p;if(t<2||n>14||(p!=2&&p!=3&&p!=5&&p!=7))return 2;
 q=p*p;for(int k=1;k<=12;k++)fact[k]=fact[k-1]*k;vector<Fixed> count;
 for(int mode=0;mode<=2;mode++){vector<int> tt(s+(mode==1?p:0),0);tt.insert(tt.end(),t-(mode==1?1:mode==2?2:0),1);if(mode==2)tt.insert(tt.end(),2,2);
   // All examples run here use <=9 remaining entities; base-64 key must stay injective.
   if(tt.size()>10)return 3;count.emplace_back(tt);}
 int total=0;cout<<"n="<<n<<" p="<<p<<" modulus="<<q<<" | P F F0 Fparallel combined\n";
 for(int P=2*(n-1);P<=3*(n-1);P++){int f[3];for(int k=0;k<3;k++)f[k]=count[k].eval(0,vector<int>(count[k].m,P));
   int v=((f[0]+t*(f[1]-f[0])+(p-1)*(t*(t-1)/2)*(f[2]-f[0]))%q+q)%q;total=(total+v)%q;
   cout<<P<<" "<<f[0]<<" "<<f[1]<<" "<<f[2]<<" "<<v<<"\n"<<flush;}
 cout<<"total "<<total<<" mod "<<q<<" ; states "<<states<<"\n";
return 0;
}
