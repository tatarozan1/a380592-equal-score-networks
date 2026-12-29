// Independent variable-sum prefix enumerator. Each fixed prefix is traversed once
// (no outer shell loop). Final three phases are batched, with at most two
// b+c intervals per choice of a. Classical Montgomery R=65536, positive carry.
#include <immintrin.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <memory>
#include <numeric>
#include <vector>
using namespace std; static int A2second=-1;using U=uint64_t;using W=__uint128_t;using H=uint16_t;
unsigned pw(U a,U k,unsigned p){U s=1;while(k){if(k%2)s=s*a%p;a=a*a%p;k/=2;}return s;}
bool prime(int p){if(p<2)return false;for(int i=2;i*i<=p;i++)if(p%i==0)return false;return true;}
int root(int k,int p){for(int u=2;;u++){auto w=pw(u,(p-1)/k,p);bool ok=(pw(w,k,p)==1);for(int d=1;d<k&&ok;d++)if(k%d==0&&pw(w,d,p)==1)ok=false;if(ok)return w;}}
uint64_t ch(int n,int k){uint64_t s=1;for(int i=0;i<k;i++)s=s*(n-i)/(i+1);return s;}
void print128(W x){if(x>=10)print128(x/10);putchar('0'+x%10);}
template<int C> struct alignas(64) V{__m512i x[C];};
template<int C> struct Fourier {
 using T=V<C>; int n,L,Np,offset,p[32],rt[32],eta[32],first;U cap,fac=1,leaves=0;W mass=0;bool stop=false;
 T pp,pneg,one,zero{},sum{},iv[400],edge[50][50],cross[14][50];vector<T> triangle;
 static inline int index(int a,int b,int c){return c*(c+1)*(c+2)/6+b*(b+1)/2+a;}
 template<class Fun>void set(T&v,Fun f){alignas(64) H temp[32*C];for(int lane=0;lane<32*C;lane++){int s=(lane/n)%Np,h=lane%n;temp[lane]=f(s,h);}
  for(int i=0;i<C;i++)v.x[i]=_mm512_load_si512(temp+32*i);}
 // Full 16-bit moduli: if the mathematical sum crossed R, subtraction
 // modulo R is precisely the desired reduction because 0 <= sum < 2p.
 inline T add(T a,T b)const{for(int i=0;i<C;i++){auto z=_mm512_add_epi16(a.x[i],b.x[i]);auto carry=_mm512_cmplt_epu16_mask(z,a.x[i]);auto ge=_mm512_cmpge_epu16_mask(z,pp.x[i]);a.x[i]=_mm512_mask_sub_epi16(z,carry|ge,z,pp.x[i]);}return a;}
 inline T mul(const T&a,const T&b)const{T z;for(int i=0;i<C;i++){
   auto l=_mm512_mullo_epi16(a.x[i],b.x[i]);auto h=_mm512_mulhi_epu16(a.x[i],b.x[i]);
   auto m=_mm512_mullo_epi16(l,pneg.x[i]);auto sh=_mm512_add_epi16(h,_mm512_mulhi_epu16(m,pp.x[i]));
   auto carry=_mm512_cmplt_epu16_mask(sh,h);
   auto q=_mm512_mask_add_epi16(sh,_mm512_cmpneq_epi16_mask(l,_mm512_setzero_si512()),sh,_mm512_set1_epi16(1));
   carry|=_mm512_cmplt_epu16_mask(q,sh);auto ge=_mm512_cmpge_epu16_mask(q,pp.x[i]);
   z.x[i]=_mm512_mask_sub_epi16(q,carry|ge,q,pp.x[i]);}return z;}
 Fourier(int n,int L,int Np,int offset,int first,U cap):n(n),L(L),Np(Np),offset(offset),first(first),cap(cap){
  assert((n*Np+31)/32==C&&gcd(n,L)==1);int pc=0;for(int q=65535;q>n&&pc<offset+Np;q--)if(q%(n*L)==1&&prime(q)){if(pc>=offset)p[pc-offset]=q;pc++;}if(pc!=offset+Np)abort();
  for(int s=0;s<Np;s++){rt[s]=root(L,p[s]);eta[s]=root(n,p[s]);}
  set(pp,[&](int s,int){return p[s];});set(pneg,[&](int s,int){unsigned k=p[s],u=1;for(int z=0;z<5;z++)u=u*(2-k*u);return H(-u);});set(one,[&](int s,int){return 65536%p[s];});
  for(int x=1;x<400;x++)set(iv[x],[&](int s,int){return U(65536%p[s])*pw(x,p[s]-2,p[s])%p[s];});
  for(int a=0;a<L;a++)for(int b=0;b<L;b++)set(edge[a][b],[&](int s,int h){int q=p[s];U v=pw(eta[s],h,q);U x=v*pw(rt[s],a,q)%q,y=v*pw(rt[s],b,q)%q;U f=(pw(x,3,q)+pw(y,3,q)+x*y)%q;return f*f%q*65536%q;});
  for(int x=0;x<L;x++)cross[0][x]=one;for(int z=1;z<=n;z++)fac*=z;
  triangle.resize(ch(L+2,3));for(int c=0;c<L;c++)for(int b=0;b<=c;b++)for(int a=0;a<=b;a++){auto h=mul(mul(edge[a][b],edge[b][c]),edge[a][c]);int f=(a==c)?6:(a==b||b==c)?2:1;triangle[index(a,b,c)]=f>1?mul(h,iv[f]):h;}
 }
 inline bool possible(int k,int lo,int r)const{int lower=k*lo,hi=k*(L-1);return lower+((r-lower)%L+L)%L<=hi;}
 void dfs(int d,int lower,int run,int r,U den,const T&prefix){int k=n-d;T *w=cross[d];
  if(k==3){T whole{};unsigned corr[4]={1,(unsigned)ch(run+1,1),(unsigned)ch(run+2,2),(unsigned)ch(run+3,3)};U orbit[2][4];
   for(int eq=0;eq<2;eq++)for(int c=0;c<4;c++){int mult=1+(c&1)*(1+((c&2)>>1)),sf=c==3?6:c==0?1:2;orbit[eq][c]=fac/(den*sf*(eq?corr[mult]:1));}
   for(int a=lower;a<L;a++){int r2=r-a;if(r2<0)r2+=L;T bucket{};bool eq=d>0&&a==lower;
    for(int s2=r2;s2<=2*(L-1);s2+=L){int bl=max(a,s2+1-L),bh=s2/2;for(int b=bl;b<=bh;b++){int c=s2-b,dup=(a==b)+2*(b==c);T tr=triangle[index(a,b,c)];
     if(eq){int m=1+(b==a)+(c==a);tr=mul(tr,iv[corr[m]]);}
     bucket=add(bucket,mul(mul(w[b],w[c]),tr));leaves++;mass+=orbit[eq][dup];}}
    whole=add(whole,mul(w[a],bucket));}
   sum=add(sum,mul(prefix,whole));if(cap&&leaves>=cap)stop=true;return;}
  int lo=d==0&&first>=0?first:lower,hi=d==0&&first>=0?first:L-1;
  if(d==1&&A2second>=0){lo=max(lo,A2second);hi=min(hi,A2second);}
  for(int a=lo;a<=hi&&!stop;a++){int rr=r-a;if(rr<0)rr+=L;if(!possible(k-1,a,rr))continue;
   int next=(d&&a==lower)?run+1:1;T q=mul(prefix,w[a]);if(next>1)q=mul(q,iv[next]);for(int i=a;i<L;i++)cross[d+1][i]=mul(w[i],edge[a][i]);
   dfs(d+1,a,next,rr,den*next,q);}
 }
 void run(){auto st=chrono::steady_clock::now();dfs(0,0,0,0,1,one);double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();
  printf("n=%d L=%d first=%d second=%d complete=%d leaves=%lu mass=",n,L,first,A2second,!stop,leaves);print128(mass);printf(" seconds=%.6f\n",sec);
  if(stop)return;alignas(64) H temp[32*C];for(int i=0;i<C;i++)_mm512_store_si512(temp+32*i,sum.x[i]);for(int s=0;s<Np;s++){
   auto P=p[s];U tot=0;for(int h=0;h<n;h++)tot+=temp[s*n+h];unsigned den=U(n)*pw(L,n-1,P)%P*65536%P;
   printf("%d %lu\n",P,tot%P*(fac%P)%P*pw(den,P-2,P)%P);}
 }
};
template<int C>void go(int n,int L,int k,int off,int first,U cap){auto s=make_unique<Fourier<C>>(n,L,k,off,first,cap);s->run();}
int main(int argc,char**argv){if(argc!=8)return 2;A2second=atoi(argv[7]);int n=atoi(argv[1]),L=atoi(argv[2]),k=atoi(argv[3]),off=atoi(argv[4]),f=atoi(argv[5]);U cap=strtoull(argv[6],0,10);if(n<4||n>14||L<2||L>49||k<1||k>20||off<0||f< -1||f>=L||gcd(n,L)!=1)return 2;switch((n*k+31)/32){case 2:go<2>(n,L,k,off,f,cap);break;case 7:go<7>(n,L,k,off,f,cap);break;default:return 2;}}
