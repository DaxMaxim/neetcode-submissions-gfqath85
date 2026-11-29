class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visit = set()

        adjList = defaultdict(list)
        for src, dst in edges:
            adjList[src].append(dst)
            adjList[dst].append(src)

        def dfs(node, prev):
            if node in visit: return False

            visit.add(node)
            for nei in adjList[node]:
                if nei == prev: continue
                if not dfs(nei, node): return False
            return True
        
        return True if (dfs(0, 0) and len(visit) == n) else False