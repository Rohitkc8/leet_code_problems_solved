class Solution(object):
    def arrayChange(self, nums, operations):
        freq={}
        ans=[]
        for i in range(len(nums)):
            freq[nums[i]]=i
        print(freq)

        for i,j in operations:
            ind=freq[i]
            nums[ind]=j
            del freq[i]
            freq[j]=ind
     
        return nums