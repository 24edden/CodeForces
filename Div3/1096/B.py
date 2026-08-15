# Should be if the # of left brackets and # of right brackets are equal
import sys

t = int(sys.stdin.readline())

for i in range(t):
    _ = sys.stdin.readline()
    seq = sys.stdin.readline()

    lC, rC = 0, 0

    for c in seq:
        if c == "(":
            lC += 1
        elif c == ")": # just in case of space
            rC += 1

    if lC == rC:
        sys.stdout.write("YES\n")
    else:
        sys.stdout.write("NO\n")

