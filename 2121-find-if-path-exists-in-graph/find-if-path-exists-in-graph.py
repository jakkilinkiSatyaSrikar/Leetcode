class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        d ={}
        visited = set()
        for i in range(0,n):
            d[i] = []
        for i in edges:
            d[i[0]].append(i[1])
            d[i[1]].append(i[0])
        print(d)
        def dfs(i,destination):
            #print("Coming for ",i)
            if i == destination:
                #print("Destination reached! Returning true")
                return True
            else:
                #print("Destination not reached!")
                if i not in visited:
                    #print(i,"is not in ",visited)
                    visited.add(i)
                    #print(i," added to set now the set is ",visited)
                    arr = d[i]
                    #print("Traversing the elements of ",i," are ",arr)
                    j = 0
                    while j<len(arr):
                        res = dfs(arr[j],destination)
                        if res:
                            return True
                        j+=1
                #print("Traversed the element ",i)
            return False
        res = dfs(source,destination)
        return res