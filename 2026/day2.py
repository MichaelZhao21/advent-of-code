import math
from collections import *

f = open('day2.in')
ss = list(f.readline())

# Part 1
l = list('roygbv')
sc = [l.index(s) for s in ss if s != '\n']
t = 0
c = 0

for s in sc:
    if s <= c:
        t += 1
    c = s

print(t * len(l) + c)

# Part 2
# Assume input has all letters (roygbv)
print(len(sc) * len(l) - 5)
