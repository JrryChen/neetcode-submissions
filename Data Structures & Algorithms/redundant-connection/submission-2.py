class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)  

        def dfs(curr, origin, parent):
            if curr == origin and parent != -1:
                return True
            for neigh in adj[curr]:
                if neigh == parent:
                    continue
                if dfs(neigh, origin, curr):
                    return True
            return False

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
            if dfs(a, a, -1):
                return [a, b]
