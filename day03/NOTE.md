# day03

## part 1

the naive solution is for each tree coordinate, try to scan the matrix to see if it can form a square with any other 3 coordinates. the only concern here is to not count any square that we already count. the solution for this is always treat the current tree coordinate as the top left coordinate of the square and we always look RIGHT and DOWN. doing this way, we can ensure counting each square ONCE.

time will grow by a lot for big matrix and lots of tree coordinates.

## part 2

the search for this will be much bigger since we're not going to search for coordinate on the same row or column.

for each tree coordinate, we look for every other tree ~~(we cannot guarantee moving right and down because rotated squares make the dedup trickier)~~. we need to identify the relative position. what we can use here is how many vertical and horizontal moves we have to move to get there and rotate that to look for other corners.

so how do we guarantee only count each square once in this case?

- we can probably use the fact that each square is formed by a unique set of 4 (x, y) coordinates.

- we can probably enforce RIGHT, ~~but bottom might not be guaranteed here since the TOP RIGHT corner can be on higher or lower row.~~ actually RIGHT DOWN is still a right choice here since the top right coordinate that is on higher row than top left coordinate will be caught from another side of the same square.
