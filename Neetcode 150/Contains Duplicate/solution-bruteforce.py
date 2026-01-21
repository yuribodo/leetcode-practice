class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False

# Complexity:
# Time: O(n²) - compares every pair of elements
# Space: O(1) - no extra memory used
# WARNING: This solution gets Time Limit Exceeded on LeetCode!
