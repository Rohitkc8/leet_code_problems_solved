class Solution(object):
    def nextGreaterElement(self, nums1, nums2): 
        stack=[]
        freq={}
        for i in nums2:
            while stack and stack[-1]<i:
                a=stack.pop()
                freq[a]=i
            stack.append(i)
        ans=[]
        for i in nums1:
            if i in freq:
                ans.append(freq[i])
            else:
                ans.append(-1)
        return ans