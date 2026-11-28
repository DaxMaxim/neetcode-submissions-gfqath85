class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree, output = [0] * numCourses, []
        adjList = [[] for i in range(numCourses)]

        for crs, pre in prerequisites:
            indegree[pre] += 1
            adjList[crs].append(pre)
        
        q = deque()
        for crs in range(numCourses):
            if indegree[crs] == 0: q.append(crs)
        
        while q:
            node = q.popleft()
            output.append(node)

            for nei in adjList[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0: q.append(nei)
        
        return [] if len(output) != numCourses else output[::-1]
        
