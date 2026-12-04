import math

# Part 1

def sum_range(mn: int, mx: int) -> int:
    n = mx - mn + 1
    return (mn + mx) * (n / 2)

def count_range(top: int, bot: int, dig: int) -> int:
    if dig % 2 != 0:
        return 0
    
    div = 10 ** (dig / 2)
    ta = int(top // div)
    ba = int(bot // div)
    tan = int(str(ta) * 2)
    ban = int(str(ba) * 2)

    if ta == ba:
        if tan > top or ban < bot:
            return 0
        return tan

    r = sum_range(ba, ta)
    ra = r + (r * div)

    if ban < bot:
        ra -= ban
    if tan > top:
        ra -= tan

    return ra


def full_range(dig: int) -> int:
    mn = 10 ** (i - 1)
    mx = (10 ** i) - 1
    r = sum_range(mn, mx)
    return r + (r * div)


f = open('/home/mikey/code/advent-of-code/2025/day2.in')
ss = f.readline().split(",")
# ss = [s for s in f.readlines() if s != ""]

count = 0
for s in ss:
    sss = s.split("-")
    top = int(sss[1])
    bot = int(sss[0])

    top_dig = len(str(top))
    bot_dig = len(str(bot))

    if top_dig == bot_dig:
        count += count_range(top, bot, top_dig)
        continue

    for i in range(bot_dig, top_dig + 1):
        if i % 2 != 0:
            continue

        if i != top_dig and i != bot_dig:
            count += full_range(i)
            continue

        if i == bot_dig:
            count += count_range((10 ** i) - 1, bot, bot_dig)
        else:
            count += count_range(top, (10 ** (i - 1)), top_dig)

print(int(count))

# Part 2