// Emit all capacity-feasible ordered lists of pairs, modulo some symmetries.
#include <cstdio>

namespace {
int q, pair_at[7][2];
unsigned universe, used;
long long counts[8];

// Masks record ordered label differences of multiplicity >= 1 and >= 2.
struct State {
    unsigned once[7]{}, twice[7]{};
    bool insert(int h, int x) {
        unsigned b = 1u << ((x+q)%q);
        if (twice[h] & b) return false;
        twice[h] |= once[h] & b;
        once[h] |= b;
        return true;
    }
};

void extend(int k, State s) {
    ++counts[k];
    if (k == 7) {
        std::printf("%d", q);
        for (auto &row : pair_at)
            std::printf(" %d %d",row[0],row[1]);
        std::puts("");
        return;
    }

    unsigned free = universe;
    for (int i=0; i<k; ++i) for (int t : pair_at[i]) {
        unsigned full = s.twice[k-i];
        free &= ~((full<<t) | (full>>(q-t)));
    }
    for (int r=2; 2*r<q; ++r) {
        if (used & (1u<<r)) continue;
        if (k == 1 && r > (q-1)/2-5) break;
        if (k > 1 && r <= (pair_at[1][1]+q-pair_at[1][0])%q) continue;

        used |= 1u<<r;
        unsigned choices = free & ((free>>r) | (free<<(q-r)));
        for (; choices; choices &= choices-1) {
            int x = __builtin_ctz(choices);
            if (k == 1 && x > (1-x-r+2*q)%q) continue;
            pair_at[k][0] = x;
            pair_at[k][1] = (x+r)%q;
            State u = s;
            bool ok = true;
            for (int i=0; i<k && ok; ++i)
                for (int b : pair_at[i]) for (int c : pair_at[k])
                    if (!u.insert(k-i,c-b) || !u.insert(7-k+i,b-c)) ok = false;
            if (ok) extend(k+1,u);
        }
        used ^= 1u<<r;
    }
}
}

int main() {
    for (q=15; q<=19; ++q) {
        universe=(1u<<q)-1;
        used=2;
        pair_at[0][0]=0;
        pair_at[0][1]=1;
        for (auto &t : counts) t=0;
        extend(1,State{});
        std::fprintf(stderr,"q=%d:",q);
        for (int k=1; k<=7; ++k) std::fprintf(stderr," %lld",counts[k]);
        std::fprintf(stderr,"\n");
    }
}
