
class Solution(object):
    def appealSum(self, s):
        n = len(s)
        last = {}
        ans = 0

        for i in range(n):
            ch = s[i]
            prev = last.get(ch, -1)

            ans += (i - prev) * (n - i)

            last[ch] = i

        return ans