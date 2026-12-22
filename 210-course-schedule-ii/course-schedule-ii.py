class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        adjlist = [[] for i in range(numCourses)]

        for a, b in prerequisites:
            adjlist[b].append(a)

        indegree = [0] * numCourses

        for node in adjlist:
            for n in node:
                indegree[n] += 1

        q = []

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        result = []

        while q:
            node = q.pop(0)
            result.append(node)

            for neighbour in adjlist[node]:
                indegree[neighbour] -= 1

                if indegree[neighbour] == 0:
                    q.append(neighbour)

        if len(result) == numCourses:
            return result

        return []