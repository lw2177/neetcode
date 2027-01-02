class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visited = [False] * n

        def dfs(node):
            for nbr in adj[node]:
                if not visited[nbr]:
                    visited[nbr] = True
                    dfs(nbr)
            
        ans = 0
        for node in range(n):
            if not visited[node]:
                dfs(node)
                visited[node] = True
                ans += 1
        return ans
