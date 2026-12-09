import math

def part1() -> str:
    seed = "rvjqnghc"
    password_start = 1239  # 1-indexed
    password_length = 16
    start_idx = password_start - 1

    s = seed
    i = 0
    while len(s) < start_idx + password_length:
        length = i + 1
        s += s[i : i + length][::-1]
        i += 1

    return s[start_idx : start_idx + password_length]

def part2() -> str:
    def char_at(idx: int, seed: str) -> str:
        n = len(seed)
        while idx >= n:
            d = idx - n
            i = (math.isqrt(1 + 8 * d) - 1) // 2
            block_start = n + i * (i + 1) // 2
            offset = idx - block_start
            idx = 2 * i - offset
        return seed[idx]


    seed = "rvjqnghc"
    password_start = 1239 + 100000000000000
    password_length = 16
    start_idx = password_start - 1

    return "".join(char_at(start_idx + k, seed) for k in range(password_length))

if __name__ == "__main__":
    print(part1())
    print(part2())

    