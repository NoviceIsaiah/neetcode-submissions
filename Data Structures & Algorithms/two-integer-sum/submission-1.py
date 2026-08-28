class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        targetPairs = []
        for i,v in enumerate(nums):
            #print(i,v)
            for j, b in enumerate(nums):
                #print(j,b)
                if v+b == target and i != j: 
                    targetPairs.append(i)
                    targetPairs.append(j)
                    return targetPairs
        return []
        