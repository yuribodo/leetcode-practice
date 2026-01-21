class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        hashset = set()

        for n in nums:
            if n in hashset:
                return True
            hashset.add(n)
        return False

# Complexity:
# Time: O(n) - single pass through array
# Space: O(n) - hashset stores up to n elements