class Solution:
    def numOfBurgers(self, tomatoSlices: int, cheeseSlices: int) -> list[int]:
        if cheeseSlices == 0 and tomatoSlices == 0:
            return [0,0]
        if tomatoSlices%2!=0:
            return []
        s = ((4*cheeseSlices)-tomatoSlices)//2
        b = cheeseSlices - s
        if s<0 or b<0:
            return []
        return [b,s]