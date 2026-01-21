class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        nums.sort()

        # Start at index 1 because we compare nums[i] with nums[i-1]
        # Starting at 0 would make nums[i-1] = nums[-1] (last element)
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True
        return False

# Complexity:
# Time: O(n log n) - due to sorting
# Space: O(1) - in-place sorting (or O(n) depending on implementation)
