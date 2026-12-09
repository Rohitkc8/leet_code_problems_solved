class Solution(object):
    def minimumAverageDifference(self, nums):
        n = len(nums)
        prefix = [0] * n

        prefix[0] = nums[0]

        for i in range(1, n):
            prefix[i] = prefix[i-1] + nums[i]

        total = prefix[n-1]

        mini = float('inf')
        ans = 0

        for i in range(n):
            left_sum = prefix[i]
            left_count = i + 1

            right_sum = total - left_sum
            right_count = n - i - 1

            left_avg = left_sum // left_count

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = right_sum // right_count

            diff = abs(left_avg - right_avg)

            if diff < mini:
                mini = diff
                ans = i

        return ans
