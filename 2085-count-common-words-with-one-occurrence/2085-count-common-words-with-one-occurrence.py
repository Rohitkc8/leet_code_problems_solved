class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        freq1={}
        freq={}
        ans=[]
        for i in words1:
            freq[i]=freq.get(i,0)+1
        for i in words2:
            freq1[i]=freq1.get(i,0)+1
        c=0
        for key,val in freq.items():
            if val==1:
                ans.append(key)
        for key,val in freq1.items():
            if val==1:
                if key in ans:
                    c+=1
        return c