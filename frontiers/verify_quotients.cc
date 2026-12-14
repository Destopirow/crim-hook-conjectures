// Independent bottom-up checker for two CRIM parity projections.
// Invocation: verify_quotients rows|runs bound threshold misere(0|1).
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using word=uint32_t;
using index=uint64_t;
int T,K,terminal,base;
std::array<index,20> p;
bool runs;
std::vector<std::vector<uint8_t>> value;
int clip(int c){return c<T?c:T+((c-T)&1);}
int mex(word s){if(~s==0)throw std::logic_error("mex outside mask");return __builtin_ctz(~s);}
word flag(int x){if(x<0||x>31)throw std::logic_error("illegal nimber");return 1u<<x;}

// Compute row options directly by removing one positional digit.
// Digits enumerate heights from smallest to largest.
index row_delete(index x,int j){
    if(j==0)return x/base;
    auto unit=p[j-1];
    int a=(x/unit)%base,b=(x/(unit*base))%base;
    return x%unit+index(clip(a+b))*unit+(x/(unit*base*base))*(unit*base);
}

// Edge trim or merge after a singleton bit run disappears.
index remove_run(index x,int n,int i){
    if(i==0)return x/(base*base);
    if(i==n-1)return x%p[n-2];
    auto u=p[i-1];
    int a=(x/u)%base+1,b=(x/(u*base*base))%base+1;
    return x%u+index(clip(a+b)-1)*u+(x/(u*base*base*base))*(u*base);
}

int main(int argc,char **argv){
    if(argc!=5)return 2;
    std::string mode=argv[1];
    if(mode!="rows"&&mode!="runs")return 2;
    runs=mode=="runs";
    K=atoi(argv[2]);T=atoi(argv[3]);terminal=atoi(argv[4]);
    if(K<=0||K>9||(runs&&K>5)||T<2||T>8||terminal<0||terminal>1)return 2;
    base=T+(runs?1:2);
    int n=runs?2*K:K;
    p[0]=1;
    for(int i=1;i<=n;++i)p[i]=p[i-1]*base;
    if(p[n]>50000000)throw std::logic_error("resource bound");
    value.resize(runs?K+1:1);
    unsigned top=0;
    index grand=0;
    for(int part=runs?1:0;part<=(runs?K:0);++part){
        int dim=runs?2*part:n;
        value[part].resize(p[dim]);
        auto &v=value[part];
        auto get=[&](index j){return int(v.at(j));};
        auto get_trim=[&](index j){return part==1?terminal:int(value[part-1].at(j));};
        auto heights=[&](index x){int h=0;for(;x;x/=base)++h;return h;};
        for(index x=0;x<p[dim];++x){
            word opts=0;
            if(!runs&&!x){v[0]=terminal; continue;}
            int h=runs?dim:heights(x);
            for(int j=0;j<h;++j){
                int d=(x/p[j])%base;
                if(runs) opts|=flag(d?get(x-p[j]):get_trim(remove_run(x,dim,j)));
                else{
                    opts|=flag(get(row_delete(x,j)));
                    if(d)opts|=flag(get(x-p[j]));
                }
            }
            v[x]=mex(opts);
            if(v[x]>top)top=v[x];
        }
        for(index x=0;x<p[dim];++x){
            if(!runs&&!x)continue;
            int h=runs?dim:heights(x);
            word stable=0, possible=0;
            unsigned g=v[x];
            for(int j=0;j<h;++j){
                int d=(x/p[j])%base;
                if(!runs) stable|=flag(get(row_delete(x,j)));
                if(!runs&&!d)continue;
                int a=d?get(x-p[j]):get_trim(remove_run(x,dim,j));
                const int shifted=d+(runs?1:0);
                int b=shifted==T?get(x+p[j]):a;
                possible|=flag(a)|flag(b);
                if(a==b)stable|=flag(a);
            }
            possible|=stable;
            if ((possible&flag(g)) || (stable&(flag(g)-1))!=(flag(g)-1)){
                std::cerr<<"FAIL at grid index "<<x<<", block "<<part<<"\n";
                return 1;
            }
        }
        grand+=p[dim];
    }
    std::cout<<"PASS "<<mode<<" bound="<<K<<" cutoff="<<T<<" terminal="<<terminal
             <<" states="<<grand<<" max="<<top<<"\n";
}
