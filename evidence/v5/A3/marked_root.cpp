// V5 A3: V3 Computational_Evidence/N11/A2/wide.cpp recurrence; new marked-root moment accumulation.
#include <bits/stdc++.h>
#include <gmpxx.h>
#include <sys/resource.h>
using namespace std;
using U=uint64_t; using V=__uint128_t;
string fmt(V v){if(v==0)return "0";string s;for(;v;v/=10)s+=char('0'+v%10);reverse(s.begin(),s.end());return s;}
U mix(U a){a^=a>>33;a*=0xff51afd7ed558ccdull;a^=a>>33;a*=0xc4ceb9fe1a85ec53ull;return a^(a>>33);}
struct Map{
 struct Elem{ V h=0,v=0;}; vector<Elem> a; size_t n=0;
 size_t ix(V key){return mix((U) key + 0x9e3779b97f4a7c15ull*(U)(key>>64)) & (a.size()-1);}
 size_t find(V key){auto i=ix(key);while(a[i].h && a[i].h!=key)i=(i+1)&(a.size()-1);return i;}
 void init(){a.resize(1024);}
 void put(V key,V v){if(n*10>=a.size()*7){auto old=move(a);a=vector<Elem>(old.size()*2);for(auto&e:old)if(e.h)a[find(e.h)]=e;}a[find(key)]={key,v};n++;}
};
Map memo[12]; size_t calls[12],miss[12]; int xs[]={6,4,3,2,1,0},ys[]={0,1,3,2,4,6},mult[]={1,2,2,1,2,1};
struct Opt{V h;int m;};
struct Pattern{vector<Opt> t[61];int lo=60,hi=-1;};
unique_ptr<Pattern> patterns[12][33][12];
int fact[13],binom1[13][13]; long long unrestricted[11][61]; V baseZero=0;
void gen(Pattern &p,int j,int g,int count,int v,int nextmax,int l,V h,int m){
 if(g==0){p.t[l].push_back({h,m});p.lo=min(p.lo,l);p.hi=max(p.hi,l);return;}
 if(j==6)return;
 int s=v-ys[j];
 if(s<0||s>nextmax||s==nextmax-1){gen(p,j+1,g,count,v,nextmax,l,h,m);return;}
 V unit=(V)1<<(s*4);int limit=(j==5?g:0);
 for(int t=0;t<=g;++t){if(t>=limit)gen(p,j+1,g-t,count,v,nextmax,l+xs[j]*t,h+(V)t*unit,m*binom1[g][t]*(mult[j]==2?(1<<t):1));}
}
Pattern* getp(int k,int d,int c){
 auto &p=patterns[k][d][c];if(!p){p=make_unique<Pattern>();gen(*p,0,c,c,d,6*(k-2),0,0,1);}return p.get();
}
struct Query{Pattern *p;int l,h;};
V value(int k,V H);
template<bool Checked> V visit(int k, Query* q,int left,int req,V h){
 auto *p=q->p;V tot=0;if(left==1){if(req<0||req>60)return 0;for(auto&o:p->t[req]){V a=value(k-1,h+o.h);if constexpr(Checked){V b;if(__builtin_mul_overflow(a,(V)o.m,&b)||__builtin_add_overflow(tot,b,&tot))throw runtime_error("overflow");}else tot+=a*o.m;}return tot;}
 int lo=max(p->lo,req-q[1].h),hi=min(p->hi,req-q[1].l);
 for(int t=lo;t<=hi;++t)for(auto&o:p->t[t]){V a=visit<Checked>(k,q+1,left-1,req-t,h+o.h);if constexpr(Checked){V b;if(__builtin_mul_overflow(a,(V)o.m,&b)||__builtin_add_overflow(tot,b,&tot))throw runtime_error("overflow");}else tot+=a*o.m;}
 return tot;
}
V calc(int k,V H){int ds[12],cs[12],g=0,sum=0,mind=0,maxd=0,m=2*(k-1),ct=0;V bits=H;
 while(bits){U lo=(U)bits; int s=(lo?__builtin_ctzll(lo):64+__builtin_ctzll((U)(bits>>64)))/4;int c=(H>>(s*4))&15;bits &= ~((V)15<<(s*4));
  int hi=min(s,(3*m-s)/2),r=s%3;if(hi<r)return 0;hi-=((hi-r)%3);
  ds[g]=s;cs[g]=c;g++;sum+=c*s;ct+=c;if(sum<2*ct*(ct-1))return 0;mind+=c*r;maxd+=c*hi;}
 int twice=2*(3*k*(k-1)-sum);if(twice<mind||twice>maxd)return 0;
 int pivot=0;long long best=LLONG_MAX;for(int j=0;j<g;j++){long long w=unrestricted[k-1][ds[j]]*(cs[j]==1?2:3);if(w<best)pivot=j,best=w;}
 Query qs[12];int n=0;for(int j=0;j<g;j++){int c=cs[j]-(j==pivot);if(c==0)continue;auto p=getp(k,ds[j],c);if(p->hi<0)return 0;qs[n++]={p,p->lo,p->hi};}
 sort(qs,qs+n,[](const Query&a,const Query&b){return a.h-a.l<b.h-b.l;});for(int j=n-2;j>=0;--j)qs[j].l+=qs[j+1].l,qs[j].h+=qs[j+1].h;
 return k>=10?visit<true>(k,qs,n,ds[pivot],0):visit<false>(k,qs,n,ds[pivot],0);
}
V value(int k,V h){calls[k]++;if(k==1)return h==1;auto &tab=memo[k];size_t i=tab.find(h);if(tab.a[i].h)return tab.a[i].v;miss[k]++;V v=calc(k,h);tab.put(h,v);return v;}
int main(int argc,char **argv){
 for(int i=0;i<=11;i++){binom1[i][0]=binom1[i][i]=1;for(int j=1;j<i;j++)binom1[i][j]=binom1[i-1][j-1]+binom1[i-1][j];}
 unrestricted[0][0]=1;for(int i=1;i<=10;i++)for(int q=0;q<=6*i;q++)for(int x: xs)if(q>=x)unrestricted[i][q]+=unrestricted[i-1][q-x];
 for(auto &m:memo)m.init();int n=atoi(argv[1]);vector<int> ps;for(int i=2;i<argc;i++)ps.push_back(atoi(argv[i]));if(ps.empty())for(int i=2*(n-1);i<=3*(n-1);i++)ps.push_back(i);
 if(n<4||n>11){cerr<<"n must be in 4..11"<<endl;return 2;}
 using cpp_int=mpz_class;cpp_int total=0;
 cout<<"n,P,A,weighted_pivot_win_dispersion_squared,weighted_pivot_double_decided_pairs,ordered_disjoint_decisive_incidence"<<endl;

 for(int p:ps) {
   cpp_int v=0,u=0,b=0; int j=p-2*(n-1); Pattern* pat=getp(n,p,n-1);
   for(auto &o:pat->t[p]){
     auto sub=value(n-1,o.h); if(!sub)continue;
     cpp_int mass=cpp_int(fmt(sub))*o.m; int wins=0, doub=0, group=0;
     for(int a=0;a<6;a++) {
       int s=p-ys[a]; if(s<0||s>31)continue;
       int ct=(o.h>>(s*4))&15; group+=ct;
       static const int win[6]={2,1,1,0,0,0}; wins+=ct*win[a];
       if(a==0||a==2||a==5)doub+=ct;
     }
     if(group!=n-1)throw logic_error("wrong root group");
     v+=mass; u+=mass*((wins-j)*(wins-j)); b+=mass*doub;
   }
   cpp_int dis=v*(n*(n-4)*j*j+n*j)-9*n*u+n*b;
   cout<<n<<","<<p<<","<<v<<","<<u<<","<<b<<","<<dis<<endl;
 } }
