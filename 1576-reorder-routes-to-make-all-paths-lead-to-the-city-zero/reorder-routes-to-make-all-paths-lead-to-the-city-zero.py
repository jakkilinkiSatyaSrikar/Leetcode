class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        d = {}
        for i in range(n):
            d[i] = []

        for i in range(0,len(connections)):
            t = [connections[i][-1],0]
            d[connections[i][0]].append(t)
            t = [connections[i][0],1]
            d[connections[i][-1]].append(t)
        visited = set({0})
        swaps = 0
        def dfs(i,k,swaps):
            arr = d[i]
            j = 0
            while j<len(arr):
                if arr[j][0] not in visited:
                    visited.add(arr[j][0])
                    swaps = dfs(arr[j][0],i,swaps)
                if arr[j][0] == k:
                    if arr[j][-1] == 1:
                        arr[j][-1] = 0
                        swaps+=1
                j+=1
            return swaps
        for k in range(0,len(d)):
            i = d[k]
            j = 0
            while j<len(i):
                if i[j][0] not in visited:
                    visited.add(i[j][0])
                    swaps = dfs(i[j][0],k,swaps)
                j+=1
        return swaps