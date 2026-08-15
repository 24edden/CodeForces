import sys

toGet = "YOKOHAMA"

def do():
    s = 0
    nRows, nColumns = map(int, sys.stdin.readline().split())

    grid = [[False] * nColumns for r in range(nRows)] # y then x
    lg = {}

    for y in range(nRows):
        row = sys.stdin.readline()
        grid[y] = row

        # find roots of yokohama
        for x in range(nColumns):
            if row[x] == "Y":
                lg[(x, y)] = 1


    for tFI in range(1, 8):
        if len(lg) == 0:
            sys.stdout.write("0")
            return
    
        ng = {}
        toFind = toGet[tFI]

        for (x,y), freq in lg.items():
            # explore
            for (dx, dy) in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                if (x + dx < 0) or (x + dx >= nColumns):
                    continue

                if (y + dy < 0) or (y + dy >= nRows):
                    continue

                if toFind == grid[y + dy][x + dx]:
                    ng[(x + dx, y + dy)] = ng.get((x + dx, y + dy), 0) + freq

        lg = ng

    for freq in lg.values():
        s += freq

    sys.stdout.write(str(s))

do()