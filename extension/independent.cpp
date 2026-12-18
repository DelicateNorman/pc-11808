// Independent enumeration: reversed digit order, unordered pairs and
// multiplicity counters on just three of the six nonzero index differences.
#include <algorithm>
#include <cstdio>
#include <numeric>

namespace {
constexpr int order[] = {0,1,4,2,6,3,5};
int n, a[7][2], selected[10], freq[3][20];
unsigned long long total[8];

int mod(int x) { return x + (x<0 ? n : 0); }

// Signed representatives of the displacement between two rows.
int orient(int i, int j) {
    int k=(i+7-j)%7;
    return k<=3 ? k : k-7;
}

void go(int k,int floor) {
    ++total[k];
    if (k == 7) {
        std::printf("%d",n);
        for (auto &p:a) std::printf(" %d %d",p[0],p[1]);
        std::puts("");
        return;
    }
    const int i=order[k];
    int allowed[20],len=0;
    // Test each residue against the old table before pairing.
    for (int x=n-1;x>=0;--x) {
        bool ok=true;
        for (int l=0;l<k && ok;++l) {
            int j=order[l], h=orient(i,j);
            for (int y:a[j])
                if (freq[std::abs(h)-1][mod(h>0 ? x-y : y-x)]==2) ok=false;
        }
        if (ok) allowed[len++]=x;
    }
    for (int l=0;l<len;++l) for (int m=0;m<l;++m) {
        int x=allowed[l], y=allowed[m], gap=y-x;
        int dist=std::min(gap,n-gap);
        if (2*dist==n || dist<=floor || selected[dist]) continue;
        if (gap!=dist) std::swap(x,y);
        if (k==1) {
            // The first free pair has smallest remaining distance.
            if ((n-1)/2-dist<5) continue;
            if (x>(1-y+n)%n) continue;
        }
        a[i][0]=x;
        a[i][1]=y;
        int *changed[24],size=0;
        bool good=true;
        for (int b=0;b<k && good;++b) {
            int j=order[b], h=orient(i,j);
            for (int s:a[i]) for (int t:a[j]) {
                int *p=&freq[std::abs(h)-1][mod(h>0 ? s-t : t-s)];
                changed[size++]=p;
                if (++*p>2) good=false;
            }
        }
        if (good) {
            selected[dist]=1;
            go(k+1,k==1 ? dist : floor);
            selected[dist]=0;
        }
        for (int b=0;b<size;++b) --*changed[b];
    }
}
}

int main() {
    for (n=15;n<=19;++n) {
        for (auto &v:total) v=0;
        a[0][0]=0;
        a[0][1]=1;
        go(1,1);
        std::fprintf(stderr,"q=%d:",n);
        for(int k=1;k<=7;k++) std::fprintf(stderr," %llu",total[k]);
        std::fprintf(stderr,"\n");
    }
}
