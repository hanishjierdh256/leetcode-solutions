from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        provinces = 0
        visited = set()
        n = len(isConnected)

        def checkCity(city):
            queue = deque([city])
            visited.add(city)
            while queue:
                city = queue.popleft()
                for j in range(n):
                    if isConnected[city][j] == 1 and j not in visited:
                        queue.append(j)
                        visited.add(j)

        for i in range(n):
            if i not in visited:
                provinces += 1
                checkCity(i)
        
        return provinces
