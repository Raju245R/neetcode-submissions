class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ind = -1
        zero = 0
        prod = 1

        for i,n in enumerate(nums):
            if(n == 0):
                zero = zero + 1
                ind = i
            else:
                prod = prod * n
        
        result = [0] * len(nums)
        if(zero == 0):
            for i in range(len(nums)):
                result[i] = prod // nums[i]
        elif(zero == 1):
            result[ind] = prod

        return result
        