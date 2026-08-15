def countSubarraysDiv6(A):
    c = 0

    for i in range(len(A)):
        p = 1

        for j in range(i, len(A)):
            p *= A[j]

            if p % 6 == 0:
                c += len(A) - j
                break

    return c

def cSFromString(S):
    return countSubarraysDiv6(list(map(int, S.split())))

import sys

inp = sys.stdin.read().split("\n")

for line in inp:
    print(cSFromString(line))