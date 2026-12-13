class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        l=0
        r=0
        freq={}

        while r<len(nums):
            freq[nums[r]]=freq.get(nums[r],0)+1
            if freq[nums[r]] > 1:
                return True
            if r-l+1>k:
                freq[nums[l]]=freq.get(nums[l],0)-1
                l+=1
            (freq)
            r+=1
        return False
