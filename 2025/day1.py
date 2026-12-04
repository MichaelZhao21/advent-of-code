import math

f = open('day1.in')
ss = [s for s in f.readlines() if s != ""]

# Part 1

total = 50
count = 0
for s in ss:
    pos = 1 if s[0] == 'R' else -1
    total += pos * int(s[1:])

    if total % 100 == 0:
        count += 1

print(count)

# Part 2

total = 50
count = 0
prev = total
for s in ss:
    if not s:
        continue
    pos = 1 if s[0] == 'R' else -1
    prev = total
    total += pos * int(s[1:])

    a = prev // 100
    b = total // 100
    count += abs(a - b)

    if total % 100 == 0 and prev % 100 != 0 and total < prev:
        count += 1
    if prev % 100 == 0 and total % 100 != 0 and total < prev:
        count -= 1

print(count)
