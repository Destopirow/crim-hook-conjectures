// Exact all-run-length parity reduction verification for CRIM.
#include <cstdint>
#include <cstring>
#include <cstdlib>
#include <vector>
#include <iostream>
#include <stdexcept>
using U=std::uint64_t;
int K,T,B,M;
U power[16];
std::vector<std::vector<signed char>> cache;
int clip(int d){return d<T?d:T+(d-T)%2;}
int lookup(U,int);
U enc(const int* u,int n){U v=0;for(int i=0;i<n;i++)v+=power[i]*(u[i]-1);return v;}
U remove1(const int* u,int n,int i){
 int v[16],p=0;
 if(i==0){for(int j=2;j<n;j++)v[p++]=u[j];}
 else if(i==n-1){for(int j=0;j<n-2;j++)v[p++]=u[j];}
 else{
  for(int j=0;j<i-1;j++)v[p++]=u[j];
  v[p++]=clip(u[i-1]+u[i+1]);
  for(int j=i+2;j<n;j++)v[p++]=u[j];
 }
 return enc(v,p);
}
void dec(U x,const int* u,int n,std::uint32_t& poss,std::uint32_t& stable){
    for(int i=0;i<n;++i){
      int c0=u[i]==1?lookup(remove1(u,n,i),n-2):lookup(x-power[i],n);
      int c1=u[i]==T?lookup(x+power[i],n):c0;
      poss|=(1u<<c0)|(1u<<c1);
      if(c0==c1)stable|=1u<<c0;
    }
}
int lookup(U x,int n){
    if(!n)return M;
    auto &g=cache[n/2][x];
    if(g>=0)return g;
    int u[16];
    U y=x;
    for(int i=0;i<n;++i){u[i]=1+y%B;y/=B;}
    std::uint32_t s=0;
    for(int i=0;i<n;++i){
      int h=u[i]==1?lookup(remove1(u,n,i),n-2):lookup(x-power[i],n);
      s|=1u<<h;
    }
    return g=__builtin_ctz(~s);
}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 K=atoi(argv[1]);T=atoi(argv[2]);M=atoi(argv[3]);
 if(K<1||K>6||T<2||T>12||M<0||M>1)return 2;
 B=T+1;
 power[0]=1;
 for(int i=1;i<=2*K;i++)power[i]=power[i-1]*B;
 if(power[2*K]>45000000)throw std::runtime_error("cap exceeded");
 cache.resize(K+1);
 for(int k=1;k<=K;k++)cache[k].assign(power[2*k],-1);
 int top=0;
 for(int k=1;k<=K;++k)for(U x=0;x<power[2*k];++x){
   U y=x;bool ex=false;
   int u[16],n=2*k;
   for(int i=0;i<n;++i){u[i]=1+y%B;y/=B;ex|=u[i]==T;}
   int g=lookup(x,n);
   if(g>top)top=g;
   if(!ex)continue;
   std::uint32_t p=0,s=0;
   dec(x,u,n,p,s);
   if((p>>g&1)||(s&((1u<<g)-1))!=((1u<<g)-1)){
     std::cout<<"FAIL "<<K<<' '<<T<<' '<<M<<" k="<<k<<" runs";
     for(int j=0;j<n;j++)std::cout<<' '<<u[j];
     std::cout<<"; g="<<g<<" possible="<<p<<" stable="<<s<<'\n';
     return 1;
   }
 }
 std::cout<<"PASS "<<K<<' '<<T<<' '<<M<<"; "<<power[2*K]<<" top grid; max="<<top<<'\n';
}
