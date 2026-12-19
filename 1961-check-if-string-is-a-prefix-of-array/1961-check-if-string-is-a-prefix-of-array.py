class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        i = 0

        for word in words:
            w_len = len(word)
            if i + w_len > n or s[i:i + w_len] != word:
                return False
            i += w_len
            if i == n:
                return True

        return False