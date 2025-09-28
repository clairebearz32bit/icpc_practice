"""
PSEUDOCODE:
a = ICPC
a_1 = I
a_2 = C
a_3 = P
a_4 = C

n = 4
res = 0

for i in range(1, n+1):
    for j in range(i, n+1):
        cond = 1 if a[j-1] is not the same as a[i-1], else 0
        res += (j-1)**2 * [cond]

i = 1: ((1-1)^2*[0]) + ((2-1)^2*[1]) + ((3-1)^2*[1]) + ((4-1)^2*[1]) +
i = 2: ((2-2)^2*[0]) + ((3-2)^2*[1]) + ((4-2)^2*[0]) +
i = 3: ((3-3)^2*[0]) + ((4-3)^2*[1])
i = 4:

"""

import math

def calculate(a):
    n = len(a)
    res = 0

    for i in range(1, n+1):
        for j in range(i, n+1):
            res += (j-i)**2 if a[i-1] != a[j-1] else 0

    return res % ((10 ** 9) + 7)

def calculate_optimzied(a):
    n = len(a)
    res = 0

    values = dict()

    for i in range(1, n+1):
        values[a[i]]

    return res % ((10 ** 9) + 7)

if __name__ == '__main__':
    print(calculate_optimzied("ICPC"))
