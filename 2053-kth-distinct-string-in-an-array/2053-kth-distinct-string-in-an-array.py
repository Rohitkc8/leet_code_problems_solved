class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        ans=[]
        for i in arr:
            freq[i]=freq.get(i,0)+1
        
        for key,val in freq.items():
            if val==1:
                ans.append(key)
        if len(ans)>=k:
            return ans[k-1]
        else:
            return ""

