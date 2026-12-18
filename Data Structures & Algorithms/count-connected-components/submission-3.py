class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))
        rank = [0] * n
        def find(x: int)-> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        components =n
        for a,b in edges:
            root_a, root_b = find(a) , find(b)
            if root_a == root_b:
                continue
            if rank[root_a] < rank[root_b]:
                root_a, root_b = root_b, root_a
            parent[root_b] = root_a
            if rank[root_a]==rank[root_b]:
                rank[root_a] += 1
            components -= 1

        return components

