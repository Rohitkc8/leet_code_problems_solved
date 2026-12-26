class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        ans=[]
        for i in bulbs:
            freq[i]=freq.get(i,0)+1
        for val,keys in freq.items():
            if keys%2!=0:
                ans.append(val)
        ans.sort()
        return ans