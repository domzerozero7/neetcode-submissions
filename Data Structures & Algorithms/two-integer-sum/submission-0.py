class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
        #compute partner; if already in, seen, return {partner_index, i}
            if target - n in seen:
        # Record current numbers index in seen
                return [seen[target-n], i]
            seen[n] = i