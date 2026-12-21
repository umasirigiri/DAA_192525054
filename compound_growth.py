"""CSA06 Assignment 1: compare ways of computing g^n and count multiplications."""


def brute_force(g, n):
    result, count = 1.0, 0
    for _ in range(n):
        result *= g
        count += 1
    return result, count


def divide_and_conquer(g, n):
    if n == 1:
        return g, 0
    left, a = divide_and_conquer(g, n // 2)
    right, b = divide_and_conquer(g, n - n // 2)
    return left * right, a + b + 1


def fast_power(g, n):
    result, count = 1.0, 0
    while n > 0:
        if n % 2 == 1:
            result *= g
            count += 1
        n //= 2
        if n > 0:
            g *= g
            count += 1
    return result, count


def build_table(g, limit=600):
    table = [1.0, g]
    for _ in range(2, limit + 1):
        table.append(table[-1] * g)
    return table


if __name__ == "__main__":
    g = 1.005
    print("Multiplications needed (values above about n = 142,000 overflow to inf)")
    print(f"{'n':>9} {'brute':>9} {'divide':>9} {'fast':>5}")
    for n in (10, 1000, 100000, 1000000):
        counts = [f(g, n)[1] for f in (brute_force, divide_and_conquer, fast_power)]
        print(f"{n:>9} {counts[0]:>9} {counts[1]:>9} {counts[2]:>5}")

    table = build_table(g)
    print(f"Deposit of 1000 after 600 periods: {1000 * table[600]:.2f}")
