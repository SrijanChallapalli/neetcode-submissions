class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # what am i tracking 1
        islands = 0 
        rows = len(grid)
        cols = len(grid[0])

        # dfs 3
        def dfs(row, col):
            ## check if its in bounds
            if row < 0 or col < 0 or row >= rows or col >= cols:
                return
            ## check if visited land/water
            if grid[row][col] == "0":
                return
            
            ## turn islands into seen land
            grid[row][col] = "0"

            dfs(row-1,col)
            dfs(row+1,col)
            dfs(row,col-1)
            dfs(row,col+1)


        # implement main logic first 2
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    islands += 1
                    dfs(row, col)

        return islands
