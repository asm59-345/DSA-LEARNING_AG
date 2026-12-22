class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs= sorted(Counter(s).values())

        left= 0
        distinct = len(freqs)
        deletions = 0

        while distinct > k:
            deletions += freqs[left]
            left += 1
            distinct -= 1

        return deletions