from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)  # Total number of elements in nums

        if n <= 2:  # Any array of length 1 or 2 can be made non-decreasing with at most 1 change
            return n

        pref = [1] * n  # pref[i] = length of longest non-decreasing subarray ending at index i
        for i in range(1, n):  # Scan left to right starting from index 1
            if nums[i] >= nums[i - 1]:  # Current element continues the non-decreasing run
                pref[i] = pref[i - 1] + 1  # BUG FIXED: use pref[i-1] (run length), not nums[i-1] (value)

        suff = [1] * n  # suff[i] = length of longest non-decreasing subarray starting at index i
        for i in range(n - 2, -1, -1):  # Scan right to left starting from n - 2
            if nums[i] <= nums[i + 1]:  # Current element fits before the non-decreasing suffix
                suff[i] = suff[i + 1] + 1  # Extend suffix run length by 1

        ans = max(max(pref), max(suff))  # Baseline answer with zero replacements

        for i in range(n):  # Try replacing nums[i] at each index i
            if i > 0:  # Extend the left non-decreasing run ending at i - 1 by replacing nums[i]
                ans = max(ans, pref[i - 1] + 1)

            if i < n - 1:  # Extend the right non-decreasing run starting at i + 1 by replacing nums[i]
                ans = max(ans, suff[i + 1] + 1)

            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:  # Check if left and right runs can be bridged
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])  # Combine left run + nums[i] + right run

        return ans  # Return the maximum length found across all cases