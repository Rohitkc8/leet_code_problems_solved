class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        p=[]
        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            j=i+1
            k=len(nums)-1
            while(j<k):
                if nums[i]+nums[j]+nums[k]==0:
                    p.append([nums[i],nums[j],nums[k]])
                    k=k-1
                    j=j+1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1
                elif nums[i]+nums[j]+nums[k]>0:
                    k=k-1
                else:
                    j=j+1
      
        return p
