// C port of fast-2.py

#include <assert.h>
#include <limits.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

static char *seed;
static size_t seed_len;
static long long start;
static long long length;

#define BUFFER_LEN 65536

static char buffer[BUFFER_LEN];
static char buffer_reversed[BUFFER_LEN];

static void prepare() {
    seed_len = strlen(seed);
    size_t pos = seed_len < BUFFER_LEN ? seed_len : BUFFER_LEN;
    memcpy(buffer, seed, pos);
    for (size_t n = 1; pos < BUFFER_LEN; ++n) {
        char *p = buffer + n - 1 + n;
        size_t m = n < BUFFER_LEN - pos ? n : BUFFER_LEN - pos;
        while (m --> 0) buffer[pos++] = *--p;
    }
    for (size_t i = 0; i < BUFFER_LEN; ++i) {
        buffer_reversed[i] = buffer[BUFFER_LEN - 1 - i];
    }
}

static long long t(long long i) {
    return i*(i + 1) / 2;
}

static long long u(long long i) {
    long double res = (sqrtl(1 + 8*(long double)i) - 1)/2;
    assert(res < LLONG_MAX);
    return res;
}

static void backward(long long begin, long long end);

static void forward(long long begin, long long end) {
    if (end <= BUFFER_LEN) {
        size_t n = fwrite(buffer + begin, 1, end - begin, stdout);
        assert(n == end - begin);
        return;
    }
    if (begin < BUFFER_LEN) {
        forward(begin, BUFFER_LEN);
        forward(BUFFER_LEN, end);
        return;
    }
    long long n = u(begin - seed_len);
    long long i = seed_len + t(n);
    long long j = i + n + 1;
    while (end > j) {
        backward(n, n + (j - begin));
        begin = j;
        n += 1;
        i += n;
        j += n + 1;
    }
    backward(n + (j - end), n + (j - begin));
}

static void backward(long long begin, long long end) {
    if (end <= BUFFER_LEN) {
        size_t n = fwrite(buffer_reversed + (BUFFER_LEN - end), 1, end - begin, stdout);
        assert(n == end - begin);
        return;
    }
    if (begin < BUFFER_LEN) {
        backward(BUFFER_LEN, end);
        backward(begin, BUFFER_LEN);
        return;
    }
    long long n = u(end - 1 - seed_len);
    long long i = seed_len + t(n);
    long long j = i + n + 1;
    while (i > begin) {
        forward(n + (j - end), n + (j - i));
        end = i;
        j -= n + 1;
        i -= n;
        n -= 1;
    }
    forward(n + (j - end), n + (j - begin));
}

void solve_case(long long start, long long length) {
    forward(start - 1, start - 1 + length);
    putchar('\n');
}

int main() {
    if (scanf(
            "Seed: %ms\n"
            "Password start: %lld\n"
            "Password length: %lld\n",
            &seed, &start, &length) != 3) {
        return 1;
    }

    prepare();
    solve_case(start, length);
    solve_case(start + 100000000000000LL, length);
}
