def solve_ijones():
    import sys
    sys.setrecursionlimit(1000000)

    with open("ijones.in") as f:
        W, H = map(int, f.readline().split())
        grid = [list(f.readline().strip()) for _ in range(H)]


    print("W =", W, "H =", H)
    print("Grid:", grid)
    # grid = [['a', 'a', 'a'], ['c', 'a', 'b'], ['d', 'e', 'f']]
    # W = 3
    # H = 3
    from collections import defaultdict

    dp = [[0] * W for _ in range(H)]
    letter_positions = defaultdict(lambda: [[] for _ in range(W)])

    for i in range(H):
        for j in range(W):
            letter_positions[grid[i][j]][j].append(i)

    for i in range(H):
        dp[i][0] = 1

    # Динаміка
    print(dp)
    for j in range(W - 1):
        for i in range(H):
            print(dp)
            if dp[i][j]:
                dp[i][j + 1] += dp[i][j]

        used = defaultdict(set)
        for i in range(H):
            if dp[i][j]:
                letter = grid[i][j]
                for ni in letter_positions[letter][j + 1]:
                    if ni not in used[(letter, j + 1)]:
                        dp[ni][j + 1] += dp[i][j]
                        used[(letter, j + 1)].add(ni)

    result = sum(dp[i][W - 1] for i in range(H))

    with open("ijones.out", "w") as f:
        f.write(str(result) + "\n")


if __name__ == "__main__":
    solve_ijones()