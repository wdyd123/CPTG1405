# Focus problem 2
#
# Find and display the two mysterious multiplication solutions.


def decoded_multiplications():
    # Enter your code here.
    str_list = []
    total = 0
    for s in str_list:
        idx = len(s) - 1 - col
        if idx >= 0:
            char = s[idx]
            if char.isdigit():
                total += int(char)
    return total


res = []
for A in range(425, 426):
    for B in range(23, 24):
        b0 = B % 10
        b1 = B // 10

        part1 = A * b0
        part2 = A * b1
        total = A * B

        if not (1000 <= part1 <= 9999):
            continue
        if not (100 <= part2 <= 999):
            continue

        line1 = str(A)
        line2 = str(B)
        line3 = str(part1)
        line4 = str(part2) + '0'
        line5 = str(total)
        lines = [line1, line2, line3, line4, line5]

        def get_col_sum(str_list, col):
            t = 0
            for s in str_list:
                idx = len(s) - 1 - col
                if idx >= 0:
                    c = s[idx]
                    if c.isdigit():
                        t += int(c)
            return t

        s0 = get_col_sum(lines, 0)
        s1 = get_col_sum(lines, 1)
        s2 = get_col_sum(lines, 2)
        s3 = get_col_sum(lines, 3)

        if s0 == s1 == s2 == s3:
            res.append((A, B, s0))

res.sort()

for i, (a, b, s) in enumerate(res):
    if i > 0:
        print()
    print(f"A solution with all columns adding up to {s}:")
    print(f"{a:>6}")
    print(f"x {b:>4}")
    print("------")
    p1 = a * (b % 10)
    p2 = a * (b // 10)
    print(f"{p1:>6}")
    print(f"{p2:>6}")
    print("------")
    print(f"{a*b:>6}")

decoded_multiplications()