# Day02

it was quite confusing at first but the question can be simply understood as follow:

- we're given a fixed pattern or order of **roygbv**. we can denote this as "123456"
- a program, for example `obbvb`, is an instruction on how to move. we always move to the right.
- we always on the repetition of the pattern. in other words, the pattern **roygbv** always repeats until we finish the program.

## part 1

- this is simple. just move, calculate the steps with `(t - c - 1) mod 6) + 1` for `c` is the current color from the string and `t` is the target color from the program.
- the basic idea is that `(t - c) mod 6` counts how many steps forward it is from color c to color t on the **roygbv** cycle. There's one problem: when `t == c` (same color), that gives 0, but the puzzle says the robot must go to the next one, which is 6.
- subtracting 1 first shifts the range so the same-color case lands at -1 mod 6 = 5, and adding 1 back makes it 6. rvery other case comes out unchanged.

## part 2

- this is a greedy problem aka. we always pick the optimal solution for each step.
- given a char, there is already a set optimal order of selection to pick. for example, let's say we are at o, the optimal order is o > r > v > b > g > y
- we will count frequency of each char, and since we can freely pick the order, we try to greedily exhaust the optimal picks in order
