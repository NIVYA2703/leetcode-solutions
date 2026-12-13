class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        
        for i in range(1, len(res), 2):
            prev_char = res[i - 1]
            shift_amount = int(res[i])
            res[i] = chr(ord(prev_char) + shift_amount)
            
        return "".join(res)