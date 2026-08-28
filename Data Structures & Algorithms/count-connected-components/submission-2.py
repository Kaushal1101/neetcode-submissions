class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list)

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        
        visited = set()

        def dfs(node):
            if node in visited:
                return 

            visited.add(node)

            for neighbour in graph[node]:
                dfs(neighbour)

            return
        
        count = 0
        for node in graph:
            if node not in visited:
                dfs(node)
                count += 1
        
        count += n - len(visited)
        return count