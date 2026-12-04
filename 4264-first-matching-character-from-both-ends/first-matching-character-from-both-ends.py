class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        if len(s)==1:
            return 0
        i = 0
        n = len(s)
        j = n-1
        while i!=j:
            if s[i] == s[n - i -1]:
                return i
            else:
                i +=1
        return -1