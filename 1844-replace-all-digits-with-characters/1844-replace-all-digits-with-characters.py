class Solution(object):
    def replaceDigits(self, s):
        s=list(s)
        for i in range(1,len(s)):
            if s[i].isdigit():
                a=ord(s[i-1])
                a+=int(s[i])
                s[i]=chr(a)
        ans=""
        for i in s:
            ans+=i
        return ans
