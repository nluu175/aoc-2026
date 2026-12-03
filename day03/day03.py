def part1(grid):
    rowCount, columnCount = len(grid), len(grid[0])

    count = 0
    for r in range(rowCount):
        for c in range(columnCount):
            if grid[r][c] != '#':
                continue
            for k in range(1, min(rowCount - r, columnCount - c)):
                if grid[r][c+k] == '#' and grid[r+k][c] == '#' and grid[r+k][c+k] == '#':
                    count += 1
    print(count)
    
def part2(grid):
    # Trees in row-major order (top to bottom, left to right)
    trees = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '#']
    treeSet = set(trees)
    
    print(trees)

    count = 0
    for i, (r1, c1) in enumerate(trees):
        # Later trees in row-major order are in the same row or below (dy >= 0)
        # We try to look for the coordinate on the same edge of the coor from (r1, c1)
        for r2, c2 in trees[i+1:]:
            dx = c2 - c1   # columns to the right
            dy = r2 - r1   # rows down
            if dx <= 0:    # need strictly right: dx > 0, dy >= 0
                continue
            # Rotate (dx, dy) 90° -> (-dy, dx): column offset -dy, row offset dx
            if (r1 + dx, c1 - dy) in treeSet and (r2 + dx, c2 - dy) in treeSet:
                count += 1
    print(count)
    

def main():
    with open("input.txt", "r") as f:
        grid = f.read().split()

        part1(grid)
        part2(grid)
main()