class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        def dfs(grid, r, c):

            ROWS = len(grid)
            COLS = len(grid[0])

            if (min(r, c) < 0 or r == len(grid) or c == len(grid[0]) or grid[r][c] == 1):
                return 0
            if r == len(grid) - 1 and c == len(grid[0]) - 1:
                return 1

            grid[r][c] = 1

            count = 0
            count += dfs(grid, r + 1, c)
            count += dfs(grid, r - 1, c)
            count += dfs(grid, r, c + 1)
            count += dfs(grid, r, c - 1)

            grid[r][c] = 0
            return count
        
        return dfs(grid, 0, 0)

        


        


            