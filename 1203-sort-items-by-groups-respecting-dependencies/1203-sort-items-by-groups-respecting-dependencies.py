from collections import defaultdict, deque


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_adj = defaultdict(list)
        item_deg = [0] * n
        group_adj = defaultdict(list)
        group_deg = [0] * m
        for curr, prevs in enumerate(beforeItems):
            for prev in prevs:
                item_adj[prev].append(curr)
                item_deg[curr] += 1
                if group[prev] != group[curr]:
                    group_adj[group[prev]].append(group[curr])
                    group_deg[group[curr]] += 1
        def topo_sort(adj, deg, count):
            q = deque(i for i in range(count) if deg[i] == 0)
            res = []
            while q:
                u = q.popleft()
                res.append(u)
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return res if len(res) == count else []
        items = topo_sort(item_adj, item_deg, n)
        groups = topo_sort(group_adj, group_deg, m)
        if not items or not groups:
            return []
        buckets = defaultdict(list)
        for x in items:
            buckets[group[x]].append(x)

        return [x for g in groups for x in buckets[g]]