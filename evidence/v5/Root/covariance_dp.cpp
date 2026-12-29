// Exact labeled 3-1-0 double-league coefficient, with 0, 1, or 2 disjoint fixed draws.
// Independent clean implementation: ordinary teams grouped by equal remaining score;
// endpoints of missing fixtures retained as named pairs until their first endpoint is removed.
#include <bits/stdc++.h>

using namespace std;using Z=__uint128_t;
string dec(Z x){if(!x)return "0";string s;while(x){s+=char(48+x%10);x/=10;}reverse(s.begin(),s.end());return s;}
using S=vector<int>;
const int pa[6]={6,4,3,2,1,0},pb[6]={0,1,3,2,4,6},w[6]={1,2,2,1,2,1};
const int sa[3]={3,1,0},sb[3]={0,1,3};
int C[15][15];
struct Option {int req; S residual; int mult;};
map<tuple<int,int,int>,vector<Option>> pattern;
vector<unordered_map<string,Z>> memo(15);
uint64_t states=0;
string key(const S&s){string k;for(int x:s)k+=char(x);return k;}
const vector<Option>& opts(int val,int cnt,int cap) {
 auto k=make_tuple(val,cnt,cap);auto it=pattern.find(k);if(it!=pattern.end())return it->second;
 vector<Option> ans; S t; auto gen=[&](auto&&self,int j,int left,int req,int weight)->void{
  if(j==6){if(!left)ans.push_back({req,t,weight});return;}
  int u=val-pb[j];if(u<0||u>cap){self(self,j+1,left,req,weight);return;}
  int ww=1;
  for(int z=0;z<=left;z++){self(self,j+1,left-z,req+z*pa[j],weight*C[left][z]*ww);t.push_back(u);ww*=w[j];}
  t.resize(t.size()-left-1);
 };gen(gen,0,cnt,0,1);return pattern.emplace(k,move(ans)).first->second;
}
bool feasible(S s) {
 sort(s.begin(),s.end());int n=s.size(),sum=0,lo=0,hi=0;
 for(int i=0;i<n;i++){int x=s[i];if(x<0||x>6*(n-1))return false;sum+=x;if(sum<2*i*(i+1))return false;
  int mx=min(x,(6*(n-1)-x)/2),mn=x%3;if(mx<mn)return false;mx-=((mx-mn)%3);lo+=mn;hi+=mx;}
 int D=3*n*(n-1)-sum;return D>=0&&D<=n*(n-1)&&lo<=2*D&&2*D<=hi;
}
Z solve(S s);
Z prefix(S special,S normal){
 if(special.empty())return solve(move(normal));
 int n=special.size()+normal.size(),cap=6*(n-2),p=special[0],t=special[1];
 if(p<0||t<0||p>6*(n-1)-3||t>6*(n-1)-3)return 0;
 for(int v:normal)if(v<0||v>6*(n-1))return 0;
 sort(normal.begin(),normal.end());
 vector<const vector<Option>*> groups;for(int i=0,j;i<(int)normal.size();i=j){for(j=i+1;j<(int)normal.size()&&normal[j]==normal[i];j++);groups.push_back(&opts(normal[i],j-i,cap));}
 Z total=0;S tail,rem;
 auto group=[&](auto&&self,int i,int need,Z weight)->void{
  if(need<0)return;
  if(i==(int)groups.size()){if(!need)total+=weight*prefix(tail,rem);return;}
  for(auto &o:*groups[i])if(o.req<=need){auto old=rem.size();rem.insert(rem.end(),o.residual.begin(),o.residual.end());self(self,i+1,need-o.req,weight*o.mult);rem.resize(old);}
 };
 auto named=[&](auto&&self,int i,int need,Z weight)->void{
  if(need<0)return;
  if(i==(int)special.size()){group(group,0,need,weight);return;}
  for(int j=0;j<6;j++){int q=special[i]-pb[j];if(q>=0&&q<=cap){tail.push_back(q);self(self,i+1,need-pa[j],weight*w[j]);tail.pop_back();}}
 };
 for(int j=0;j<3;j++){int q=t-sb[j];if(q<0||q>cap)continue;rem={q};named(named,2,p-sa[j],Z(1));}
 return total;
}
Z solve(S s){
 if(!feasible(s))return 0;
 sort(s.begin(),s.end());int n=s.size();if(n==1)return s[0]==0;
 string k=key(s);auto it=memo[n].find(k);if(it!=memo[n].end())return it->second;
 states++;int p=s.front(); // choose extreme with lower number of unrestricted assignments
 if(3*(n-1)-s.front()<s.back()-3*(n-1)){p=s.back();s.pop_back();}else s.erase(s.begin());
 vector<const vector<Option>*> groups;for(int i=0,j;i<(int)s.size();i=j){for(j=i+1;j<(int)s.size()&&s[j]==s[i];j++);groups.push_back(&opts(s[i],j-i,6*(n-2)));}
 sort(groups.begin(),groups.end(),[](auto a,auto b){return a->size()<b->size();});
 int m=groups.size();vector<int> lo(m+1),hi(m+1);
 for(int i=m-1;i>=0;i--){if(groups[i]->empty())return memo[n][k]=0;int l=10000,h=-1;for(auto&o:*groups[i]){l=min(l,o.req);h=max(h,o.req);}lo[i]=lo[i+1]+l;hi[i]=hi[i+1]+h;}
 Z ans=0;S rem;auto rec=[&](auto&&self,int i,int need,Z weight)->void{
  if(need<lo[i]||need>hi[i])return;if(i==m){ans+=weight*solve(rem);return;}
  for(auto&o:*groups[i])if(o.req<=need&&need-o.req>=lo[i+1]&&need-o.req<=hi[i+1]){auto old=rem.size();rem.insert(rem.end(),o.residual.begin(),o.residual.end());self(self,i+1,need-o.req,weight*o.mult);rem.resize(old);}
 };rec(rec,0,p,Z(1));return memo[n][k]=ans;
}
int main(int argc,char**argv){
 for(int i=0;i<15;i++){C[i][0]=C[i][i]=1;for(int j=1;j<i;j++)C[i][j]=C[i-1][j]+C[i-1][j-1];}
 int n=atoi(argv[1]);assert(n>=4&&n<=10);
 for(int P=2*(n-1);P<=3*(n-1);P++){
  Z t=solve(S(n,P)),one=prefix(S(2,P-1),S(n-2,P)),two=prefix(S(4,P-1),S(n-4,P));
  assert(one*n*(n-1)==t*n*(3*(n-1)-P)); // fixed P: exact draw count n(3(n-1)-P)
  cout<<n<<","<<P<<","<<dec(t)<<","<<dec(one)<<","<<dec(two)<<","<<states<<endl;
 }
}
