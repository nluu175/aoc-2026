# day04

```md
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
```

we can call ? a free slot since it can be whatever.

what can we observe from here?

- if you give the printer `p` instructions, position `i` of the barcode is always printed by instructions `i mod p`.
- so from this, `p` works when all known characters at positions `k, k + p, k + 2p, ...` (for every `0<=k<=p` and `k` is an int) are the same color.

- ? is a free slot so it can be any color.

we can try brute forcing this by trying different p starting from 1 up to len of the string. the first one that works will be the minimum number of instructions.

part2 is a bigger problem of part1, but we can reuse the same algorithm. didn't take long to run on the given input.
