class Solution:
    def climbStairs(self, n: int) -> int:
        if n==1:
            return 1
        d = []
        n +=1
        d = [0] * n
        if n==1:
            return 1
        elif n==2:
            return 2
        else:
            d[0] = 1
            d[1] = 1
            d[2] = 2
        sum = 0
        for i in range(3,n+1):
            if i<len(d):
                d[i] = d[i-1] + d[i-2]
        print(d[-1])
        return d[-1]