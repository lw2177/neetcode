class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = [[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        seen = set()

        def dfs(node, prev):
            seen.add(node)
            for nbr in adj[node]:
                if nbr == prev:
                    continue
                if nbr in seen:
                    return False
                if not dfs(nbr, node):
                    return False
            return True

        return dfs(0, -1) and len(seen) == n