# Independent answers for tasks 3 and 5.
from fractions import Fraction
from itertools import permutations, product
print("T3", Fraction(sum(1 for d in product(range(1, 7), repeat=5) if sum(d) == 17 and len(set(d)) >= 3), 6**5))
N = ["Asha", "Bilal", "Chitra", "Dev", "Esha", "Farhan"]; sol = []
for p in permutations(range(1, 7)):
    a, b, c, d, e, f = p
    if a < b and d == c + 1 and b < e and e not in (1, 6) and f - a == 2 and d > b and c != 4 and e < c:
        sol.append([n for _, n in sorted(zip(p, N))])
print("T5", len(sol), sol[:6])
