class Solution(object):
    def minDeletion(self, s, k):
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        values=sorted(freq.values())
        ans=0
        if len(values) <= k:
            return 0
        while len(values)!=k:
            ans+=values[0]
            values=values[1:]
        return ans
        
