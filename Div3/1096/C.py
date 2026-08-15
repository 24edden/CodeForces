# (1, 6), (2, 3) - these are the only factor pairs, so we just gotta keep 2 away from 3 - 6 is unsaveable :(
# if we shove all the 6s at the start or end, then we can kinda ignore them - also minimises the subarrays they're in
# (if the 6s are in the middle then they participate in more subarrays)

import sys

t = int(sys.stdin.readline())

for _ in range(t):
    n = int(sys.stdin.readline())
    seq = map(int, sys.stdin.readline().split())

    aBin = [] # shit that isn't divisible by 2, 3, or 6
    fFreq = {
        2:[],
        3:[],
        6:[]
    } 

    for num in seq:
        safe = True

        for f in (6, 3, 2): # desc order so we can break
            if num % f == 0:
                fFreq[f].append(str(num))
                safe = False
                break
        if safe:
            aBin.append(str(num))

    
    tW = ""
    tW += " ".join(fFreq[6]) + " "
    tW += " ".join(fFreq[2]) + " "

    tW += " ".join(aBin) + " "

    tW += " ".join(fFreq[3]) + " "

    sys.stdout.write(tW.strip() + "\n")