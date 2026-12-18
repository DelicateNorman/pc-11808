// Second search. Keep only unordered sums with repetition, never differences.
#include <array>
#include <cassert>
#include <cstdio>

using Buckets = std::array<unsigned long long,14>;
using Counts = std::array<long long,15>;

int Q, C;
int row[14];
Counts totals;
unsigned long long mask;

// Two copies of each bucket let a right shift expose a cyclic window.
unsigned long long bit(int v) {
    unsigned long long b = 1ULL << (v % Q);
    return b | (b << Q);
}

void visit(int k, const Buckets &table) {
    totals[k]++;
    if (k == 14) return;
    int bucket[14], offset[14];
    unsigned long long reject = 0;
    for (int i=0; i<k; ++i) {
        bucket[i] = (i+k) % 14;
        offset[i] = row[i] + ((i+k)/14)*C;
        reject |= table[bucket[i]] >> (offset[i] % Q);
    }
    unsigned long long possible = mask & ~reject;
    int b = 2*k % 14, carry = (2*k/14)*C;
    while (possible) {
        int x = 63 - __builtin_clzll(possible);
        possible ^= 1ULL << x;
        auto self = bit(2*x + carry);
        if (table[b] & self) continue;
        row[k] = x;
        Buckets next = table;
        next[b] |= self;
        for (int i=0; i<k; ++i)
            next[bucket[i]] |= bit(x + offset[i]);
        visit(k+1, next);
    }
}

int main() {
    for (Q=15; Q<=19; Q++) {
        for (C=1; C<=2; C++) {
            if (C==2 && Q%2) continue;
            mask = (1ULL << Q)-1;
            totals.fill(0);
            Buckets start{};
            start[0] = start[1] = start[2] = bit(0);
            row[0] = row[1] = 0;
            visit(2,start);
            std::printf("q=%d c=%d lengths 2..14:",Q,C);
            for (int j=2; j<=14; ++j) std::printf(" %lld",totals[j]);
            std::puts("");
            std::fflush(stdout);
            assert(totals[14]==0);
        }
    }
}
