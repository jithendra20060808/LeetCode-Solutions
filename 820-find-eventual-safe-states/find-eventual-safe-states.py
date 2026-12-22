from collections import deque

class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:

        v = len(graph)
        adjlist = [[] for i in range(v)]
        indegree = [0] * v

        for node in range(v):
            for n in graph[node]:
                adjlist[n].append(node)
                indegree[node] += 1

        q = deque()

        for i in range(v):
            if indegree[i] == 0:
                q.append(i)

        result = []

        while q:
            node = q.popleft()
            result.append(node)

            for neighbour in adjlist[node]:
                indegree[neighbour] -= 1

                if indegree[neighbour] == 0:
                    q.append(neighbour)

        return sorted(result)