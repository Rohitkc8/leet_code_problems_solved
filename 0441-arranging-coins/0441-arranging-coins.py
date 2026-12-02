class Solution(object):
    def arrangeCoins(self, n):
        m=1
        c=-1
        if n==1:
            return 1
        while n>0:
            n=n-m
            m=m+1
            if n==0:
                c+=2
            else:
                c+=1
            
        return (c)