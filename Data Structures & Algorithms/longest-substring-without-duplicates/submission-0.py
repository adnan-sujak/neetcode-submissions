class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        longest = 0

        for right in range(len(s)): # 0 to len of s, move right thru string
            # on first run, we skip this
            # if the char is in the set
            # s[right] determines whether we shrink the window
            # s[left] actually determines which char we remove
            # left +=1 shrinks
            while s[right] in seen: 
                seen.remove(s[left])
                left += 1
            
            # {a, b, c, b} -> {b, c,b }-> {c, b}
            # when we run into a dup, keep hitting seen.remove(s[left])
            # and keep moving the left pointer
            seen.add(s[right])

            longest = max(longest, right - left + 1)
            #right - left + 1 calculates how many chars are inside our window
        return longest