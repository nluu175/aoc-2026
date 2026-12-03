# day03

## part 1

the naive solution is for each tree coordinate, try to scan the matrix to see if it can form a square with any other 3 coordinates. the only concern here is to not count any square that we already count. the solution for this is always treat the current tree coordinate as the top left coordinate of the square and we always look RIGHT and DOWN. doing this way, we can ensure counting each square ONCE.

time will grow by a lot for big matrix and lots of tree coordinates.

## part 2

the search for this will be much bigger since we're not going to search for coordinate on the same row or column.

for each tree coordinate, we look for every other tree ~~(we cannot guarantee moving right and down because rotated squares make the dedup trickier)~~. we need to identify the relative position. what we can use here is how many vertical and horizontal moves we have to move to get there and rotate that to look for other corners.

so how do we guarantee only count each square once in this case?

- every square has 4 sides. walking around it in one direction, the side vectors are each 90° apart.
- the 4 regions (dx > 0, dy >= 0), (dx <= 0, dy > 0), (dx < 0, dy <= 0), (dx >= 0, dy < 0) cover every direction with no overlap, and each rotation moves a vector to the next region.
- so exactly one side of every square points strictly RIGHT and level-or-DOWN. we only count from that side.
- a side pointing up-right gets skipped, but the same square is still counted from its next side, which points right-down.
- A is no longer "the top-left corner", it's just the start of that one side.
