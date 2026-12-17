from typing import List


class Solution:

  def longestArithmetic(self, nums: List[int]) -> int:
    n = len(nums)
    if n <= 3:
      return n

    # L[i]: length of the longest arithmetic subarray ending at index i
    L = [1] * n
    L[1] = 2
    for i in range(2, n):
      if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
        L[i] = L[i - 1] + 1
      else:
        L[i] = 2

    # R[i]: length of the longest arithmetic subarray starting at index i
    R = [1] * n
    R[n - 2] = 2
    for i in range(n - 3, -1, -1):
      if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
        R[i] = R[i + 1] + 1
      else:
        R[i] = 2

    # Base case: replace an element at the start or end of an existing arithmetic subarray
    ans = min(n, max(max(L), max(R)) + 1)

    # Try replacing nums[i] (for 0 < i < n - 1) to bridge nums[i - 1] and nums[i + 1]
    for i in range(1, n - 1):
      diff = nums[i + 1] - nums[i - 1]
      # Replacement must be an integer, so the gap must be even
      if diff % 2 == 0:
        d = diff // 2
        left_len = 1
        right_len = 1

        # Check if the left subarray matches step d
        if i >= 2 and nums[i - 1] - nums[i - 2] == d:
          left_len = L[i - 1]

        # Check if the right subarray matches step d
        if i <= n - 3 and nums[i + 2] - nums[i + 1] == d:
          right_len = R[i + 1]

        ans = max(ans, left_len + 1 + right_len)

    return ans
