class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:   
        numsSet = set(nums)
        if not numsSet: 
            return 0

        biggestCount = 0
        for x in numsSet:
            if x-1 not in numsSet:
                count = 1
                while x+1 in numsSet:
                    count = count + 1
                    x = x + 1
                if count > biggestCount:
                    biggestCount = count    
        return biggestCount