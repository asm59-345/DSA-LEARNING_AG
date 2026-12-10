class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp = {num: i for i, num in enumerate(nums)}

        for old_val , new_val in operations:

            idx = mp[old_val]
            nums[idx] = new_val
            mp[new_val] = idx
            
        return nums