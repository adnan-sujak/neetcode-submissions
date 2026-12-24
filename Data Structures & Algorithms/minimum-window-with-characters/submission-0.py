from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count = Counter(t)
        need = len(t)
        left = 0
        res = ""

        for right, c in enumerate(s):
            if count[c] > 0:
                need -=1
            count[c] -= 1

            while need == 0:
                if not res or right - left + 1 < len(res):
                    res = s[left:right + 1]
                
                count[s[left]] +=1
                if count[s[left]] > 0:
                    need +=1
                left +=1
        return res