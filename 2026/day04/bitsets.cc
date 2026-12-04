#include <bitset>
#include <iostream>
#include <string>
#include <vector>

template<size_t S> size_t SolveImpl(const std::string &s) {
    std::bitset<S> letter_masks[6];
    for (int i = 0; i < 6; ++i) {
        for (size_t j = 0; j < s.size(); ++j) {
            letter_masks[i][j] = (s[j] == "roygbv"[i]);
        }
    }

    std::bitset<S> all_masks;
    for (const auto &m : letter_masks) all_masks |= m;

    std::bitset<S> other_masks[6];
    for (int i = 0; i < 6; ++i) other_masks[i] = all_masks ^ letter_masks[i];

    // possible[x] = 0 if there is a pair of different letters where the
    // difference between the indices is exactly x (which means that the
    // period cannot be x or a multiple of x), possible[x] = 1 if there
    // is no such pair, and possible[x] = -1 if it has not been computed yet.
    std::vector<signed char> possible(s.size() + 1, -1);

    // Check each period p
    for (size_t p = 1; p < s.size(); ++p) {
        // Check all multiples q of p
        for (size_t q = p; q < s.size(); q += p) {
            if (possible[q] == 0) goto next_p;
            if (possible[q] == 1) continue;
            // Compute possible[q] on demand
            for (int i = 0; i < 6; ++i) {
                if ((other_masks[i] & (letter_masks[i] << q)).any()) {
                    possible[q] = 0;
                    goto next_p;
                }
            }
            possible[q] = 1;
        }
        return p;
    next_p: continue;
    }
    return s.size();
}

template<size_t S = 64> size_t Solve(const std::string &s) {
    if (s.size() <= S) return SolveImpl<S>(s);
    if constexpr (S < (1 << 24)) return Solve<2*S>(s);
    std::cerr << "Unsupported string size " << s.size() << std::endl;
    std::abort();
}

int main() {
    size_t answer1 = 0;
    std::string s, t;
    while (std::cin >> s) {
        //std::cerr << s << ' ' << Solve(s) << '\n';
        answer1 += Solve(s);
        t += s;
    }
    std::cout << answer1 << std::endl;

    size_t answer2 = Solve(t);
    std::cout << answer2 << std::endl;
}
