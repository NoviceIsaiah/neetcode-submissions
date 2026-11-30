class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:   
        numsSet = set(nums)
        
        biggestCount = 0
        count = 1
        for x in numsSet:
            if x+1 in numsSet:
                count = count + 1
                # print("Added count")
            else:
                count = 1
                # print("Count set to 1")

            if count > biggestCount:
                    biggestCount = count
        #     print(count)

        # print (numsSet)
        # print (biggestCount)
        return biggestCount

        # 2 20  4 10  3  4  5
        # 0  1  2  3  4  5  6