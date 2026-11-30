class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        tripletList = []

        for i in range(len(nums)-2):
            j = i + 1
            for j in range(len(nums)-1):
                k = j + 1;
                # triplet = nums[i] + nums[j] + nums[k]

                # if triplet == 0:
                #     tripletList.append([nums[i],nums[j],nums[k]])
                # elif triplet < 0 and k <= len(nums):
                #     k = k + 1;
                # elif triplet > 0 and j <= len(nums)-1:
                #     j = j + 1;

        print(nums)
        return tripletList