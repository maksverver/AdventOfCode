#include <vector>
#include <iostream>

bool CheckPeriod(const std::vector<std::pair<size_t, char>> &letters, size_t p) {
    std::vector<char> chars(p, '?');
    for (auto [i, ch] : letters) {
        size_t j = i % p;
        if (chars[j] == ch) continue;
        if (chars[j] != '?') return false;
        chars[j] = ch;
    }
    return true;
}

size_t CalcPeriod(const std::string &s) {
    std::vector<std::pair<size_t, char>> letters;
    for (size_t i = 0; i < s.size(); ++i) {
        if (s[i] != '?') letters.push_back({i, s[i]});
    }
    for (size_t period = 1; period < s.size(); ++period) {
        if (CheckPeriod(letters, period)) return period;
    }
    return s.size();
}

int main() {
    size_t answer1 = 0;
    std::string combined;
    std::string line;
    while (std::cin >> line) {
        combined += line;
        size_t p = CalcPeriod(line);
        //std::cerr << p << '\n';
        answer1 += p;
    }
    std::cout << answer1 << std::endl;
    size_t answer2 = CalcPeriod(combined);
    std::cout << answer2 << std::endl;
}
