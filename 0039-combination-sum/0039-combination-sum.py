class Solution(object):
    def combinationSum(self, candidates, target):
        ans=[]
        def bac(ind,arr,tot):
            if tot==target:
                ans.append(arr[:])
                return
            if tot>target or ind>=len(candidates):
                return
            arr.append(candidates[ind])
            bac(ind,arr,tot+candidates[ind])
            arr.pop()
            bac(ind+1,arr,tot)
        bac(0,[],0)
        return ans
