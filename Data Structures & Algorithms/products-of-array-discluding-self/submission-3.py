class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productList = []
        ascendingList = []
        descendingList = []

        # Ascending
        runProd = 1
        ascendingList.append(runProd)
        for i in range(len(nums) - 1):
            runProd = runProd * nums[i]
            ascendingList.append(runProd)

        # Descending
        runProd = 1
        descendingList.append(1)
        for i in reversed(range(1, len(nums))):
            runProd = runProd * nums[i]
            descendingList.append(runProd)
        descendingList.reverse()

        for i in range(len(nums)):
            productList.append(ascendingList[i] * descendingList[i])

        return productList
