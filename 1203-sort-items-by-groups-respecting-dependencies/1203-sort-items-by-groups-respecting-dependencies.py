from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        def topo(graph, size):
            indegree = [0] * size

            for u in graph:
                for v in graph[u]:
                    indegree[v] += 1

            q = deque(i for i in range(size) if indegree[i] == 0)
            ans = []

            while q:
                u = q.popleft()
                ans.append(u)

                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)

            return ans if len(ans) == size else []

        itemGraph = defaultdict(list)
        groupGraph = defaultdict(list)

        for i in range(n):
            for j in beforeItems[i]:
                itemGraph[j].append(i)

                if group[i] != group[j]:
                    groupGraph[group[j]].append(group[i])

        itemOrder = topo(itemGraph, n)
        groupOrder = topo(groupGraph, m)

        if not itemOrder or not groupOrder:
            return []

        buckets = defaultdict(list)

        for item in itemOrder:
            buckets[group[item]].append(item)

        ans = []

        for g in groupOrder:
            ans.extend(buckets[g])

        return ans