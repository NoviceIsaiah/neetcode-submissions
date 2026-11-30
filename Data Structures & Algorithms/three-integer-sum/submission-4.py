class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        tripletList = []
        nums.sort()
        print(nums)
        
        if (len(nums) < 3):
            return [[]]

        for i in range(len(nums) - 2):
            print(nums[i])
            left = i + 1
            right = len(nums) - 1
            target = ~nums[i] + 1

            print("\nLooping for index:", i)
            while left != right:
                print("Left pointer:",left)
                print("Right pointer:", right)
                if nums[left] + nums[right] - target == 0:
                    triplet = [nums[i],nums[left],nums[right]]
                    tripletList.append(triplet)
                    right = right - 1 
                    print("Found triplet at left ptr",left,"and right ptr",right)
                    break
                if nums[left] + nums[right] > target:
                    right = right - 1
                if nums[left] + nums[right] < target:
                    left = left + 1
            if i < len(nums) - 2:
                print("Ending for loop at",nums[i])
                
        return tripletList 
        