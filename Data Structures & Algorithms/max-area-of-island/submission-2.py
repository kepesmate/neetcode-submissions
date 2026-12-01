class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])

        visited = [[False for j in range(m)] for i in range(n)]
        maxSize = 0

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 and not visited[i][j]:

                    currSize = 0
                    queue = [(i, j)]
                    visited[i][j] = True

                    while queue:
                        currSize += 1
                        u, v = queue.pop(0)
                        if u != 0 and not visited[u-1][v] and grid[u-1][v] == 1:
                            visited[u-1][v] = True
                            queue.append((u-1, v))
                        if u != n-1 and not visited[u+1][v] and grid[u+1][v] == 1:
                            visited[u+1][v] = True
                            queue.append((u+1, v))
                        if v != 0 and not visited[u][v-1] and grid[u][v-1] == 1:
                            visited[u][v-1] = True
                            queue.append((u, v-1))
                        if v != m-1 and not visited[u][v+1] and grid[u][v+1] == 1:
                            visited[u][v+1] = True
                            queue.append((u, v+1))
                    
                    maxSize = max(maxSize, currSize)
        
        return maxSize