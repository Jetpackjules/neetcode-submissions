from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        isles = 0

        queue = deque()
        
        rows, cols = len(grid), len(grid[0])

        dirs = [[0,1], [0,-1], [1,0], [-1,0]]

        def flood(row, col):
            for dr, dc in dirs:
                nr, nc = row+dr, col+dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                    grid[nr][nc] = "0"
                    flood(nr, nc)


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    isles += 1
                    flood(r,c)
        
        return isles
        # DFS? NO! BFS!


