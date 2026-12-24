class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def findNbr(grid, x, y):
            if x > 0 and grid[x-1][y] == "1":
                grid[x-1][y] = "0"
                findNbr(grid, x-1, y)
            if y > 0 and grid[x][y-1] == "1":
                grid[x][y-1] = "0"
                findNbr(grid, x, y-1)
            if x < len(grid)-1 and grid[x+1][y] == "1":
                grid[x+1][y] = "0"
                findNbr(grid, x+1, y)
            if y < len(grid[0])-1 and grid[x][y+1] == "1":
                grid[x][y+1] = "0"
                findNbr(grid, x, y+1)
            
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    grid[i][j] = "0"
                    count += 1
                    findNbr(grid, i, j)

        return count
