class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numHash = {n:set() for n in range(1, len(nums)+1)}
        result = set()

        for i in nums:
            for j in range(1, len(nums) + 1):
                if i not in numHash[j]:
                    numHash[j].add(i)
                    break

        for i in range(len(nums),0,-1):
            for nums in numHash[i]:
                result.add(nums)
                if len(result) == k:
                    return list(result)

        #print(numHash)
        # When [0] freq = 1 if i not in numHash[j] place in numHash[j] else j++
        # When [1] freq = 1
        # When [2] freq = 2
        # When [3] freq = 1  For loop starts at 1 with new number
        return []
