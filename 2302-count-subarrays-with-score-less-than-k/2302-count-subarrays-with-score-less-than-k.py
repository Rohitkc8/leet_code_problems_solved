class Solution(object):
    def countSubarrays(self, nums, k):
        l=0
        r=0
        c=0
        sum_=0
        while r<len(nums):
            sum_+=nums[r]
            while sum_*(r-l+1)>=k:
                sum_-=nums[l]
                l+=1
            c+=(r-l+1)
            r+=1
        return c

            


