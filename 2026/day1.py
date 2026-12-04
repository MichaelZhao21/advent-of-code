import math
from collections import *

f = open('day1.in')
ss = [s.strip() for s in f.readlines() if s.strip() != ""]
ssn = [int(s) for s in ss]

# part 1
c = Counter(ssn).most_common(3)
s = math.prod([a[0] for a in c])
print(s)

# part 2
c = Counter(ssn).most_common()[:-4:-1]
s = math.prod([a[0] for a in c])
print(s)

