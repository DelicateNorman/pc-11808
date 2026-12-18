// Exhaust normalized prefixes in index order. No symmetry pruning after y[1].
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

namespace {
using Mask = std::uint32_t;
constexpr int d = 14;

struct Search {
    int q, c;
    Mask all, twice[20]{};
    Mask used[d]{};              // for ordered index difference h, bits are gap labels
    int y[d]{};
    std::uint64_t visits[d+1]{};

    Search(int modulus, int carry) : q(modulus), c(carry), all((1u << q) - 1) {
        for (int x = 0; x < q; x++) twice[2*x % q] |= 1u << x;
        used[1] = 1;             // y[1] = y[0] = 0
        used[d-1] = 1u << (q-c);
    }

    void extend(int k) {
        ++visits[k];
        if (k == d) {
            for (int x : y) std::printf("%d ", x);
            std::puts("unexpected witness");
            std::exit(1);
        }

        Mask forbidden = 0;
        for (int i = 0; i < k; ++i) {
            // y[k]-y[i] cannot be an old label for displacement k-i.
            Mask bits = used[k-i];
            forbidden |= (bits << y[i]) | (bits >> (q-y[i]));
        }
        // A new forward gap can also meet a new reverse gap (including itself).
        for (int i = 0; 2*i <= 2*k-d; ++i) {
            int j = 2*k-d-i;
            forbidden |= twice[(y[i]+y[j]+q-c) % q];
        }
        for (Mask choices = all & ~forbidden; choices; choices &= choices-1) {
            int x = __builtin_ctz(choices);
            y[k] = x;
            Mask saved[d];
            std::copy(used, used+d, saved);
            for (int i = 0; i < k; i++) {
                used[k-i] |= 1u << ((x-y[i]+q) % q);
                used[d-k+i] |= 1u << ((y[i]-x+2*q-c) % q);
            }
            extend(k+1);
            std::copy(saved, saved+d, used);
        }
    }
    void run() {
        extend(2);
        std::printf("q=%d c=%d lengths 2..14:", q, c);
        for (int k=2; k<=d; ++k)
            std::printf(" %llu", static_cast<unsigned long long>(visits[k]));
        std::puts("");
        std::fflush(stdout);
    }
};
}

int main() {
    for (int q=15; q<=19; ++q)
        for (int c=1; c<=1+(q%2==0); ++c) Search(q,c).run();
}
