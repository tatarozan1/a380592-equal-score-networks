// Seven-type variant of the rank-two truncation, counting mod p^3.
#define main square_unused_main
#include "general_square.cpp"
#undef main
long long C(int n,int k){if(k<0||k>n)return 0;long long x=1;for(int j=1;j<=k;j++)x=x*(n-j+1)/j;return x;}
int main(int argc,char**argv){
 if(argc!=3)return 2;n=atoi(argv[1]);p=atoi(argv[2]);int t=n/p,s=n%p;
 if(t<2||n>14||(p!=2&&p!=3&&p!=5&&p!=7))return 2;q=p*p*p;
 for(int k=1;k<=12;k++)fact[k]=fact[k-1]*k;
 struct Q{int z;vector<int> g;long long mult;int A,B;};
 vector<Q> cases={{0,{},1,0,0},{1,{},t,0,0},{0,{2},(p-1)*C(t,2),0,0},
 {2,{},C(t,2),2,p-1},{1,{2},(long long)t*C(t-1,2)*(p-1),1,1},
 {0,{3},C(t,3)*(p-1)*(p-1),0,3},{0,{2,2},3*C(t,4)*(p-1)*(p-1),0,2}};
 vector<Fixed> fx;vector<int> ix;
 for(int j=0;j<7;j++){
   auto x=cases[j];bool needed=x.mult>0&&(j<3||x.mult%p);
   if(!needed){ix.push_back(-1);continue;}
   vector<int> v(s+p*x.z,0);int used=x.z;for(int g:x.g)used+=g;
   assert(used<=t);v.insert(v.end(),t-used,1);for(int k=0;k<(int)x.g.size();k++)v.insert(v.end(),x.g[k],2+k);
   if(v.size()>10)return 3;ix.push_back(fx.size());fx.emplace_back(v);
 }
 int total=0;cout<<"n="<<n<<" p="<<p<<" modulus="<<q<<" | P full zero pair zz zp triple pp combined (-=not needed)\n";
 for(int P=2*(n-1);P<=3*(n-1);P++){int h[7]={};
   for(int j=0;j<7;j++)if(ix[j]>=0){auto &f=fx[ix[j]];h[j]=f.eval(0,vector<int>(f.m,P));}
   int dA=h[1]-h[0],dB=h[2]-h[0];long long v=h[0]+cases[1].mult*dA+cases[2].mult*dB;
   for(int j=3;j<7;j++)if(ix[j]>=0)v+=cases[j].mult*(h[j]-h[0]-cases[j].A*dA-cases[j].B*dB);
   int r=(v%q+q)%q;total=(total+r)%q;cout<<P;for(int j=0;j<7;j++)if(ix[j]>=0)cout<<" "<<h[j];else cout<<" -";cout<<" "<<r<<"\n"<<flush;
 }cout<<"total "<<total<<" mod "<<q<<" ; states "<<states<<"\n";
}
