class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        
        freq={}
        s1=list(s1.split())
        s2=list(s2.split())
        s=s1+s2
        ans=[]
        for i in s:
            freq[i]=freq.get(i,0)+1
        for key,val in freq.items():
            if val==1:
                ans.append(key)
        return ans