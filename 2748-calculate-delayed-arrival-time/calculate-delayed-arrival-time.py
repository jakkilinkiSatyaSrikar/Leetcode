class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        '''res = arrivalTime
        for i in range(delayedTime):
            res +=1
            if res == 24:
                res = 0
        return res'''
        time = arrivalTime + delayedTime
        return time %24