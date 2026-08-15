# Key: if they're both odd, you can't do it
import sys

t = int(sys.stdin.readline())

for i in range(t):
    x, y = map(int, sys.stdin.readline().split())
    if (x % 2 == 1) and (y % 2 == 1):
        sys.stdout.write("NO\n")
    else:
        sys.stdout.write("YES\n")