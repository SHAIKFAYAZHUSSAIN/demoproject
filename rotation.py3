
import sys

CYCLES = [
    [1, 11, 45, 32],
    [9, 44, 33, 13],
    [14, 17, 35, 47],
    [16, 27, 29, 37],
    [36, 0, 15, 38],
    [2, 0, 40, 0],
    [3, 0, 20, 0],
    [4, 21, 4, 21],
    [12, 48, 12, 48],
    [41, 0, 50, 0],
    [43, 0, 43, 0],
    [8, 0, 8, 0],
    [46, 0, 46, 0],
    [19, 42, 0, 0],
    [22, 30, 0, 0],
    [23, 39, 0, 0],
    [5, 5, 5, 5],
    [7, 7, 7, 7],
    [18, 18, 18, 18],
    [28, 28, 28, 28],
    [31, 31, 31, 31],
    [34, 34, 34, 34],
    [49, 49, 49, 49],
    [6, 0, 0, 0],
    [10, 0, 0, 0],
    [24, 0, 0, 0],
    [25, 0, 0, 0],
    [26, 0, 0, 0]
]

# Build rotation lookup tables
rot = [[0] * 51 for _ in range(4)]

for cycle in CYCLES:
    for pos in range(4):
        shape = cycle[pos]

        if shape != 0:
            for turn in range(4):
                rot[turn][shape] = cycle[(pos + turn) % 4]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))

    if len(data) < 3:
        print(-1)
        return

    R = data[0]
    C = data[1]

    if not (1 <= R <= 20 and 1 <= C <= 30):
        print(-1)
        return

    expected = 2 + R * C + 1

    if len(data) != expected:
        print(-1)
        return

    matrix = data[2:2 + R * C]
    K = data[-1]

    # Validate rotation number
    if not (1 <= K <= 50):
        print(-1)
        return

    # Validate shape numbers and duplicates
    seen = set()

    for value in matrix:
        if value < 1 or value > 50 or value in seen:
            print(-1)
            return

        seen.add(value)

    # Find the required rotation
    turns = (K - 1) % 4

    # Calculate the sum
    answer = sum(rot[turns][value] for value in matrix)

    print(answer)


if __name__ == "__main__":
    main()
