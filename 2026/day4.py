import math
from collections import *

f = open('day4.in')
ss = [s.strip() for s in f.readlines() if s.strip() != ""]

# Calc barcode length
def gc(s):
    # loop thru arr combos
    for n in range(len(s)-1):
        arr = ['' for i in range(len(s))]
        nl = n + 1
        # loop thru word
        good = True
        for i,c in enumerate(s):
            if c == '?':
                continue
            if arr[i % nl] != c:
                if arr[i % nl] != '':
                    good = False
                    break
                else:
                    arr[i % nl] = c
        if good:
            return nl

    return len(s)


# Part 1
t = 0
for s in ss:
    t += gc(s)
print(t)

# Part 2
long = ''.join(ss)
print(gc(long))

