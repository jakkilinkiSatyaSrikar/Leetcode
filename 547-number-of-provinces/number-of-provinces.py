class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        d = {}
        for i in range(len(isConnected)):
            d[i]=[]
        print(d)
        for i in range(len(isConnected)):
            for j in range(len(isConnected)):
                if isConnected[i][j]==1:
                    if i!=j:
                        d[i].append(j)
        i = 0
        j = 0
        n = len(isConnected)
        print(d)
        while i<n:
            if i in d:
                if len(d[i])!=0:
                    j=0
                    while j<len(d[i]):
                        print("i:",i)
                        li = d[i]
                        print("li:",li)
                        #print("d[i][j]:",d[i][j])
                        if li[j] in d:
                            value = d.pop(li[j])
                        print("value:",value)
                        #d[i] = set(d[i])
                        if i in value:
                            value.remove(i)
                        print(value)
                        d[i].extend(value)
                        print("list with dups:",d[i])
                        d[i]=list(dict.fromkeys(d[i]))
                        print("list with no dups:",d[i])
                        print(d[i])
                        print(d[i])
                        print(d)
                        j+=1
                        print("length of the array of index ",i,":",len(d[i]))
                        print(j)
                        print("+-------+")
            
            i+=1

        print("Final array:",d)
        print("Final answere:",len(d))
        return len(d)


        