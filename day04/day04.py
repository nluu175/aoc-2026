
def min_period(s):
    n = len(s)
    for p in range(1, n + 1):
        ok = True
        
        # we check the instruciton to see if that we can succesfully construct our string (aka. instruction can repeat and make the string).
        # the instruction doesn't have to be specific. we only care about the length of it.
        for k in range(p):
            seen = None
            
            for i in range(k, n, p):
                c = s[i]
                if c == '?':
                    continue
                if seen is None:
                    seen = c
                elif c != seen:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return p
    return 1 # n = 0, aka empty line

def main():
    with open("input.txt", "r") as f:
        strings = [x for x in f.read().split()]

        print(strings)
        print(len(strings))
        print(sum(min_period(l) for l in strings))
        print(len("".join(strings)))
        print(min_period("".join(strings)))

main()