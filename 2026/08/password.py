from functools import cache


def main():
    with open("params.txt") as f:
        seed = next(f).strip().split(": ")[-1]
        pword_start = int(next(f).strip().split(": ")[-1])
        pword_length = int(next(f).strip().split(": ")[-1])

    def password_char(n):
        if n <= 0:
            raise ValueError(n)
        if 1 <= n <= len(seed):
            return seed[n - 1]
        n -= len(seed)
        k = int(0.5 + (2 * n - 0.25)**0.5)
        return password_char(k + k * (k + 1) // 2 - n)

    print("".join(password_char(n) for n in range(pword_start, pword_start + pword_length)))
    pword_start += 100000000000000
    print("".join(password_char(n) for n in range(pword_start, pword_start + pword_length)))


if __name__ == "__main__":
    main()
