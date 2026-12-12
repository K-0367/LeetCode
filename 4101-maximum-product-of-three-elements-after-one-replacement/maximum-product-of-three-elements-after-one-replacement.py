from typing import List


class Solution:

  def maxProduct(self, nums: List[int]) -> int:
    nums.sort()
    LIMIT = 10**5

    cand1 = LIMIT * nums[-1] * nums[-2]
    cand2 = LIMIT * nums[0] * nums[1]
    cand3 = -LIMIT * nums[0] * nums[-1]
    cand4 = max(nums[-1] * nums[-2] * nums[-3], nums[0] * nums[1] * nums[-1])

    return max(cand1, cand2, cand3, cand4)
