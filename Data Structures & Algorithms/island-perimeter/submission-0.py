class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # to solve this problem i would like to prolly us single pass counting.
        rows,cols=len(grid),len(grid[0])
        perimeter=0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    perimeter+=4
                    if r>0 and grid[r-1][c]:
                        perimeter-=2
                    if c > 0 and grid[r][c-1]==1:
                        perimeter-=2
        return perimeter
#         Input: grid = [
#     [1,1,0,0],
#     [1,0,0,0],
#     [1,1,1,0],
#     [0,0,1,1]
# ]

# Output: 18

# Input: grid = [[1,0]]

# Output: 4