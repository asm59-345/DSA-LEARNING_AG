class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)

        for i in range(1, len(chars),2):
            prev_char = chars[i - 1]
            shift_amount = int(chars[i])
            chars[i] = chr(ord(prev_char) + shift_amount)
        return "".join(chars)