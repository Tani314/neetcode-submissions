class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!= n-1:
            return False
        neighbor = [[] for _ in range(n)]
        for a , b in edges:
            neighbor[a].append(b)
            neighbor[b].append(a)
        
        seen={0}
        queue = deque([0])
        while queue:
            node = queue.popleft()
            for nxt in neighbor[node]:
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)

        return len(seen) == n ;