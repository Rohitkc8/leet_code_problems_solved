
class Solution(object):
    def minimumBuckets(self, hamsters):
        ans = 0
        n = len(hamsters)
        hamsters = list(hamsters)
        for i in range(n):
            if i > 0 and hamsters[i-1] == "B":
                continue
            if hamsters[i] == "H":
                if i < n-1 and hamsters[i+1] == ".":
                    hamsters[i+1] = "B"
                    ans += 1

                elif i > 0 and hamsters[i-1] == ".":
                    hamsters[i-1] = "B"
                    ans += 1

                else:
                    return -1

        return ans
