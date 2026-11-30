class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productList = []

        for i in nums:
            product = 1
            for j in nums:
                if i != j: 
                    product = product * j 
                else: 
                    continue
            productList.append(product)
            
        
        return productList