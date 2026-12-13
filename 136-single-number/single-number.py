class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        visited = []
        for i in nums:
            if len(visited)==0:
                visited.append(i)
            else:
                if i in visited:
                    visited.remove(i)
                else:
                    visited.append(i)
        if len(visited)==0:
            return 
        return visited[-1]