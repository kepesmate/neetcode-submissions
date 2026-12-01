class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])

        graph = {(i, j): [] for j in range(m) for i in range(n)}

        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    if i != 0 and grid[i-1][j] == "1":
                        graph[(i, j)].append((i-1, j))
                    if i != n-1 and grid[i+1][j] == "1":
                        graph[(i, j)].append((i+1, j))
                    if j != 0 and grid[i][j-1] == "1":
                        graph[(i, j)].append((i, j-1))
                    if j != m-1 and grid[i][j+1] == "1":
                        graph[(i, j)].append((i, j+1))

        count = 0

        visited = {(i, j): False for j in range(m) for i in range(n)}

        for i in range(n):
            for j in range(m):
                if not visited[(i, j)] and grid[i][j] == "1":
                    count += 1

                    visited[(i, j)] = True
                    queue = [(i, j)]
                    while queue:
                        curr = queue.pop(0)
                        for nb in graph[curr]:
                            if not visited[nb]:
                                visited[nb] = True
                                queue.append(nb)

        return count