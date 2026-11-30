class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
            
        numsSet = set(nums)
        
        biggestCount = 1
        count = 1 
        for x in numsSet:
            if x - 1 not in numsSet:
                count = 1
            else:
                count = count + 1
            if count > biggestCount:
                    biggestCount = count
        #     print(count)

        # print (numsSet)
        # print (biggestCount)
        return biggestCount

        # 2 20  4 10  3  4  5
        # 0  1  2  3  4  5  6