// CRIM arbitrary-width finite parity cutoff verifier, normal + misere.
// Derive a candidate on the reduced grid by downward moves, then verify on
// the finer grid for one-step decrements and merges over the entire domain.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <cstring>
#include <stdexcept>
using I=std::uint64_t;
int t,r,b,B;
I p[20];
bool symbolic=false;
bool m;
std::vector<std::int8_t> memo;
int f(int a){return a<t?a:t+(a-t)%2;}
int mex(std::uint32_t s){ return __builtin_ctz(~s); }
I encode(int const* c){I j=0;for(int i=1;i<=r;++i)j+=p[i-1]*c[i];return j;}
I reduce_move(int* c,int h,int j){
  // delete row j; columns of height j merge into height j-1.
  int d[20]={};
  for(int i=1;i<j-1;i++)d[i]=f(c[i]);
  if(j>1)d[j-1]=f(c[j-1]+c[j]);
  for(int i=j;i<h;i++)d[i]=f(c[i+1]);
  return encode(d);
}
int lookup(I);
int rule(int* c){
    int h=r;
    while(h && c[h]==0)--h;
    if(!h)return m?1:0;
    int d[20]={};
    for(int i=1;i<=r;++i)d[i]=f(c[i]);
    I full=encode(d);
    std::uint32_t opts=0;
    for(int i=1;i<=h;++i){
      if(c[i]>0){
        I successor=full-p[i-1]*f(c[i])+p[i-1]*f(c[i]-1);
        auto g=lookup(successor);
        opts|=1u<<g;
      }
      auto g=lookup(reduce_move(c,h,i));
      opts|=1u<<g;
    }
    return mex(opts);
}
int lookup(I idx){
    auto &a=memo.at(idx);
    if(a>=0)return a;
    I j=idx;
    int c[20]={};
    for(int i=1;i<=r;++i){c[i]=j%b;j/=b;}
    return a=rule(c);
}
void print(int* c){for(int j=r;j>0;j--)std::cout<<c[j]<<" ";}
int main(int argc,char**argv){
    if(argc!=4&&argc!=5)return 2;
    symbolic=argc==5;
    r=atoi(argv[1]);t=atoi(argv[2]);m=atoi(argv[3]);b=t+2;B=t+3;
    if(r<=0||r>=15||t<1) return 2;
    I nn=1,nf=1;
    for(int i=0;i<r;++i){p[i]=nn;nn*=b;nf*=B;}
    if((symbolic?nn:nf)>65000000)throw std::runtime_error("requested grid too large");
    memo.assign(nn,-1);
    int top=0, top_c[20]={};
    if(symbolic) for(I x=0;x<nn;++x){
      I z=x;
      int c[20]={},h=0;
      bool exceptional=false;
      for(int i=1;i<=r;++i){c[i]=z%b;z/=b;if(c[i])h=i;exceptional|=c[i]==t;}
      int g=lookup(x);
      if(g>top){top=g;std::memcpy(top_c,c,sizeof(c));}
      if(h==0 || !exceptional)continue;
      std::uint32_t possible=0,forced=0;
      for(int i=1;i<=h;++i){
        int row=lookup(reduce_move(c,h,i));
        possible|=1u<<row;forced|=1u<<row;
        if(c[i]==0)continue;
        int c0=lookup(x-p[i-1]);
        int c1=c[i]==t?lookup(x+p[i-1]):c0;
        possible|=(1u<<c0)|(1u<<c1);
        if(c0==c1)forced|=1u<<c0;
      }
      std::uint32_t lower=(1u<<g)-1;
      if((possible>>g&1) || (forced&lower)!=lower){
        std::cout<<"SYMBOLIC FAIL r,t,m "<<r<<" "<<t<<" "<<m<<" for ";print(c);
        std::cout<<"; g="<<g<<" possible-mask="<<possible<<" forced-mask="<<forced<<'\n';
        return 1;
      }
    }
    else for(I x=0;x<nf;++x){
      int c[20]={},d[20]={};
      I z=x;
      bool exceptional=false;
      for(int i=1;i<=r;++i){c[i]=z%B;d[i]=f(c[i]);z/=B;exceptional|=c[i]>t+1;}
      int lhs=lookup(encode(d));
      int rhs=exceptional?rule(c):lhs;
      if(lhs!=rhs){std::cout<<"FAIL r,t,m "<<r<<" "<<t<<" "<<m<<" at counts (top index first) ";print(c);std::cout<<" got "<<lhs<< " vs "<<rhs<<'\n';return 1;}
      if(lhs>top){top=lhs;std::memcpy(top_c,c,sizeof(c));}
    }
    std::cout<<(symbolic?"SYMBOLIC ":"GRID ")<<"PASS r,t,m "<<r<<" "<<t<<" "<<m<<"; "<<nn<<" coarse / "<<nf<<" fine; max nimber "<<top<<"; witness rows "; for(int j=1;j<=r;++j){int u=0;for(int h=j;h<=r;++h)u+=top_c[h];if(u)std::cout<<u<<" ";}std::cout<<'\n';
}
