class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList, visit = defaultdict(list), set()
        count = 0

        for src, dst in edges:
            adjList[src].append(dst)
            adjList[dst].append(src)

        def dfs(node):
            if node in visit: return
            
            visit.add(node)

            for nei in adjList[node]:
                dfs(nei)
        
        for num in range(n):
            if num not in visit:
                count += 1
                dfs(num)
        return count