class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        min_diff = float('inf')
        best_index = -1

        for i in range(n):
            left_sum += nums[i]
            right_sum = total_sum - left_sum

            # Integer division for the left average
            left_avg = left_sum // (i + 1)

            # Handle division by zero for the last element (0 elements on the right)
            if i == n - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (n - i - 1)

            diff = abs(left_avg - right_avg)

            # Strictly less than (<) ensures we keep the smallest index on ties
            if diff < min_diff:
                min_diff = diff
                best_index = i

        return best_index
