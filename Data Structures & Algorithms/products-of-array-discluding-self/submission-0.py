class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero = 0
        ind = -1
        prod = 1
        for i in range(0,len(nums)):
            if(nums[i] == 0):
                zero += 1
                ind = i
            else:
                prod = prod * nums[i]
        
        res = [0] * len(nums)

        if(zero == 0):
            for i in range(0,len(nums)):
                res[i] = prod // nums[i]
        elif(zero == 1):
            res[ind] = prod
        
        else:
            return [0] * len(nums)
        
        return res


        