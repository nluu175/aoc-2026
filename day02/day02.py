from collections import Counter

# every program is always a multiple times repeatition of this following pattern
PATTERN = "roygbv"
          #123456

def part1(program):
    # distance from current color index "c" to target index "t" is
    # ((t - c - 1) mod 6) + 1 

    pos = 0  # start on red
    total = 0
    for ch in program:
        t = PATTERN.index(ch)
        total += (t - pos - 1) % 6 + 1
        pos = t
        
    print(total)
    
def part2(program):
    # given a char, there is already a set optimal order of selection to pick
    # let's say we are at o, the optimal order is o > r > v > b > g > y
    # we count those options, then try to greedily exhaust the optimal picks in order.
    
    counts = Counter(program)
    pos = 0  # start on red
    total = 0
    for _ in range(sum(counts.values())):
        # try distance 6 first, then 5, 4, ... 1
        for d in range(6, 0, -1):
            target = (pos + d) % 6
            color = PATTERN[target]
            if counts[color] > 0:
                counts[color] -= 1
                total += d
                pos = target
                break
    print(total)

def main():

    with open("input.txt", "r") as f:
        program = f.readline().strip()
        
        part1(program)
        part2(program)    
main()