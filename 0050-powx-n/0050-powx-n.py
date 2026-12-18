class Solution(object):
    def myPow(self, x, n):
        nn=n
        ans=1
        if n<0:
            n=-(n)
        while n:
            if n%2==1:
                ans=ans*x
                n-=1
            else:
                x=x*x
                n=n//2
        if nn<0:
            return 1/ans
        return ans