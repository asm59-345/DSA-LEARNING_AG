class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        can_map = set((old, new) for old, new in mappings)
        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            if all(
                sub[j] == s[i + j] or (sub[j], s[i + j]) in can_map
                for j in range(m)
            ):
                return True

        return False
