class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer==0:
            ans="Green"
        elif timer==30:
            ans="Orange"
        elif 30<timer<=90:
            ans="Red"
        else:
            ans="Invalid"
        return ans            
        
